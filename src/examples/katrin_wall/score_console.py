"""Score a WSH3 cyclic run from its console.log alone, against the IBK Bericht 239 test record (D136).

A run that is stopped before it ends writes no `data.json`: its dense history lived in memory. What
survives is the progress line printed every 200 steps (about 1 mm of drive travel at WSH3's rate),
which is enough for loop-tip forces (a few kN of error) and a rough closed-loop energy.

    uv run python examples/katrin_wall/score_console.py <run_dir> [--json out.json]

Tips are read as the extreme force within +/-2 samples of each displacement reversal; the test tips
as the extreme within +/-3 samples. Energy is `looptrace.closed_loops` (delta 3 mm for the model,
6 mm for the test, D127), in kN.m.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import numpy as np

from rclattice.study.looptrace import closed_loops

HERE = Path(__file__).resolve().parent
TEST = HERE / "data" / "wsh3_ibk239_pp.npz"
H_MODEL = 4550.0                                   # specimen.L_V_MODEL: drift % -> mm
LEVELS_PCT = (0.25, 0.68, 1.02, 1.35, 1.69, 2.03)
LEVELS_MM = tuple(p / 100.0 * 4560.0 for p in LEVELS_PCT)
STEP = re.compile(r"step\s+(\d+)/\d+\s+drift\s+([+-][\d.]+)%\s+shear\s+([+-]?[\d.]+) kN")


def console_series(log: Path) -> tuple[np.ndarray, np.ndarray]:
    """(top displacement mm, base shear kN) from the progress lines of a run's console.log."""
    rows = [(float(m[2]) / 100.0 * H_MODEL, float(m[3]))
            for m in (STEP.search(line) for line in open(log, errors="ignore")) if m]
    u, f = map(np.asarray, zip(*rows))
    return u, f


def turning_points(u: np.ndarray, delta: float) -> list[int]:
    """Indices of displacement reversals, with hysteresis `delta` (mm)."""
    out, i_max, i_min, d = [], 0, 0, 0
    for i in range(1, len(u)):
        if u[i] > u[i_max]:
            i_max = i
        if u[i] < u[i_min]:
            i_min = i
        if d >= 0 and u[i_max] - u[i] > delta:
            out.append(i_max); d, i_min = -1, i
        elif d <= 0 and u[i] - u[i_min] > delta:
            out.append(i_min); d, i_max = 1, i
    return [i for i in out if i > 0]


def tips(u, f, delta: float, window: int) -> dict[tuple[int, str], list[tuple[float, float]]]:
    """{(level index, '+'/'-'): [(u, F) of cycle 1, cycle 2, ...]} at the protocol levels."""
    out: dict = {}
    for i in turning_points(u, delta):
        k = int(np.argmin([abs(abs(u[i]) - L) for L in LEVELS_MM]))
        if abs(abs(u[i]) - LEVELS_MM[k]) > 0.12 * LEVELS_MM[k]:
            continue
        side = "+" if u[i] > 0 else "-"
        seg = f[max(0, i - window): i + window + 1]
        out.setdefault((k, side), []).append((float(u[i]), float(seg.max() if side == "+" else seg.min())))
    return out


def score(run_dir: Path) -> dict:
    um, fm = console_series(run_dir / "console.log")
    d = np.load(TEST)
    ut, ft = d["disp_mm"], d["fk_kN"]
    tm, tt = tips(um, fm, 3.0, 2), tips(ut, ft, 6.0, 3)
    rows = []
    for (k, side), mm in sorted(tm.items()):
        for c, (u, f) in enumerate(mm):
            tf = tt[(k, side)][c][1] if c < len(tt.get((k, side), [])) else float("nan")
            rows.append({"level_pct": LEVELS_PCT[k], "side": side, "cycle": c + 1, "u_mm": round(u, 1),
                         "model_kN": round(f, 1), "test_kN": round(tf, 1), "ratio": round(f / tf, 3)})
    def loops(u, f, delta):
        return [{"u_max": round(c["u_max"], 1), "cycle": c["cycle"], "closed": c["closed"],
                 "energy_kNm": round(c["energy"] / 1000.0, 2)}
                for c in closed_loops(u, f, delta=delta, min_amplitude=9.0)]
    return {"samples": int(len(um)), "last_u_mm": round(float(um[-1]), 1),
            "peak_model_kN": [round(float(fm.max()), 1), round(float(fm.min()), 1)],
            "peak_test_kN": [round(float(ft.max()), 1), round(float(ft.min()), 1)],
            "tips": rows, "energy_model": loops(um, fm, 3.0), "energy_test": loops(ut, ft, 6.0)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("run_dir", type=Path)
    ap.add_argument("--json", type=Path, default=None, help="also write the scores here")
    a = ap.parse_args()
    s = score(a.run_dir)
    print(f"{s['samples']} samples; peak model {s['peak_model_kN']} vs test {s['peak_test_kN']} kN")
    print("level  side cyc |  test kN | model kN | ratio")
    for r in s["tips"]:
        print(f"{r['level_pct']:4.2f}%  {r['side']}    {r['cycle']}  | {r['test_kN']:8.1f} | {r['model_kN']:8.1f} | {r['ratio']:.3f}")
    test = {(e["cycle"], round(e["u_max"] / 4560 * 100, 1)): e for e in s["energy_test"]}
    print("closed-loop energy, kN.m (model ~1 mm samples: rough)")
    for e in s["energy_model"]:
        lvl = min(LEVELS_PCT, key=lambda p: abs(p / 100 * 4560 - e["u_max"]))
        t = next((x for x in s["energy_test"] if x["cycle"] == e["cycle"]
                  and min(LEVELS_PCT, key=lambda p: abs(p / 100 * 4560 - x["u_max"])) == lvl), None)
        tv = t["energy_kNm"] if t else float("nan")
        print(f"  {lvl:4.2f}% cycle {e['cycle']}: model {e['energy_kNm']:6.2f}  test {tv:6.2f}  ratio {e['energy_kNm'] / tv:.2f}")
    if a.json:
        a.json.write_text(json.dumps(s, indent=1))
        print(f"wrote {a.json}")


if __name__ == "__main__":
    main()
