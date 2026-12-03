"""Comparison charts of the "Lattice Wall Results — Facts Sheet", redrawn from the runs' own data
with the FINER test records (advisor item of 2026-11-24, D135).

What changed against the charts this replaces: the test is no longer a fat pixel cloud (RW2,
Aldemir) or a 7-13 point backbone (WSH3, SW-NC-FF). It is

  * RW2       the ORDERED trace of Orakcal & Wallace (2006) Fig. 8 (`ow2006_fig8_loops.npz`);
  * Aldemir   the same Fig. 10(b) cloud of Aydin et al. (2019), THINNED to the centre of the drawn
              line (no ordered trace exists for it);
  * WSH3      the MEASURED record of IBK Bericht 239 (`wsh3_ibk239_pp.npz`, 3,335 samples);
  * SW-NC-FF  the ordered trace of Sahinkaya et al. (2025) Fig. 14(b) (`swncff_fig14b_loops.npz`).

Run from `src/`:   uv run python examples/doc/facts_sheet_figures.py
Figures land in `examples/output/facts_sheet/`. The model series of the study-harness runs sit in
`data.json` files of 0.1-2.5 GB; they are pulled out once by memory map into
`examples/output/facts_sheet/cache/*.npz` (never `json.load` those files).
"""
from __future__ import annotations

import glob
import json
import mmap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import ndimage

from rclattice.study.looptrace import reversals

EX = Path(__file__).resolve().parents[1]
OUT = EX / "output" / "facts_sheet"
CACHE = OUT / "cache"

# palette: the dataviz reference instance (validated: slots 1-3, light surface)
SURFACE, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3de"
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
TEST = "#6f6e69"          # the test record: neutral ink, drawn thin

RUNS = {
    "rw2_push": "thomsen_wallace_wall/study/2026-11-03_225852_pushover_*gfcbe195*",
    "rw2_cyc": "thomsen_wallace_wall/study/2026-11-04_154539_cyclic_*gfcbe195*",
    "ald_push": "aydin_aldemir_wall/study/2026-09-08_215009_pushover_*",
    "ald_cyc": "aydin_aldemir_wall/study/2026-09-10_074239_cyclic_*",
}


# ------------------------------------------------------------------------------- data loading
def harness_series(key: str, *, keep: int = 400_000) -> tuple[np.ndarray, np.ndarray]:
    """(top displacement mm, base shear kN) of a study-harness run, decimated, cached as npz."""
    CACHE.mkdir(parents=True, exist_ok=True)
    cache = CACHE / f"{key}.npz"
    if cache.exists():
        d = np.load(cache)
        return d["u"], d["f"]
    path = glob.glob(str(EX / "output" / RUNS[key] / "data.json"))[0]
    res = {}
    with open(path, "rb") as fh, mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ) as m:
        for k in ("disp", "shear"):
            a = m.find(b"[", m.find(b'"' + k.encode() + b'": '))
            b = m.find(b"]", a)
            res[k] = np.array(m[a + 1:b].decode().split(","), dtype=float)
    step = max(1, len(res["disp"]) // keep)
    u, f = res["disp"][::step], res["shear"][::step] / 1e3
    np.savez(cache, u=u, f=f)
    return u, f


def wall_json(path: Path, span_mm: float) -> tuple[np.ndarray, np.ndarray]:
    """(displacement mm, shear kN) of a `wall` / `katrin_wall` cyclic run (drift % -> mm)."""
    m = json.load(open(path))
    return np.asarray(m["drift_pct"]) / 100.0 * span_mm, np.asarray(m["shear_kN"])


def thin_cloud(cloud: np.ndarray) -> np.ndarray:
    """A pixel cloud of a THICK drawn line -> points on the line's centre.

    The cloud is put back on its pixel grid, and a pixel is kept when its distance to the
    background is a local maximum (the ridge of the distance transform, i.e. the medial axis)."""
    x, y = cloud[:, 0], cloud[:, 1]
    dx = np.median(np.diff(np.unique(np.round(x, 6))))    # the pixel pitch (the clip line adds
    dy = np.median(np.diff(np.unique(np.round(y, 6))))    # one off-grid column, hence the median)
    ix = np.rint((x - x.min()) / dx).astype(int)
    iy = np.rint((y - y.min()) / dy).astype(int)
    img = np.zeros((iy.max() + 3, ix.max() + 3), bool)
    img[iy + 1, ix + 1] = True
    dist = ndimage.distance_transform_edt(img)
    ridge = img & (dist >= ndimage.maximum_filter(dist, size=3) - 1e-9)
    ry, rx = np.nonzero(ridge)
    return np.column_stack([(rx - 1) * dx + x.min(), (ry - 1) * dy + y.min()])


def first_tips(u, f, *, delta: float, min_amp: float, grow: float = 1.05, trail: int = 0):
    """Loop tips of the FIRST cycle at each new amplitude, per side: [(u, f)] for + and for -.

    A reversal counts when it exceeds every earlier one on its side by `grow`. For a TEST record
    (`trail = 0`) the tip force is the largest of the 7 samples about the reversal (the tip of a
    degrading loop sits just before it). For a MODEL run `trail` is the number of samples before
    the reversal that are averaged: the dynamic-relaxation shear rings, and the raw maximum reads
    the crest of the ringing (up to 3% high on SW-NC-FF at 20% damping; 60 samples is two
    fundamental periods, 0.4 mm of travel on a branch that is flat there)."""
    out = {1: [], -1: []}
    best = {1: 0.0, -1: 0.0}
    for i, _ in reversals(u, delta=delta):
        s = 1 if u[i] > 0 else -1
        if abs(u[i]) < min_amp or abs(u[i]) < grow * best[s]:
            continue
        best[s] = abs(u[i])
        if trail:
            out[s].append((float(u[i]), float(np.mean(f[max(0, i - trail + 1):i + 1]))))
            continue
        lo, hi = max(0, i - 3), min(len(f), i + 4)
        out[s].append((float(u[i]), float(s * np.max(s * np.asarray(f[lo:hi])))))
    return out


# ------------------------------------------------------------------------------------ drawing
def new_axes(span_mm: float, title: str):
    fig, ax = plt.subplots(figsize=(7.6, 4.8), dpi=170, facecolor=SURFACE)
    ax.set_facecolor(SURFACE)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(INK2)
        ax.spines[side].set_linewidth(0.8)
    ax.grid(color=GRID, lw=0.7)
    ax.set_axisbelow(True)
    ax.axhline(0.0, color=INK2, lw=0.6)
    ax.axvline(0.0, color=INK2, lw=0.6)
    ax.tick_params(colors=INK2, labelsize=9)
    ax.set_xlabel("top displacement (mm)", color=INK, fontsize=10)
    ax.set_ylabel("base shear (kN)", color=INK, fontsize=10)
    top = ax.secondary_xaxis("top", functions=(lambda mm: mm / span_mm * 100.0,
                                               lambda d: d * span_mm / 100.0))
    top.set_xlabel("drift (%)", color=INK, fontsize=10)
    top.tick_params(colors=INK2, labelsize=9)
    top.spines["top"].set_color(INK2)
    top.spines["top"].set_linewidth(0.8)
    ax.set_title(title, color=INK, fontsize=11, loc="left", pad=10)
    return fig, ax


def finish(fig, ax, name: str, *, loc: str = "lower right") -> None:
    leg = ax.legend(fontsize=8, loc=loc, frameon=True, facecolor=SURFACE, edgecolor=GRID,
                    framealpha=0.95, handlelength=2.4)
    for t in leg.get_texts():
        t.set_color(INK)
    fig.tight_layout()
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / name, facecolor=SURFACE)
    plt.close(fig)
    print("wrote", OUT / name)


