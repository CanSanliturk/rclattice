"""Digitize the measured base strain profiles of SW-NC-FF from Figure 15d of the source paper.

Fig. 15d (Sahinkaya et al. 2025, Buildings 15, 4501, p. 14) plots the average vertical concrete
strain read by the row of vertical LVDTs across the wall base, one profile per drift level up to
2.5%. The six LVDTs sit at x = 65, 240, 415, 585, 760, 935 mm along the wall length (Fig. 10, the
65 / 175 / 175 / 170 / 175 / 175 / 65 chain), each over a 250 mm gauge straddling the wall-pedestal
interface. The figure's load arrow points LEFT, so x = 65 is the compression edge.

What is read, and how:
- The figure is an embedded 300 dpi RASTER (no vector paths on that page), so it is taken out of the
  PDF at its native pixels with `pdfimages`, not re-rendered.
- Axes are calibrated on their own TICKS (10 on the strain axis, 11 on the length axis), and the
  tick spacing is checked to be uniform before anything is read.
- The 1.5 / 2.0 / 2.5% profiles are separated by COLOUR (green / red / blue). The 1.0% profile is
  the thick black line, followed by continuity from both ends.
- Each profile is a polyline through the six LVDT markers, so the value AT a marker is a straight-line
  fit on each side of it (the marker's own "+" is skipped) evaluated at the marker; the two sides
  agree to < 0.0007 strain on every interior marker, which is the read error.
- The five thin black lines below 1.0% are separable only on the TENSION half (x = 760 and 935 mm);
  on the compression half they merge with each other and with the zero line, so they are stored as
  NaN there rather than guessed. Their levels are INFERRED by order: the paper's displacement-
  controlled levels below 1.0% are 0.3 / 0.5 / 0.75%, and the two smallest lines are taken to be the
  force-controlled stages before them (stored with level NaN).

Self-check printed: the zero crossing (neutral-axis depth from the compression edge) of the
digitized profiles, against the paper's "close to 200 mm" (Sec. 3).

Requires `pdfimages` (poppler). Run from src/:
    uv run python examples/wall/digitize_fig15.py [--pdf PATH] [--page 14]
Output: examples/wall/data/swncff_fig15d.npz
"""

from __future__ import annotations

import argparse
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

DEFAULT_PDF = ("/Users/cansanliturk/Desktop/Master/Literature/Shearwall/"
               "Behavior of Nonconforming Flexure-Controlled RC Structural_Walls_"
               "Under_Reversed_Cyclic_Lateral_Loading.pdf")
OUT = Path(__file__).resolve().parent / "data" / "swncff_fig15d.npz"

LVDT_X = np.array([65.0, 240.0, 415.0, 585.0, 760.0, 935.0])   # mm from the compression edge (Fig. 10)
GAUGE = 250.0                                                    # mm (Fig. 15d inset)
FIG15_SIZE = (1477, 1440)            # the embedded Fig. 15 image, all four panels
PANEL_D = (730, 690, 1477, 1440)     # crop box of panel (d) within it
STRAIN_TICKS = np.round(np.arange(0.07, -0.0201, -0.01), 3)      # top to bottom
LENGTH_TICKS = np.arange(0.0, 1000.1, 100.0)
SKIP = 7                              # px either side of a marker column ignored (its "+")
SIDE = 40                             # px of line used either side of a marker


def extract_panel(pdf: str, page: int) -> np.ndarray:
    """Panel (d) of Fig. 15 at the PDF's own pixels, as an int RGB array."""
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["pdfimages", "-png", "-f", str(page), "-l", str(page), pdf, f"{td}/img"],
                       check=True)
        imgs = sorted(Path(td).glob("img-*.png"), key=lambda p: -p.stat().st_size)
        im = Image.open(imgs[0])
        if im.size != FIG15_SIZE:
            raise ValueError(f"page {page}'s largest image is {im.size}, expected Fig. 15 at {FIG15_SIZE}")
        return np.asarray(im.convert("RGB").crop(PANEL_D)).astype(int)


def _runs(mask: np.ndarray, offset: int = 0) -> list[tuple[float, int]]:
    """(centre, width) of each run of True in a 1-D mask."""
    idx = np.flatnonzero(mask)
    if idx.size == 0:
        return []
    out, start, prev = [], idx[0], idx[0]
    for i in idx[1:]:
        if i != prev + 1:
            out.append(((start + prev) / 2 + offset, prev - start + 1))
            start = i
        prev = i
    out.append(((start + prev) / 2 + offset, prev - start + 1))
    return out


