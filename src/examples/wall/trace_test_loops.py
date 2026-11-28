"""SW-NC-FF: the test's hysteresis as ORDERED loops, traced from the raster Fig. 14(b) (D125/D126).

`digitize.py` reads the same figure as an unordered point cloud (for envelopes and overlays). Energy
needs the loops IN ORDER, so this runs `rclattice.study.looptrace.trace_loops` over the blue test curve:
a Viterbi march between the protocol's reversal tips. Accuracy is MEASURED, not assumed: the
SW-NC-FF model's own loops drawn at this figure's scale and traced back read 1.10x in total (D125),
and on WSH3 a raster trace proved worse than its synthetic check (D127) — so treat this test energy as
+-10% or worse, not exact.

Run from src/:  uv run python examples/wall/trace_test_loops.py [--plot]
Output: examples/wall/data/swncff_fig14b_loops.npz  (disp_mm, load_kN — ordered; shear span 2200 mm)
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

import digitize as dg
from rclattice.study.looptrace import Axes, closed_loops, trace_loops

HERE = Path(__file__).resolve().parent
PAGE, DPI = 13, 300
BOX_400DPI = (450, 1500, 1950, 3100)           # search region for the panel frame, at 400 dpi
PEAKS = (2.2, 4.4, 6.6, 11.0, 16.5, 22.0, 33.0, 44.0, 55.0, 66.0, 88.0)   # mm = 0.1 ... 4.0% of 2200
CYCLES = (3, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2)
FIRST = 3                                       # levels below 0.5% are not resolved at this scale


def trace(pdf: str = dg.DEFAULT_PDF) -> dict:
    pg = dg.render(pdf, PAGE, dpi=DPI)
    sc = DPI / 400
    top, bot, left, right = dg.find_box(pg, tuple(int(v * sc) for v in BOX_400DPI))
    box = pg[int(top):int(bot) + 1, int(left):int(right) + 1]
    h, w = box.shape[0] - 1, box.shape[1] - 1
    r, g, b = box[:, :, 0], box[:, :, 1], box[:, :, 2]
    mask = (b > r + 40) & (b > g + 40) & (b > 90)                    # the blue test curve
    ax = Axes(-dg.DISP_LIM, 2 * dg.DISP_LIM / w, dg.LOAD_LIM, -2 * dg.LOAD_LIM / h)
    mask[int(ax.row(min(dg.REPORTED_PEAKS) - 6.0)):, :] = False       # the legend's line sample
    tr = trace_loops(mask, ax, PEAKS, CYCLES, first=FIRST, max_slope=80)
    return {"u": np.asarray(tr["u"]), "f": np.asarray(tr["f"]), "box": box, "trace": tr}


def main(plot: bool = False) -> None:
    d = trace()
    u, f = d["u"], d["f"]
    loops = closed_loops(u, f, delta=3.0, min_amplitude=9.0)
    for L in loops:
        print(f"  closed loop +{L['u_max']:5.1f} / {L['u_min']:6.1f} mm c{L['cycle']}  E = {L['energy'] / 1e3:6.2f} kN.m"
              + ("" if L["closed"] else "  (closed at the next tip)"))
    print(f"sum over closed loops: {sum(L['energy'] for L in loops) / 1e3:.1f} kN.m")
    out = HERE / "data" / "swncff_fig14b_loops.npz"
    np.savez_compressed(out, disp_mm=u, load_kN=f, source=np.array(
        "Sahinkaya et al. (2025) Fig. 14(b), traced by rclattice.study.looptrace (D125/D126)"))
    print(f"saved {out}")
    if plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        tr = d["trace"]
        fig, a = plt.subplots(figsize=(10, 6))
        a.imshow(d["box"].astype(np.uint8))
        a.plot(tr["col"], tr["row"], "r-", lw=0.6)
        a.set_title("SW-NC-FF Fig. 14(b) + traced test path (red)")
        png = HERE.parent / "output" / "wall" / "swncff_fig14b_loops.png"
        png.parent.mkdir(parents=True, exist_ok=True)
        fig.tight_layout()
        fig.savefig(png, dpi=110)
        print(f"saved {png}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--plot", action="store_true")
    main(ap.parse_args().plot)