def test_line(ax, u, f, label: str, *, zorder: int = 3, dots: bool = True) -> None:
    """An ORDERED test record: a hairline through tiny sample dots."""
    ax.plot(u, f, color=TEST, lw=0.55, zorder=zorder, label=label,
            marker="o" if dots else None, ms=0.9, mew=0, mfc=TEST)


def harness_chart(name, title, span, model, model_label, ref, test, *, clip=None, cyclic=False,
                  loc="lower right"):
    """Model against the test loops, the test envelope and Aydin's horizon-1.5 lattice."""
    fig, ax = new_axes(span, title)
    kind, tu, tf, tlabel = test
    if kind == "line":
        test_line(ax, tu, tf, tlabel, zorder=4 if cyclic else 2)
    else:
        ax.scatter(tu, tf, s=3.0, color=TEST, lw=0, zorder=4 if cyclic else 2, label=tlabel)
    ax.plot(ref["mono_x"], ref["mono_y"], color=INK, lw=1.1, ls=(0, (4, 3)), zorder=5,
            label="test envelope (upper bound)")
    ax.plot(ref["aydin15_x"], ref["aydin15_y"], color=AQUA, lw=1.4, zorder=3,
            label="Aydin et al. (2019) lattice, horizon 1.5d")
    ax.plot(model[0], model[1], color=BLUE, lw=1.0 if cyclic else 1.8, zorder=3 if cyclic else 6,
            label=model_label)
    if clip is not None:
        ax.axvline(clip, color=INK2, lw=0.8, ls=":")
    finish(fig, ax, name, loc=loc)


def loops_chart(name, title, span, model, model_label, test, test_label, *, color=BLUE,
                smooth: int = 0):
    """`smooth` = width in samples of a centred moving average on the model shear (display only:
    a 20%-damped dynamic-relaxation run rings by +/-20 kN, which hides the loops)."""
    fig, ax = new_axes(span, title)
    mf = np.convolve(model[1], np.ones(smooth) / smooth, mode="same") if smooth else model[1]
    ax.plot(model[0], mf, color=color, lw=0.9, zorder=3, label=model_label)
    test_line(ax, test[0], test[1], test_label, zorder=4)
    finish(fig, ax, name)