def calibrate(im: np.ndarray) -> tuple:
    """Axis mapping from the tick marks: `(row->strain, strain->row, mm->col, axis_col, axis_row)`."""
    dark = (im < 110).all(axis=2)
    h, w = dark.shape
    axis_col = int(np.argmax(dark[:, w // 2:].sum(0))) + w // 2      # the vertical strain axis
    axis_row = int(np.argmax(dark[h // 2:, :].sum(1))) + h // 2      # the horizontal length axis
    yt = [y for y, _ in _runs(dark[:, axis_col + 3:axis_col + 9].all(1))]
    xt = [x for x, _ in _runs(dark[axis_row + 3:axis_row + 11, :].all(0))]
    if len(yt) != len(STRAIN_TICKS) or len(xt) != len(LENGTH_TICKS):
        raise ValueError(f"found {len(yt)} strain ticks / {len(xt)} length ticks, expected "
                         f"{len(STRAIN_TICKS)} / {len(LENGTH_TICKS)}")
    for name, t in (("strain", yt), ("length", xt)):
        d = np.diff(t)
        if d.max() - d.min() > 1.5:
            raise ValueError(f"{name} ticks not uniform: spacing {d.min():.1f}-{d.max():.1f} px")
    ky = np.polyfit(yt, STRAIN_TICKS, 1)
    kx = np.polyfit(LENGTH_TICKS, xt, 1)
    return (lambda row: np.polyval(ky, row)), (lambda s: (s - ky[1]) / ky[0]), \
        (lambda mm: np.polyval(kx, mm)), axis_col, axis_row


def _value_at_markers(pts: np.ndarray, cols: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Row at each marker column from straight-line fits either side; and the L/R disagreement."""
    vals, gaps = [], []
    for kc in cols:
        side = []
        for lo, hi in ((kc - SIDE, kc - SKIP), (kc + SKIP, kc + SIDE)):
            p = pts[(pts[:, 0] >= lo) & (pts[:, 0] <= hi)] if len(pts) else pts
            if len(p) >= 5:
                side.append(np.polyval(np.polyfit(p[:, 0], p[:, 1], 1), kc))
        vals.append(np.mean(side) if side else np.nan)
        gaps.append(abs(side[0] - side[1]) if len(side) == 2 else np.nan)
    return np.array(vals), np.array(gaps)


def _near_marker(c: float, cols: np.ndarray) -> bool:
    return bool(np.min(np.abs(cols - c)) < SKIP)


def trace_colour(mask: np.ndarray, cols: np.ndarray, inset_right: int, inset_bottom: int) -> np.ndarray:
    """Mean row of a coloured line in every column between the end markers (the blue dotted
    measurement lines of the inset drawing are excluded by position)."""
    pts = []
    for c in range(int(cols[0]) - 2, int(cols[-1]) + 3):
        if _near_marker(c, cols):
            continue
        top = inset_bottom if c < inset_right else 0
        rr = np.flatnonzero(mask[top:, c]) + top
        if rr.size:
            pts.append((c, rr.mean()))
    return np.array(pts)


def trace_grey(grey: np.ndarray, seed: tuple[int, float], cols: np.ndarray, *, c_min: float,
               c_max: float, tol: float = 1.5) -> np.ndarray:
    """Follow one black line from `seed` in both directions by continuity (linear prediction from
    the last points, accept a run that contains the prediction)."""
    c0, y0 = seed
    pts = [(c0, y0)]
    for step in (-1, 1):
        seq, c = [(c0, y0)], c0
        while c_min <= c + step <= c_max:
            c += step
            if _near_marker(c, cols):
                continue
            p = np.array(seq[-8:])
            pred = np.polyval(np.polyfit(p[:, 0], p[:, 1], 1), c) if len(p) >= 4 else p[-1, 1]
            best = None
            for y, w in _runs(grey[:, c]):
                if y - w / 2 - tol <= pred <= y + w / 2 + tol:
                    v = pred if w > 5 else y
                    if best is None or abs(v - pred) < abs(best - pred):
                        best = v
            if best is not None:
                seq.append((c, best))
        pts += seq[1:]
    return np.array(sorted(pts))


def digitize(pdf: str = DEFAULT_PDF, page: int = 14) -> dict:
    im = extract_panel(pdf, page)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    row2s, s2row, mm2col, axis_col, axis_row = calibrate(im)
    per_px = abs(row2s(1.0) - row2s(0.0))              # strain per pixel row
    cols = mm2col(LVDT_X)
    grey = (np.abs(r - g) < 12) & (np.abs(g - b) < 12) & (r < 215)
    grey[axis_row - 2:, :] = False                     # the length axis and below
    grey[:, axis_col - 2:] = False                     # the strain axis and right of it
    # The inset (wall sketch + blue dotted measurement lines) occupies the top left, ending above
    # the strain-zero line; every profile in that column band lies below it.
    zero_row = float(s2row(0.0))
    inset_right, inset_bottom = int(mm2col(400.0)), int(s2row(0.015))

    colour = {2.5: (b > 200) & (r < 80) & (g < 80),
              2.0: (r > 200) & (g < 80) & (b < 80),
              1.5: (np.abs(r - 42) < 30) & (np.abs(g - 150) < 35) & (np.abs(b - 96) < 35)}
    levels, strains, gaps, inferred = [], [], [], []
    for lev, m in colour.items():
        rows, gap = _value_at_markers(trace_colour(m, cols, inset_right, inset_bottom), cols)
        levels.append(lev); strains.append(row2s(rows)); gaps.append(gap); inferred.append(False)

    # 1.0%: the thick black line. Seed it where it is unambiguous at each end: on the tension half
    # it is the LOWEST line of 3+ px in the band holding it and its "1.0%" label (the label sits
    # above it, the thin sub-1% lines below are 2 px); on the compression half it is the LOWEST dark
    # run under the zero cluster (every smaller level sits above it).
    c_r = int((cols[-2] + cols[-1]) / 2)
    band = [(y, w) for y, w in _runs(grey[:, c_r]) if w >= 3 and zero_row - 140 < y < zero_row - 60]
    c_l = int(cols[0] + 15)
    low = [(y, w) for y, w in _runs(grey[:, c_l]) if zero_row + 5 < y < zero_row + 45]
    pts = np.vstack([trace_grey(grey, (c_r, max(band)[0]), cols,
                                c_min=cols[2], c_max=cols[-1] + 2),
                     trace_grey(grey, (c_l, max(low)[0]), cols, c_min=cols[0] - 2, c_max=cols[2])])
    rows, gap = _value_at_markers(pts, cols)
    levels.append(1.0); strains.append(row2s(rows)); gaps.append(gap); inferred.append(False)

    # Thin lines below 1.0%: read only at the two tension-side markers, between which every one of
    # them is a separate run. Seeded at the midpoint column, ordered top (largest) to bottom.
    thin = [y for y, w in _runs(grey[:, c_r]) if w <= 3 and zero_row - 85 < y < zero_row - 3]
    for i, y0 in enumerate(thin):
        p = trace_grey(grey, (c_r, y0), cols, c_min=cols[-2] - SIDE, c_max=cols[-1] + 2, tol=1.0)
        rows, gap = _value_at_markers(p, cols)
        rows[:4] = np.nan
        lev = (0.75, 0.5, 0.3)[i] if i < 3 else np.nan
        levels.append(lev); strains.append(row2s(rows)); gaps.append(gap); inferred.append(True)

    return {"x_mm": LVDT_X, "gauge_mm": GAUGE, "level_pct": np.array(levels, float),
            "strain": np.array(strains), "side_gap": np.array(gaps) * per_px,
            "level_inferred": np.array(inferred),
            "source": "Sahinkaya et al. (2025) Buildings 15:4501, Fig. 15d, p. 14 (raster, 300 dpi)"}


def neutral_axis_depth(x: np.ndarray, eps: np.ndarray) -> float:
    """First zero crossing from the compression edge, by linear interpolation between markers."""
    ok = ~np.isnan(eps)
    x, eps = x[ok], eps[ok]
    for i in range(len(x) - 1):
        if eps[i] <= 0.0 < eps[i + 1]:
            return float(x[i] + (0.0 - eps[i]) / (eps[i + 1] - eps[i]) * (x[i + 1] - x[i]))
    return float("nan")


def main(pdf: str = DEFAULT_PDF, page: int = 14) -> None:
    d = digitize(pdf, page)
    print(f"{'level %':>8} " + " ".join(f"{x:>8.0f}" for x in d["x_mm"]) + "   NA depth   max L/R gap")
    for lev, e, gap, inf in zip(d["level_pct"], d["strain"], d["side_gap"], d["level_inferred"]):
        tag = f"{lev:.2f}" + ("?" if inf else " ") if lev == lev else " force?"
        na = neutral_axis_depth(d["x_mm"], e)
        g = np.nanmax(gap) if np.any(~np.isnan(gap)) else float("nan")
        print(f"{tag:>8} " + " ".join(f"{v:+8.4f}" for v in e)
              + (f"   {na:6.0f} mm" if na == na else "          ") + f"   {g:.5f}")
    print("paper Sec. 3: neutral-axis depth 'close to 200 mm' before strength degradation")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    np.savez(OUT, **d)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--pdf", default=DEFAULT_PDF)
    p.add_argument("--page", type=int, default=14)
    a = p.parse_args()
    main(a.pdf, a.page)
