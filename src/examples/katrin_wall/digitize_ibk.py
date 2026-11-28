"""WSH3's measured hysteresis as an EXACT ORDERED record, from the vector Bild 4.25 of IBK Bericht 239.

Source: Dazio, A., Wenk, T. & Bachmann, H. (1999). Versuche an Stahlbetontragwänden unter
zyklisch-statischer Einwirkung. IBK Bericht 239, ETH Zürich. doi:10.3929/ethz-a-003862530 (open
access, ETH Research Collection). The same six walls as Dazio, Beyer & Bachmann (2009); this is the
test report itself.

WHY THIS REPLACES THE RASTER TRACE. The 2009 paper's Fig. 7 is a 200 dpi raster (`digitize.py`
reads it as an unordered point cloud, `looptrace` traced it as ordered loops). Bild 4.25 on report
page 89 is the same Fk-Dw record drawn as VECTOR paths: 42 polylines, 27,724 points, written
end-to-start in drawing order (worst junction 0.004 pt). So the loops come out ordered at 0.07 mm
median spacing and the energy is a plain integral. Against it, the raster trace of the 2009 figure
read 0.58-1.30x per loop and 0.79x in total (D127): its synthetic validation did not transfer.

WHAT IS PLOTTED: the PISTON force Fk (eq. 4.3-4.6 of the report), i.e. including
  * piston friction F_R = r*Fk, r ~ 0.01, against the motion — it adds ~1% hysteretic force;
  * the horizontal component of the two external tendons, Ph = Dw/(1.132 hF) * P, which always
    opposes Fk. With the tendons' vertical component displaced by Dw the base moment is
    Mw = (1 -/+ r) hF Fk + 0.116 P Dw  (eq. 4.7/4.8): the tendons return only 11.6% of the P-delta
    moment a gravity load of the same size would (0.116 = 1 - 1/1.132, the anchor sits 600 mm
    below the foundation top).
The report's own dissipated energy uses the corrected wall force Fw and gives Ed = 259.0 kJ
(Table 4.1); the integral of THIS record, on Fk, is 267.5 kN.m = 1.033x — friction only ever adds.

CALIBRATION is read from the page's own ticks and checked against two independent things:
the base-moment axis (top) must imply the lever hF = 4560 mm, and the ductility ticks on the
zero-force line must sit at multiples of Delta_y = 15.4 mm. The page is rotated: force runs along
page x (positive to the LEFT), displacement along page y (positive UP, "nach Sueden").

Requires `pdftocairo` (poppler). Run from src/:
    uv run python examples/katrin_wall/digitize_ibk.py [--pdf PATH] [--plot]
Output: examples/katrin_wall/data/wsh3_ibk239_bild425.npz  (disp_mm, fk_kN — ordered)
        examples/output/katrin_wall/wsh3_ibk239_bild425.png  with --plot
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

from rclattice.study.looptrace import closed_loops, cumulative_work
from rclattice.study.vectorfig import chain_in_order, page_svg, short_segments, spacing, svg_paths

HERE = Path(__file__).resolve().parent
DEFAULT_PDF = ("/Users/cansanliturk/Desktop/Master/Literature/Shearwall/IBK239_Dazio_Wenk_Bachmann_1999/"
               "IBK239_Dazio_Wenk_Bachmann_1999_Versuche_Stahlbetontragwaende.pdf")
PAGE = 89                   # report page 84: Bild 4.25, Wand WSH3
H_F = 4560.0                # lever of the actuator above the foundation top, mm
DELTA_Y = 15.4              # yield displacement, mm (the mu ticks)
FORCE_TICK = 100.0          # kN between force ticks (bottom edge)
DISP_TICK = 10.0            # mm between displacement ticks (right edge)
MOMENT_TICK = 500.0         # kN.m between moment ticks (top edge)
CURVE_WIDTH = 0.135         # stroke width of the record
FRAME_WIDTH = 0.269         # stroke width of the frame, zero axes and ticks
ED_REPORT = 259.0           # Table 4.1, dissipated energy on Fw, kJ
FK_MAX = 454.3              # report p. 83: largest piston force, KS46 at Dw = 77.2 mm


def calibrate(paths):
    """`(x_zero, kN_per_pt, y_zero, mm_per_pt, checks)` from ticks + the two zero-axis lines."""
    # frame and zero axes are short polylines (a long stroke plus a tick stub) at the frame width:
    # collect their long straight SEGMENTS; the frame gives the outermost, the zero lines lie inside
    vsegs, hsegs = [], []
    for p in paths:
        if p.width != FRAME_WIDTH or len(p.points) > 8:
            continue
        for a, b in zip(p.points, p.points[1:]):
            if abs(a[0] - b[0]) < 0.3 and abs(a[1] - b[1]) > 300:
                vsegs.append((float(a[0]), min(a[1], b[1]), max(a[1], b[1])))
            elif abs(a[1] - b[1]) < 0.3 and abs(a[0] - b[0]) > 300:
                hsegs.append((float(a[1]), min(a[0], b[0]), max(a[0], b[0])))
    x_left, x_right = min(s[0] for s in vsegs), max(s[0] for s in vsegs)
    y_top, y_bot = min(s[0] for s in hsegs), max(s[0] for s in hsegs)
    inner_v = sorted({round(s[0], 2) for s in vsegs if x_left + 5 < s[0] < x_right - 5})
    inner_h = sorted({round(s[0], 2) for s in hsegs if y_top + 5 < s[0] < y_bot - 5})
    if len(inner_v) != 1 or len(inner_h) != 1:
        raise RuntimeError(f"expected one zero line per axis, got {inner_v} / {inner_h}")
    x_zero, y_zero = inner_v[0], inner_h[0]
    hor, ver = short_segments(paths)
    force_ticks = [x for x, y0, y1 in ver if abs(y1 - y_bot) < 0.5]
    moment_ticks = [x for x, y0, y1 in ver if abs(y0 - y_top) < 0.5]
    disp_ticks = [y for x0, x1, y in hor if abs(x1 - x_right) < 0.5 or abs(x0 - x_right) < 4.0]
    mu_ticks = [y for x0, x1, y in hor if abs(x1 - x_zero) < 0.5]
    kn_per_pt = FORCE_TICK / spacing(force_ticks)
    mm_per_pt = DISP_TICK / spacing(disp_ticks)
    lever = (MOMENT_TICK / spacing(moment_ticks)) / kn_per_pt * 1e3          # mm
    mu = spacing(mu_ticks) * mm_per_pt
    checks = {"lever_mm": lever, "lever_over_hF": lever / H_F, "mu_tick_mm": mu,
              "mu_tick_over_dy": mu / DELTA_Y}
    for k in ("lever_over_hF", "mu_tick_over_dy"):
        if abs(checks[k] - 1.0) > 0.01:
            raise RuntimeError(f"calibration check failed: {k} = {checks[k]:.4f}")
    return x_zero, kn_per_pt, y_zero, mm_per_pt, checks


def extract(pdf: str = DEFAULT_PDF, page: int = PAGE) -> dict:
    paths = svg_paths(page_svg(pdf, page))
    x_zero, kn_per_pt, y_zero, mm_per_pt, checks = calibrate(paths)
    pieces = [p.points for p in paths if p.width == CURVE_WIDTH and len(p.points) > 20]
    pts, worst = chain_in_order(pieces, max_gap=0.05)
    disp = (y_zero - pts[:, 1]) * mm_per_pt
    fk = (x_zero - pts[:, 0]) * kn_per_pt
    return {"disp_mm": disp, "fk_kN": fk, "n_pieces": len(pieces), "worst_gap_pt": worst,
            "mm_per_pt": mm_per_pt, "kN_per_pt": kn_per_pt, **checks}


def main(pdf: str = DEFAULT_PDF, plot: bool = False) -> None:
    d = extract(pdf)
    u, f = d["disp_mm"], d["fk_kN"]
    print(f"Bild 4.25 (IBK 239 p. {PAGE}): {d['n_pieces']} pieces, worst junction {d['worst_gap_pt']:.1e} pt, "
          f"{len(u)} points")
    print(f"calibration: {d['mm_per_pt']:.4f} mm/pt, {d['kN_per_pt']:.4f} kN/pt; moment axis implies "
          f"hF = {d['lever_mm']:.0f} mm ({d['lever_over_hF']:.4f}), mu ticks {d['mu_tick_mm']:.2f} mm "
          f"({d['mu_tick_over_dy']:.4f} of Delta_y)")
    print(f"Fk {f.min():+.1f} .. {f.max():+.1f} kN (report: max {FK_MAX}), Dw {u.min():+.1f} .. {u.max():+.1f} mm, "
          f"ends at ({u[-1]:+.1f} mm, {f[-1]:+.1f} kN) — corner bar fractured just before KS63")
    w = cumulative_work(u, f)
    print(f"total integral of Fk dDw = {w[-1] / 1e3:.1f} kN.m; report Ed on Fw = {ED_REPORT} kJ "
          f"-> {w[-1] / 1e3 / ED_REPORT:.3f}x (piston friction r ~ 0.01 only adds)")
    loops = closed_loops(u, f, delta=6.0, min_amplitude=8.0)
    for L in loops:
        print(f"  closed loop +{L['u_max']:5.1f} / {L['u_min']:6.1f} mm  c{L['cycle']}  "
              f"Fk {L['f_max']:6.1f} / {L['f_min']:6.1f} kN  E = {L['energy'] / 1e3:6.2f} kN.m"
              + ("" if L["closed"] else "  (closed at the next tip)"))
    out = HERE / "data" / "wsh3_ibk239_bild425.npz"
    np.savez_compressed(out, disp_mm=u, fk_kN=f, source=np.array(
        "Dazio, Wenk & Bachmann (1999) IBK Bericht 239, Bild 4.25 (vector), piston force Fk"))
    print(f"saved {out}")
    if plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.plot(u, f, lw=0.6, color="0.15")
        for L in loops:
            ax.plot(u[L["i0"]:L["i1"] + 1], f[L["i0"]:L["i1"] + 1], lw=0.9,
                    label=f"+{L['u_max']:.0f} mm c{L['cycle']}: {L['energy'] / 1e3:.1f} kN.m")
        ax.axhline(0, color="0.6", lw=0.5)
        ax.axvline(0, color="0.6", lw=0.5)
        ax.set(xlabel="top displacement Dw [mm]", ylabel="piston force Fk [kN]",
               title="WSH3 — IBK 239 Bild 4.25, vector record, closed loops")
        ax.legend(fontsize=7, ncol=2, loc="lower right")
        png = HERE.parents[1] / "examples" / "output" / "katrin_wall" / "wsh3_ibk239_bild425.png"
        png.parent.mkdir(parents=True, exist_ok=True)
        fig.tight_layout()
        fig.savefig(png, dpi=130)
        print(f"saved {png}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pdf", default=DEFAULT_PDF)
    ap.add_argument("--plot", action="store_true")
    a = ap.parse_args()
    main(a.pdf, a.plot)
