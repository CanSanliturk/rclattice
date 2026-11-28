"""The MEASURED data of the WSH tests: the CD appendix of IBK Bericht 239 (D128).

Source: Dazio, A., Wenk, T. & Bachmann, H. (1999). Versuche an Stahlbetontragwänden unter
zyklisch-statischer Einwirkung. IBK Bericht 239, ETH Zürich, doi:10.3929/ethz-a-003862530 —
"Anhang" ZIP of the ETH Research Collection record, explained in its IBK_239A.PDF
("Tests on RC Structural Walls under Cyclic-Static Action: Data Collection").
LICENCE (README / appendix Sec. 1.2): the data may be used at one's own risk to produce
illustrations substantially different from those of the report, provided the source, including
the ETH and the IBK, is acknowledged and quoted as above. The raw files stay in Literature/;
only the three channels a comparison needs are copied into data/.

Files (ASCII, ';'-separated, CR line ends, one header row):
  <unit>/<unit>_PP.SSV   permanently wired channels (LVDTs "Weg", strain gauges "DMS" in
                         promille, actuator chamber pressures) + three COMPUTED columns:
                         Prestressing-Force-P_kN (WSH3-6: sum of the two tendon load cells),
                         Actuator-Force-Fk_kN (chamber pressure difference x piston area — the
                         PISTON force, friction included, eq. 7) and Wall-Top-Displacement-Dw_mm
                         (mean of Weg-H-1a/1b, eq. 8). Every TENTH 2-s sample of each loading and
                         unloading branch; the holds at the loading points are left out.
  <unit>/<unit>_MP.SSV   manual Demec gauge lengths at each loading point (appendix Sec. 3)
  <unit>/<unit>_CR.SSV   crack widths (Sec. 4)
  STEEL/<dir>/<unit>_<dia><P|M>.SSV   coupon tests: per bar, Stress_<id>_MPa (nominal area),
                         Strain_<id>_Promille (300 mm extensometer), Stroke_Strain_<id>_Promille
                         (stroke / 750 mm); P = preliminary (before the wall test), M = main (after).

Run from src/:  uv run python examples/katrin_wall/ibk_data.py [--unit WSH3]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = Path("/Users/cansanliturk/Desktop/Master/Literature/Shearwall/IBK239_Dazio_Wenk_Bachmann_1999/"
            "Anhang_zip/extracted/IBK_239_DATA")
STEEL_DIR = {"WSH1": "WSH1", "WSH2": "WSH2", "WSH3": "WSH3",
             "WSH4": "WSH4_5_6", "WSH5": "WSH4_5_6", "WSH6": "WSH4_5_6"}


def read_ssv(path: Path) -> dict[str, np.ndarray]:
    """One of the CD's ASCII tables as `{column title: values}`."""
    lines = path.read_bytes().decode("latin-1").replace("\r\n", "\n").replace("\r", "\n").strip().split("\n")
    head = lines[0].split(";")
    rows = [r.split(";") for r in lines[1:]]
    bad = sum(len(r) != len(head) for r in rows)
    if bad:
        raise ValueError(f"{path.name}: {bad} rows with the wrong number of columns")
    a = np.array([[float(v) for v in r] for r in rows])
    return {h: a[:, i] for i, h in enumerate(head)}


def load_pp(unit: str = "WSH3", root: Path = ROOT) -> dict[str, np.ndarray]:
    """All permanently wired channels of one wall, in test order."""
    return read_ssv(root / unit / f"{unit}_PP.SSV")


def load_steel(unit: str, dia: int, kind: str = "M", root: Path = ROOT) -> list[dict[str, np.ndarray]]:
    """Coupon curves for one bar diameter: one dict per bar with `stress_MPa`, `strain` (extensometer,
    as a fraction) and `stroke_strain`. kind 'P' = preliminary tests, 'M' = main tests."""
    t = read_ssv(root / "STEEL" / STEEL_DIR[unit] / f"{unit}_{dia:02d}{kind}.SSV")
    bars = sorted({k.split("_")[1] for k in t if k.startswith("Stress_")})
    out = []
    for b in bars:
        s, e = t[f"Stress_{b}_MPa"], t[f"Strain_{b}_Promille"] / 1e3
        keep = ~((s == 0) & (e == 0)) | (np.arange(len(s)) == 0)      # trailing zero padding
        out.append({"bar": b, "stress_MPa": s[keep], "strain": e[keep],
                    "stroke_strain": t[f"Stroke_Strain_{b}_Promille"][keep] / 1e3})
    return out


def main(unit: str) -> None:
    from rclattice.study.looptrace import closed_loops, cumulative_work
    pp = load_pp(unit)
    dw, fk, p = pp["Wall-Top-Displacement-Dw_mm"], pp["Actuator-Force-Fk_kN"], pp["Prestressing-Force-P_kN"]
    print(f"{unit}_PP: {len(pp)} channels x {len(dw)} samples; Dw {dw.min():+.1f}..{dw.max():+.1f} mm, "
          f"Fk {fk.min():+.1f}..{fk.max():+.1f} kN, tendon P {p.min():.0f}..{p.max():.0f} kN (mean {p.mean():.0f})")
    print(f"integral Fk dDw = {cumulative_work(dw, fk)[-1] / 1e3:.1f} kN.m over the whole test")
    for L in closed_loops(dw, fk, delta=6.0, min_amplitude=8.0):
        print(f"  closed loop +{L['u_max']:5.1f} / {L['u_min']:6.1f} mm c{L['cycle']}  E = {L['energy'] / 1e3:6.2f} kN.m"
              + ("" if L["closed"] else "  (closed at the next tip)"))
    out = HERE / "data" / f"{unit.lower()}_ibk239_pp.npz"
    np.savez_compressed(out, disp_mm=dw, fk_kN=fk, tendon_kN=p, source=np.array(
        "Dazio, Wenk & Bachmann (1999) IBK Bericht 239, CD data (ETH/IBK), <unit>_PP.SSV"))
    print(f"saved {out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--unit", default="WSH3", choices=sorted(STEEL_DIR))
    main(ap.parse_args().unit)