def tips_chart(name, title, span, series, *, loc="lower right"):
    """First-cycle loop tips per amplitude level: one line of markers per record."""
    fig, ax = new_axes(span, title)
    for label, color, tips, marker in series:
        for side in (1, -1):                      # the two directions are separate lines
            pts = sorted(tips[side])
            ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, lw=1.6, marker=marker,
                    ms=5.5, mec=SURFACE, mew=1.0, zorder=4 if color == TEST else 3,
                    label=label if side == 1 else None)
    finish(fig, ax, name, loc=loc)


# --------------------------------------------------------------------------------------- main
def main() -> None:
    # ---- RW2: ordered test trace (flexural displacement axis, D118)
    ref = np.load(EX / "thomsen_wallace_wall/data/fig9b.npz")
    t = np.load(EX / "thomsen_wallace_wall/data/ow2006_fig8_loops.npz")
    rw2_test = ("line", t["disp_flex_mm"], t["load_kN"],
                "test, Orakcal & Wallace (2006) Fig. 8, digitized curve")
    harness_chart("rw2_pushover_optionB.png", "RW2 — pushover against the test",
                  3660.0, harness_series("rw2_push"), "this study, best pushover", ref, rw2_test)
    harness_chart("rw2_cyclic_B.png", "RW2 — cyclic analysis against the test", 3660.0,
                  harness_series("rw2_cyc"), "this study, best cyclic analysis", ref, rw2_test, cyclic=True)

    # ---- Aldemir: the Fig. 10(b) cloud thinned to the line centre
    ref = np.load(EX / "aydin_aldemir_wall/data/fig10b.npz")
    thin = thin_cloud(ref["cloud"])
    print(f"Aldemir cloud {len(ref['cloud'])} -> {len(thin)} centre-line points")
    ald_test = ("dots", thin[:, 0], thin[:, 1],
                "test, Aydin et al. (2019) Fig. 10(b), points on the line centre (to +16 mm)")
    harness_chart("aldemir_pushover.png", "Aldemir — pushover to 1.5% drift against the test", 2250.0,
                  harness_series("ald_push"), "this study, pushover", ref, ald_test, clip=16.0,
                  loc="upper left")
    harness_chart("aldemir_cyclic.png", "Aldemir — cyclic analysis to 1.5% drift against the test", 2250.0,
                  harness_series("ald_cyc"), "this study, cyclic analysis", ref, ald_test, clip=16.0,
                  cyclic=True, loc="upper left")

    # ---- WSH3: the measured record
    t = np.load(EX / "katrin_wall/data/wsh3_ibk239_pp.npz")
    tu, tf = t["disp_mm"], t["fk_kN"]
    mu, mf = wall_json(EX / "output/katrin_wall/runs/2026-08-25_cyclic_1p02_gf2/"
                            "wsh3_cyclic_dynamic_data.json", 4550.0)
    tlabel = "test, measured data (IBK Bericht 239, 3,335 readings)"
    loops_chart("wsh3_loops.png", "WSH3 — cyclic analysis to 1.02% drift against the measured test",
                4560.0, (mu, mf), "this study, cyclic analysis to 1.02% drift (no P-delta)", (tu, tf), tlabel)
    tips_chart("wsh3_tips.png", "WSH3 — peak force of the first cycle at each drift level", 4560.0, [
        (tlabel, TEST, first_tips(tu, tf, delta=6.0, min_amp=3.0), "o"),
        ("this study, cyclic analysis to 1.02% drift (no P-delta)", BLUE,
         first_tips(mu, mf, delta=3.0, min_amp=3.0, trail=60), "s")])

    # ---- SW-NC-FF: the ordered trace
    t = np.load(EX / "wall/data/swncff_fig14b_loops.npz")
    tu, tf = t["disp_mm"], t["load_kN"]
    best = wall_json(EX / "output/wall/temp_kutay_wall/wall_cyclic_dynamic_data.json", 2200.0)
    lean = wall_json(EX / "output/wall/runs/2026-11-26_cyclic_4pct_lean/"
                          "wall_cyclic_dynamic_data.json", 2200.0)
    tlabel = "test, Sahinkaya et al. (2025) Fig. 14(b), digitized curve"
    loops_chart("swncff_loops.png", "SW-NC-FF — cyclic analysis to 4% drift against the test", 2200.0,
                best, "this study, best analysis (no P-delta)", (tu, tf), tlabel)
    loops_chart("swncff_loops_pdelta.png", "SW-NC-FF — cyclic analysis with P-delta against the test",
                2200.0, lean, "this study, with P-delta (moving average over 61 steps)", (tu, tf),
                tlabel, color=ORANGE, smooth=61)
    tips_chart("swncff_tips.png", "SW-NC-FF — peak force of the first cycle at each drift level", 2200.0, [
        (tlabel, TEST, first_tips(tu, tf, delta=3.0, min_amp=9.0), "o"),
        ("this study, best analysis (no P-delta)", BLUE,
         first_tips(*best, delta=3.0, min_amp=9.0, trail=60), "s"),
        ("this study, with P-delta", ORANGE,
         first_tips(*lean, delta=3.0, min_amp=9.0, trail=60), "D")])


if __name__ == "__main__":
    main()
