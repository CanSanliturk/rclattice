"""Read a VECTOR figure out of a PDF page: every stroked path as page-point polylines.

A test record drawn as vector paths is exact: the coordinates are the plotting program's own, in
drawing order, so loops come out ORDERED and no raster tracing is needed (cf. `looptrace`, which
exists for raster figures). The page goes through `pdftocairo -svg` (poppler), which emits every
path with its own `transform="matrix(a,b,c,d,tx,ty)"`; points are mapped through it into SVG page
coordinates (points, y DOWN). Beziers are reduced to their end points: test records are polylines.

First used for VK3 (`examples/vk3_wall/digitize.py`, which keeps its own copy) and for WSH3's
Bild 4.25 in IBK Bericht 239 (`examples/katrin_wall/digitize_ibk.py`).
"""
from __future__ import annotations

import re
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path

import numpy as np

NUM = r'[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?'


@dataclass
class Path2D:
    stroke: str | None          # "r%, g%, b%" as pdftocairo writes it, or None
    width: float | None         # stroke width in points
    dashed: bool
    points: np.ndarray          # (n, 2) page points, y down


def page_svg(pdf: Path | str, page: int) -> str:
    """The SVG text of one PDF page (1-based)."""
    with tempfile.TemporaryDirectory() as tmp:
        dst = Path(tmp) / "page.svg"
        subprocess.run(["pdftocairo", "-svg", "-f", str(page), "-l", str(page), str(pdf), str(dst)],
                       check=True, capture_output=True)
        return dst.read_text()


def svg_paths(svg_text: str) -> list[Path2D]:
    """Every `<path>` in the page body (glyph definitions excluded), in document order."""
    body = svg_text.split("</defs>", 1)[-1]
    out = []
    for p in re.findall(r'<path\b.*?/>', body, re.S):
        d = re.search(r'\sd="([^"]*)"', p)
        if not d:
            continue
        t = re.search(r'transform="matrix\(([^)]*)\)"', p)
        a, b, c, dd, tx, ty = ([float(v) for v in t.group(1).split(',')] if t
                               else [1.0, 0.0, 0.0, 1.0, 0.0, 0.0])
        pts = []
        for op, nums in re.findall(rf'([MLC])\s*((?:{NUM}[\s,]*)+)', d.group(1)):
            v = [float(x) for x in re.findall(NUM, nums)]
            if op == 'C':
                v = v[-2:]
            for i in range(0, len(v) - 1, 2):
                pts.append((a * v[i] + c * v[i + 1] + tx, b * v[i] + dd * v[i + 1] + ty))
        if not pts:
            continue
        col = re.search(r'stroke="rgb\(([^)]*)\)"', p)
        w = re.search(r'stroke-width="([^"]*)"', p)
        out.append(Path2D(col.group(1) if col else None, float(w.group(1)) if w else None,
                          "stroke-dasharray" in p, np.asarray(pts, float)))
    return out


def short_segments(paths: list[Path2D], *, max_len: float = 12.0, min_len: float = 0.5,
                   tol: float = 0.3) -> tuple[list[tuple[float, float, float]], list[tuple[float, float, float]]]:
    """Tick-sized straight strokes: `(horizontal, vertical)` as `(x0, x1, y)` / `(x, y0, y1)`."""
    hor, ver = [], []
    for p in paths:
        if len(p.points) > 5:
            continue
        x, y = p.points[:, 0], p.points[:, 1]
        w, h = np.ptp(x), np.ptp(y)
        if h < tol and min_len < w < max_len:
            hor.append((float(x.min()), float(x.max()), float(y.mean())))
        elif w < tol and min_len < h < max_len:
            ver.append((float(x.mean()), float(y.min()), float(y.max())))
    return hor, ver


def spacing(positions) -> float:
    """Median spacing of a set of (sorted) tick positions; raises if they are not evenly spaced."""
    pos = np.sort(np.unique(np.round(np.asarray(positions, float), 3)))
    if len(pos) < 3:
        raise RuntimeError(f"only {len(pos)} ticks")
    dif = np.diff(pos)
    s = float(np.median(dif))
    if np.ptp(dif) / s > 0.02:
        raise RuntimeError(f"ticks not evenly spaced (spread {np.ptp(dif) / s:.1%})")
    return s


def chain_in_order(pieces: list[np.ndarray], *, max_gap: float) -> tuple[np.ndarray, float]:
    """Concatenate polylines that the plotting program wrote end-to-start in document order.

    Returns `(points, worst_gap)`; raises if any junction is wider than `max_gap` points, which
    would mean the pieces are NOT one ordered record (then reorder by endpoint matching instead)."""
    gaps = [float(np.hypot(*(b[0] - a[-1]))) for a, b in zip(pieces, pieces[1:])]
    worst = max(gaps, default=0.0)
    if worst > max_gap:
        raise RuntimeError(f"pieces are not end-to-start: worst junction gap {worst:.3f} pt")
    return np.vstack([pieces[0]] + [p[1:] for p in pieces[1:]]), worst
