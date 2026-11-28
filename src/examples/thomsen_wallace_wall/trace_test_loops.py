"""RW2: the test's hysteresis as ORDERED loops, traced from Orakcal & Wallace (2006) Fig. 8 (D126).

The figure overlays the TEST (thick dashed line) on their ANALYSIS (thin dithered line). A
morphological opening keeps the dashes and drops the dithered line; the page furniture (frame, zero
rules, the inset axial-load history, legend, specimen sketch) is cut by fixed boxes read off the
600 dpi image; `rclattice.study.looptrace.trace_loops` then marches between the protocol's tips.

THE X-AXIS IS THE FLEXURAL DISPLACEMENT (O&W Table 1 col. c), not the applied one the model reports
(D118): compare per protocol LEVEL, and read the test energy as a LOWER bound — the non-flexural part
(18% of the applied at the 2.5% level) dissipates too. Tracer accuracy, measured by drawing cyclic B's
loops at this resolution and tracing them back: +9..+13% at the three largest loops (D126); levels
below 39.6 mm are not resolved (the dashed line is thicker than the loops).

Run from src/:  uv run python examples/thomsen_wallace_wall/trace_test_loops.py [--plot]
Output: examples/thomsen_wallace_wall/data/ow2006_fig8_loops.npz  (disp_flex_mm, load_kN — ordered)
"""
from __future__ import annotations

import argparse
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

from rclattice.study.looptrace import Axes, closed_loops, trace_loops

HERE = Path(__file__).resolve().parent
PDF = HERE / "OrakcalWallace2006_ACI103-S21_RW2.pdf"
PAGE = 6                                    # the page holding Fig. 8 (one embedded raster)
LEVELS = (1.25, 4.2, 10.25, 16.65, 23.95, 39.6, 54.4, 70.55)   # flexural mm, O&W Table 1 col. c
CYCLES = (2,) * 8
FIRST = 2
OPENING, DILATION = 2, 4


def figure(pdf: Path = PDF) -> np.ndarray:
    """The Fig. 8 raster at its native resolution, as a boolean 'ink' image."""
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdfimages", "-png", "-f", str(PAGE), "-l", str(PAGE), str(pdf), f"{tmp}/ow8"],
                       check=True, capture_output=True)
        return np.array(Image.open(f"{tmp}/ow8-000.png").convert("L")) > 128


def trace(pdf: Path = PDF) -> dict:
    im = figure(pdf)
    # axes from the frame and zero rules: rows 213 (+200 kN) / 1329 (-200), cols 299 (-80 mm) / 1971.5 (+80)
    du = 160.0 / (1971.5 - 299.0)
    df = -400.0 / (1329.0 - 213.0)
    ax = Axes(-80.0 - du * 299.0, du, 200.0 - df * 213.0, df)
    test = ndimage.binary_opening(im, structure=np.ones((OPENING + 1, OPENING + 1)))
    test[:220, :] = test[1322:, :] = False
    test[:, :306] = test[:, 1965:] = False
    test[765:778, :] = False
    test[:, 1129:1142] = False
    test[975:1265, 1395:1965] = False          # inset P_ax history
    test[225:365, 1140:1610] = False            # legend
    test[220:700, 380:900] = False              # sketch, text, arrows
    test[695:750, 380:620] = False              # sketch ground block
    lab, n = ndimage.label(test)
    sz = ndimage.sum(test, lab, range(1, n + 1))
    for i, s in enumerate(sz):
        if s < 12:
            test[lab == i + 1] = False
    mask = ndimage.binary_dilation(test, iterations=DILATION)
    tr = trace_loops(mask, ax, LEVELS, CYCLES, first=FIRST, max_slope=200)
    return {"u": np.asarray(tr["u"]), "f": np.asarray(tr["f"]), "image": im, "trace": tr}


def main(plot: bool = False) -> None:
    d = trace()
    u, f = d["u"], d["f"]
    loops = closed_loops(u, f, delta=5.0, min_amplitude=30.0)
    for L in loops:
        print(f"  closed loop +{L['u_max']:5.1f} / {L['u_min']:6.1f} mm (flexural) c{L['cycle']}  "
              f"E = {L['energy'] / 1e3:6.2f} kN.m" + ("" if L["closed"] else "  (closed at the next tip)"))
    out = HERE / "data" / "ow2006_fig8_loops.npz"
    np.savez_compressed(out, disp_flex_mm=u, load_kN=f, source=np.array(
        "Orakcal & Wallace (2006) Fig. 8 test (dashed), flexural axis, traced by rclattice.study.looptrace (D126)"))
    print(f"saved {out}")
    if plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        tr = d["trace"]
        fig, a = plt.subplots(figsize=(11, 7))
        a.imshow(~d["image"], cmap="gray", alpha=0.4)
        a.plot(tr["col"], tr["row"], "r-", lw=0.6)
        a.set_xlim(300, 1970)
        a.set_ylim(1330, 210)
        a.set_title("RW2, O&W (2006) Fig. 8 + traced test path (red)")
        png = HERE.parent / "output" / "thomsen_wallace_wall" / "ow2006_fig8_loops.png"
        png.parent.mkdir(parents=True, exist_ok=True)
        fig.tight_layout()
        fig.savefig(png, dpi=100)
        print(f"saved {png}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--plot", action="store_true")
    main(ap.parse_args().plot)
