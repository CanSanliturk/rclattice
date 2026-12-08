"""Base strain profile at the test's LVDT points, model vs test (paper Fig. 15d) — never re-runs.

The test read the wall base with six vertical LVDTs, 250 mm gauge, at x = 65 / 240 / 415 / 585 /
760 / 935 mm (Fig. 10) and plotted one profile per drift level (Fig. 15d). The model's D63 gauge is
the same instrument on a 50 mm grid (21 columns over a 250 mm gauge above the wall-pedestal face),
saved in every cyclic run's `_data.json`. This script samples that saved gauge AT the six LVDT
positions (linear interpolation between grid columns), at the FIRST tip of each drift level, and
draws it the way the paper does, next to the digitized test (`digitize_fig15.py`).

Direction: Fig. 15d's load arrow points LEFT, so the paper's x = 65 is the compression edge. The
model's negative-drift tips put its x = -500 edge in compression, so test x = model x + 500 with no
mirroring (`--direction neg`, the default). `--direction pos` mirrors the positive tips instead;
the two agree closely, the table prints both.

One difference in the instrument is NOT reproduced: the test's base LVDTs straddle the
wall-pedestal interface (Sec. 4.1), so on the tension side they also read the opening of the base
crack where the plain bars slip — the rocking that is 74% of the test's drift at 2%. The model's
gauge starts on the interface node row and the model has perfect bond, so that opening is mostly
absent by construction. That is the comparison's main finding, not an error in it.

Run from src/:
    uv run python examples/wall/lvdt_profile.py [--run RUN_DIR] [--direction neg|pos]
Writes `<run>/wall_lvdt_profile_vs_test.png` and `<run>/lvdt_profile_vs_test.json`.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from digitize_fig15 import OUT as TEST_NPZ, neutral_axis_depth  # noqa: E402
from specimen import LW, OUT  # noqa: E402

DEFAULT_RUN = OUT / "runs" / "2026-11-26_cyclic_4pct_lean"
LEVELS = (0.3, 0.5, 0.75, 1.0, 1.5, 2.0, 2.5)
# the paper's own colours / weights in Fig. 15d
STYLE = {2.5: ("#0000ff", 2.6), 2.0: ("#ff0000", 2.0), 1.5: ("#2a9660", 1.8), 1.0: ("black", 2.0),
         0.75: ("black", 0.8), 0.5: ("black", 0.8), 0.3: ("black", 0.8)}


def load_test() -> dict:
    d = np.load(TEST_NPZ, allow_pickle=False)
    out = {}
    for lev, eps in zip(d["level_pct"], d["strain"]):
        if lev == lev:                                   # NaN = force-controlled stage, skipped
            out[round(float(lev), 2)] = eps
    return {"x": d["x_mm"], "levels": out, "source": str(d["source"])}


def first_tip(drift: np.ndarray, level: float, sign: int) -> int | None:
    """Index of the first tip at `level` in direction `sign`: the first sample past 99.5% of the
    level, walked forward to where the excursion turns."""
    idx = np.flatnonzero(sign * drift >= 0.995 * level)
    if idx.size == 0:
        return None
    i = int(idx[0])
    while i + 1 < len(drift) and sign * drift[i + 1] >= sign * drift[i]:
        i += 1
    return i


def model_profiles(run: Path, direction: str, x_lvdt: np.ndarray) -> dict:
    data = json.loads((run / "wall_cyclic_dynamic_data.json").read_text())
    g = data["gauge"]
    xg, drift, strain = np.array(g["x_mm"]), np.array(g["drift_pct"]), np.array(g["strain"])
    sign = -1 if direction == "neg" else 1
    half = LW / 2.0
    out = {}
    for lev in LEVELS:
        i = first_tip(drift, lev, sign)
        if i is None:
            continue
        # test x (from the compression edge) -> model x
        xm_lvdt = (x_lvdt - half) if sign < 0 else (half - x_lvdt)
        xm_full = xg if sign < 0 else xg[::-1]
        eps_full = strain[i] if sign < 0 else strain[i][::-1]
        out[lev] = {"drift_pct": float(drift[i]),
                    "lvdt": np.interp(xm_lvdt, xg, strain[i]),
                    "x_full": (xm_full + half) if sign < 0 else (half - xm_full),
                    "full": np.asarray(eps_full)}
    return out


def figure(test: dict, model: dict, savepath: Path, run_name: str, direction: str) -> None:
    x = test["x"]
    lo = min(min(np.nanmin(m["full"]) for m in model.values()), -0.02)
    ylim = (np.floor(lo * 100) / 100 - 0.002, 0.07)
    fig, axs = plt.subplots(1, 3, figsize=(16.5, 5.6), sharey=True)
    titles = ("(a) Test — paper Fig. 15d (digitized)",
              "(b) Model — same six LVDT points\n(faint: the model gauge's full 50 mm grid)",
              "(c) Overlay, 1.0–2.5% drift\n(test solid +, model dashed o)")
    for ax, t in zip(axs, titles):
        ax.axhline(0.0, color="0.5", lw=0.8)
        for xv in x:
            ax.axvline(xv, color="0.9", lw=0.6, zorder=0)
        ax.set_title(t, fontsize=10.5)
        ax.set_xlim(0, 1000)
        ax.set_ylim(*ylim)
        ax.set_xlabel("wall length from the compression edge (mm)")
        ax.grid(alpha=0.25)
    axs[0].set_ylabel("average vertical strain over the 250 mm LVDT gauge")

    for lev, eps in sorted(test["levels"].items()):
        c, w = STYLE[lev]
        ok = ~np.isnan(eps)
        axs[0].plot(x[ok], eps[ok], color=c, lw=w, marker="+", ms=9, mew=1.2,
                    label=f"{lev:g}%" + (" (tension half only)" if ok.sum() < len(x) else ""))
    for lev, m in sorted(model.items()):
        c, w = STYLE[lev]
        axs[1].plot(m["x_full"], m["full"], color=c, lw=0.8, alpha=0.3)
        axs[1].plot(x, m["lvdt"], color=c, lw=w, marker="+", ms=9, mew=1.2,
                    label=f"{lev:g}% (tip {m['drift_pct']:+.2f}%)")
    for lev in (1.0, 1.5, 2.0, 2.5):
        c, w = STYLE[lev]
        if lev in test["levels"]:
            axs[2].plot(x, test["levels"][lev], color=c, lw=w, marker="+", ms=9, mew=1.2,
                        label=f"test {lev:g}%")
        if lev in model:
            axs[2].plot(x, model[lev]["lvdt"], color=c, lw=w * 0.8, ls="--", marker="o", ms=4,
                        mfc="white", label=f"model {lev:g}%")
    axs[0].legend(fontsize=8, loc="upper left")
    axs[1].legend(fontsize=8, loc="upper left")
    axs[2].legend(fontsize=8, loc="upper left", ncol=2)
    fig.suptitle(f"SW-NC-FF base strain profile at the test's LVDT points — run {run_name}, "
                 f"{'negative' if direction == 'neg' else 'positive (mirrored)'} drift tips, "
                 f"first cycle of each level", fontsize=11.5)
    fig.tight_layout()
    fig.savefig(savepath, dpi=150)
    plt.close(fig)


def main(run: Path = DEFAULT_RUN, direction: str = "neg") -> None:
    test = load_test()
    x = test["x"]
    model = {d: model_profiles(run, d, x) for d in ("neg", "pos")}
    figure(test, model[direction], run / "wall_lvdt_profile_vs_test.png", run.name, direction)

    print(f"{'level':>6} {'':>6} " + " ".join(f"{v:>8.0f}" for v in x) + "   NA depth")
    rows = {}
    for lev in LEVELS:
        lines = []
        if lev in test["levels"]:
            lines.append(("test", test["levels"][lev]))
        for d in ("neg", "pos"):
            if lev in model[d]:
                lines.append((f"model{'-' if d == 'neg' else '+'}", model[d][lev]["lvdt"]))
        for name, eps in lines:
            na = neutral_axis_depth(x, eps)
            print(f"{lev:>5g}% {name:>6} " + " ".join(f"{v:+8.4f}" for v in eps)
                  + (f"   {na:4.0f} mm" if na == na else ""))
            rows.setdefault(f"{lev:g}", {})[name] = {"strain": [None if v != v else float(v) for v in eps],
                                                     "na_depth_mm": None if na != na else na}
    out = {"x_mm": x.tolist(), "gauge_mm": 250.0, "run": run.name, "figure_direction": direction,
           "test_source": test["source"], "levels": rows}
    (run / "lvdt_profile_vs_test.json").write_text(json.dumps(out, indent=1))
    print(f"wrote {run / 'wall_lvdt_profile_vs_test.png'}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--run", type=Path, default=DEFAULT_RUN)
    p.add_argument("--direction", choices=("neg", "pos"), default="neg")
    a = p.parse_args()
    main(a.run, a.direction)
