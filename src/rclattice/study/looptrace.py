"""Ordered loops and dissipated energy from a hysteresis record — a run's own series, or a RASTER
figure of a test (advisor decision 2026-11-26: energy dissipation of the experiment and the model).

Two parts.

`cumulative_work` / `cycle_table` work on any ORDERED (displacement, force) series: the model's own
output, or a traced test record. Energy is the path integral of F du, so order is everything — a
pixel cloud has no energy.

`trace_loops` recovers that order from a binary image of the curve, using what is known about
the test rather than the pixels alone:

  * the PROTOCOL gives the reversal displacements and their order, so every branch has a known
    start and end column, and displacement is monotonic along it — a branch is a function
    row(col), found by a Viterbi march one column at a time;
  * the first time an amplitude is reached the curve is the ENVELOPE, so that loop tip is the
    outermost drawn pixel at that displacement — the tips are read from the image, not guessed;
  * a first cycle re-joins the envelope at the PREVIOUS tip on its way to the new one, so that
    tip is a waypoint;
  * the state is (row, slope) and the cost is "pixels off the drawn line" plus a penalty on
    CHANGE of slope, so at a crossing the path keeps its direction; a branch must LEAVE a tip on
    the steep unloading stem and ARRIVE at one on the shallow loading curve, which is what stops
    it retracing the branch it came in on and closing the loop to zero area.

WHAT IT CANNOT DO. Repeat cycles at one amplitude are drawn nearly on top of each other, and
inside a pinched bundle individual curves are not separable (their area there is small by
definition). Those errors are MEASURED, not argued: `render_series` draws a known ordered series
the way the figure was drawn, and tracing that image against its own exact energy gives the
method's error on loops of the same shape (see `validate`).
"""
from __future__ import annotations

import numpy as np


# ---------------------------------------------------------------- energy of an ordered series
def cumulative_work(u, f) -> np.ndarray:
    """W(i) = integral of f du from the first sample to sample i (trapezoid). Units f*u."""
    u = np.asarray(u, float)
    f = np.asarray(f, float)
    return np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(u))])


def cycle_table(u, f, *, min_amplitude: float = 0.0) -> list[dict]:
    """Split an ordered series into cycles at the UPWARD zero crossings of displacement and
    return, per cycle, its extreme displacements and its dissipated energy (the loop integral).

    A record that starts at the origin going positive therefore has cycle 1 = start .. first
    return through zero from below. A trailing piece that never completes is reported with
    `complete = False`. Cycles smaller than `min_amplitude` are dropped."""
    u = np.asarray(u, float)
    f = np.asarray(f, float)
    w = cumulative_work(u, f)
    up = np.where((u[:-1] < 0.0) & (u[1:] >= 0.0))[0] + 1
    bounds = [0, *up.tolist()]
    if bounds[-1] != len(u) - 1:
        bounds.append(len(u) - 1)
    out = []
    for k, (a, b) in enumerate(zip(bounds[:-1], bounds[1:])):
        seg = u[a:b + 1]
        amp = max(seg.max(), -seg.min())
        if amp < min_amplitude:
            continue
        out.append({"cycle": len(out) + 1, "i0": int(a), "i1": int(b),
                    "u_max": float(seg.max()), "u_min": float(seg.min()),
                    "f_max": float(f[a:b + 1].max()), "f_min": float(f[a:b + 1].min()),
                    "energy": float(w[b] - w[a]),
                    "complete": bool(b in up or k < len(bounds) - 2)})
    return out


def reversals(u, *, delta: float) -> list[tuple[int, int]]:
    """Turning points of an ordered displacement series, as (index, sign): +1 at a local maximum,
    -1 at a minimum. A turn counts once the series has moved `delta` back from its running
    extreme, so pixel dither on a traced record or ringing on a model record cannot fake one."""
    u = np.asarray(u, float)
    out, i_ext, sign = [], 0, 0
    for i in range(1, len(u)):
        if sign == 0:
            if u[i] != u[0]:
                sign, i_ext = (1 if u[i] > u[0] else -1), i
        elif sign * (u[i] - u[i_ext]) >= 0.0:
            i_ext = i
        elif abs(u[i] - u[i_ext]) > delta:
            out.append((i_ext, sign))
            sign, i_ext = -sign, i
    return out


def tip_cycle_table(u, f, *, delta: float, min_amplitude: float = 0.0) -> list[dict]:
    """Split an ordered series into cycles from one POSITIVE reversal tip to the next (+tip ->
    -tip -> +tip), with each cycle's dissipated energy.

    Unlike `cycle_table` (upward zero crossings), the split points are the loop TIPS, which a
    traced record and the exact one share by construction — the protocol fixes them and the tracer
    anchors its branches on them. A zero crossing is wherever the path happens to cross u = 0, so
    a small error in a traced path there moves energy from one cycle into its neighbour and the
    per-cycle numbers trade places while their sum is right. Cycles are labelled by the amplitude
    of the +tip they start at and the -tip inside them."""
    u = np.asarray(u, float)
    f = np.asarray(f, float)
    w = cumulative_work(u, f)
    rv = reversals(u, delta=delta)
    pos = [i for i, s in rv if s > 0 and u[i] >= min_amplitude]
    out = []
    for a, b in zip(pos[:-1], pos[1:]):
        out.append({"cycle": len(out) + 1, "i0": int(a), "i1": int(b),
                    "u_max": float(u[a]), "u_min": float(u[a:b + 1].min()),
                    "f_max": float(f[a]), "f_min": float(f[int(np.argmin(u[a:b + 1])) + a]),
                    "energy": float(w[b] - w[a]), "complete": True})
    if pos and pos[-1] < len(u) - 1:
        a, b = pos[-1], len(u) - 1
        out.append({"cycle": len(out) + 1, "i0": int(a), "i1": int(b),
                    "u_max": float(u[a]), "u_min": float(u[a:].min()),
                    "f_max": float(f[a]), "f_min": float(f[int(np.argmin(u[a:])) + a]),
                    "energy": float(w[b] - w[a]), "complete": False})
    return out


def closed_loops(u, f, *, delta: float, min_amplitude: float = 0.0) -> list[dict]:
    """One CLOSED loop per positive tip: from the tip at u_k, through the next negative tip, back
    up to the first sample where u >= u_k again.

    This is the measure that survives a protocol difference. A repeat cycle returns to its own
    tip, so its loop closes there; a last cycle at a level runs on to the next, larger tip, and
    cutting it where it passes u_k again drops only the climb beyond — energy that belongs to the
    next level, not this one. A run with one cycle per level and a test with two are then compared
    loop for loop (`cycle` = 1, 2, ... counts the loops that start at this amplitude).

    A loop also ends at the NEXT positive tip if the path reverses there before regaining u_k: a
    repeat cycle that stops a hair short of the first (46.48 after 46.52 mm on WSH3) would
    otherwise never close and swallow the whole repeat cycle into the first loop. `closed` says
    which way it ended (True = returned to u_k, False = cut at the next tip, open by the tip gap)."""
    u = np.asarray(u, float)
    f = np.asarray(f, float)
    w = cumulative_work(u, f)
    rv = reversals(u, delta=delta)
    out = []
    for n, (i, s) in enumerate(rv):
        if s < 0 or u[i] < min_amplitude:
            continue
        k_neg = next((k for k in range(n + 1, len(rv)) if rv[k][1] < 0), None)
        if k_neg is None:
            break
        neg = rv[k_neg][0]
        nxt = next((rv[k][0] for k in range(k_neg + 1, len(rv)) if rv[k][1] > 0), None)
        back = np.nonzero(u[neg:(nxt + 1 if nxt is not None else None)] >= u[i])[0]
        if back.size:
            j, closed = neg + int(back[0]), True
        elif nxt is not None:
            j, closed = nxt, False
        else:
            break
        same = [x for x in out if abs(x["u_max"] - u[i]) <= delta]
        out.append({"cycle": len(same) + 1, "i0": int(i), "i1": int(j), "closed": closed,
                    "u_max": float(u[i]), "u_min": float(u[neg]),
                    "f_max": float(f[i]), "f_min": float(f[neg]),
                    "energy": float(w[j] - w[i])})
    return out


def level_table(cycles: list[dict], levels, *, tol: float = 0.12) -> list[dict]:
    """Group a `cycle_table` by protocol amplitude: each cycle goes to the level whose amplitude
    is nearest its own mean extreme, if within `tol` (relative). Returns one row per level with
    the per-cycle energies and their sum."""
    rows = [{"level": float(a), "energies": []} for a in levels]
    for c in cycles:
        amp = 0.5 * (c["u_max"] - c["u_min"])
        k = int(np.argmin([abs(amp - a) for a in levels]))
        if abs(amp - levels[k]) <= tol * levels[k]:
            rows[k]["energies"].append(c["energy"])
    for r in rows:
        r["n"] = len(r["energies"])
        r["sum"] = float(sum(r["energies"]))
    return rows


# ---------------------------------------------------------------- raster <-> data
class Axes:
    """Linear map between image (col, row) and data (u, f): u = u0 + du*col, f = f0 + df*row
    (`df` is negative: rows grow downward)."""

    def __init__(self, u0: float, du: float, f0: float, df: float):
        self.u0, self.du, self.f0, self.df = float(u0), float(du), float(f0), float(df)

    def col(self, u):
        return (np.asarray(u, float) - self.u0) / self.du

    def row(self, f):
        return (np.asarray(f, float) - self.f0) / self.df

    def u(self, col):
        return self.u0 + self.du * np.asarray(col, float)

    def f(self, row):
        return self.f0 + self.df * np.asarray(row, float)


def render_series(u, f, axes: Axes, shape: tuple[int, int], *, width: int = 3) -> np.ndarray:
    """Draw an ordered series as the figure would: a polyline `width` px thick on a blank image.
    Returns the boolean curve mask — the input `trace_loops` takes."""
    from PIL import Image, ImageDraw

    img = Image.new("L", (shape[1], shape[0]), 0)
    pts = list(zip(axes.col(u).tolist(), axes.row(f).tolist()))
    ImageDraw.Draw(img).line(pts, fill=255, width=width, joint="curve")
    return np.asarray(img) > 0


# ---------------------------------------------------------------- the tracer
def _slope_states(max_slope: int) -> np.ndarray:
    """Every integer slope up to 4 rows/col, then geometric: an unloading stem can be tens of rows
    per column, and a uniform set that wide costs memory for no resolution."""
    pos = [1, 2, 3, 4]
    while pos[-1] < max_slope:
        pos.append(min(int(max_slope), max(pos[-1] + 1, int(round(pos[-1] * 1.35)))))
    return np.array([-d for d in pos[::-1]] + [0] + pos)


class _Tracer:
    def __init__(self, mask, *, max_slope, turn, reach, miss, centre):
        from scipy import ndimage

        self.mask = np.asarray(mask, bool)
        self.R, self.C = self.mask.shape
        self.dvals = _slope_states(max_slope)
        self.J = len(self.dvals)
        self.turn, self.ks = float(turn), np.arange(-reach, reach + 1)
        dist = ndimage.distance_transform_edt(self.mask)
        half = max(1.0, float(np.percentile(dist[self.mask], 90)))
        pix = np.where(self.mask, centre * np.clip(1.0 - dist / half, 0.0, 1.0), miss)
        self.P = np.vstack([np.zeros((1, self.C)), np.cumsum(pix, axis=0)]).astype(np.float32)
        R, dv = self.R, self.dvals[None, :]
        rr = np.arange(R)[:, None]
        src = rr - dv
        self.ok = (src >= 0) & (src < R)
        self.src = np.clip(src, 0, R - 1)
        zero = 0 * dv
        self.lo = np.clip(np.where(dv > 0, src + 1, rr + zero), 0, R - 1)
        self.hi = np.clip(np.where(dv < 0, src - 1, rr + zero), 0, R - 1)
        self.jj = np.broadcast_to(np.arange(self.J)[None, :], (R, self.J))

    def branch(self, c0: int, start: np.ndarray, c1: int, *, leave=None, arrive=None,
               n_leave: int = 0, n_arrive: int = 0, end_rows=None, bounds=None,
               outer=None, c_zero: int = 0, beta: float = 0.0):
        """One monotonic branch from column c0 (cost-per-row `start`) to column c1.

        `leave` / `arrive` are boolean masks over the slope states allowed during the first
        `n_leave` and the last `n_arrive` columns. `end_rows` = (lo, hi) rows allowed at c1.
        `bounds` maps a column to the (lo, hi) rows the path may occupy there.
        `outer` = +1 / -1 adds, on the columns BEFORE the path crosses `c_zero`, a small cost
        `beta` per row that favours larger / smaller rows (the unloading side's outer path).
        Returns (rows, cost): the path's row at every column c0..c1 inclusive."""
        INF = np.float32(1e9)
        PEN = np.float32(300.0)
        R, J = self.R, self.J
        A = np.repeat(np.asarray(start, np.float32)[:, None], J, axis=1)
        sgn = 1 if c1 > c0 else -1
        n = abs(c1 - c0)
        ptrs = np.zeros((n, R, J), np.int8)
        ramp = None
        if outer:
            rr = np.arange(R, dtype=np.float32)
            ramp = (beta * ((R - 1 - rr) if outer > 0 else rr))[:, None]
        for t in range(n):
            c = c0 + sgn * (t + 1)
            cand = np.full((len(self.ks), R, J), INF, np.float32)
            for i, k in enumerate(self.ks):                     # slope state came from j - k
                if k >= 0:
                    cand[i, :, k:] = A[:, :J - k] + self.turn * max(0, abs(k) - 1)
                else:
                    cand[i, :, :k] = A[:, -k:] + self.turn * max(0, abs(k) - 1)
            arg = cand.argmin(axis=0)
            M = np.take_along_axis(cand, arg[None], axis=0)[0]
            seg = self.P[self.hi + 1, c] - self.P[self.lo, c]
            A = np.where(self.ok, M[self.src, self.jj] + seg, INF).astype(np.float32)
            # constraints are heavy PENALTIES, not walls: a figure that breaks one (a tip a few
            # rows off, a stem softer than assumed) still gets a path, and its cost says so
            if leave is not None and t < n_leave:
                A[:, ~leave] += PEN
            if arrive is not None and t >= n - n_arrive:
                A[:, ~arrive] += PEN
            if ramp is not None and (c - c_zero) * sgn < 0:
                A = A + ramp
            if bounds is not None and c in bounds:
                b0, b1 = bounds[c]
                A[:max(0, int(b0)), :] += PEN
                A[min(R, int(b1) + 1):, :] += PEN
            ptrs[t] = arg
        if end_rows is not None:
            keep = np.zeros(R, bool)
            keep[max(0, int(end_rows[0])):min(R, int(end_rows[1]) + 1)] = True
            A[~keep, :] += 20 * PEN
        r, j = np.unravel_index(int(np.argmin(A)), A.shape)
        cost = float(A[r, j])
        rows = [int(r)]
        for t in range(n - 1, -1, -1):
            rp = r - int(self.dvals[j])
            j = j - int(self.ks[int(ptrs[t, rp, j])])
            r = rp
            rows.append(int(r))
        return rows[::-1], cost


def envelope_tips(mask: np.ndarray, axes: Axes, levels, *, window: int = 2) -> dict:
    """The loop tip of each protocol level, read as the OUTERMOST drawn pixel at that displacement:
    highest force at +level, lowest at -level. Returns {"pos": [(col, row)], "neg": [...]}."""
    out = {"pos": [], "neg": []}
    R, C = mask.shape
    for a in levels:
        for side, sign in (("pos", 1.0), ("neg", -1.0)):
            c = int(round(float(axes.col(sign * a))))
            best = None
            for cc in range(max(0, c - window), min(C, c + window + 1)):
                rows = np.nonzero(mask[:, cc])[0]
                if len(rows):
                    r = int(rows.min() if sign > 0 else rows.max())
                    if best is None or (r < best[1] if sign > 0 else r > best[1]):
                        best = (cc, r)
            if best is None:
                raise ValueError(f"no curve drawn at displacement {sign * a:g}")
            out[side].append((c, best[1]))
    return out


def line_end_rows(mask: np.ndarray, c_tip: int, side: int, *, gap: int = 6, span: int = 5,
                  halo: int = 4) -> np.ndarray:
    """Rows at column `c_tip` where a drawn line ENDS: dark at the column, nothing drawn just
    beyond it (`gap`..`gap+span` columns further out, within `halo` rows). A loop tip is such an
    end; a larger loop's curve passing the same displacement is not — it carries on."""
    from scipy import ndimage

    R, C = mask.shape
    here = mask[:, max(0, c_tip - 2):min(C, c_tip + 2)].any(axis=1)
    a, b = (c_tip + gap, c_tip + gap + span) if side > 0 else (c_tip - gap - span, c_tip - gap)
    beyond = mask[:, max(0, a):min(C, max(0, b))].any(axis=1) if b > 0 and a < C else np.zeros(R, bool)
    beyond = ndimage.binary_dilation(beyond, iterations=halo)
    return here & ~beyond


def trace_loops(mask: np.ndarray, axes: Axes, levels, cycles, *, first: int = 0,
                max_slope: int = 60, turn: float = 2.0, reach: int = 3, miss: float = 6.0,
                centre: float = 0.2, leave_frac: float = 0.06, leave_factor: float = 3.5,
                arrive_frac: float = 0.25, arrive_factor: float = 2.0, tip_tol: int = 2,
                repeat_drop: float = 0.45, repeat_min: int = 5, side_free: int = 6, side_reach: float = 0.75,
                outer_bias: float = 0.5,
                waypoint_slack: float = 10.0, tip_forces=None,
                positive_first: bool = True) -> dict:
    """Trace the ordered record through `mask` for a protocol of `levels` (amplitudes, increasing)
    with `cycles[k]` cycles at level k. Levels before index `first` are skipped: their loops are
    thinner than the drawn line and carry no measurable energy.

    max_slope     largest |rows per column| a branch may take (the unloading stem sets it)
    turn, reach   cost per step of slope-state change BEYOND one (a drawn line of gentle slope
                  dithers between two neighbouring states every few pixels, which must be
                  free); `reach` = steps allowed per column
    miss, centre  cost of a path pixel off the curve; extra cost at the edge of a thick line
    leave_frac, leave_factor    over the first `leave_frac` of the amplitude after a reversal the
                            path must move toward unloading at least `leave_factor` x the
                            tip's SECANT slope (an unloading stem is far steeper than the
                            secant to its own tip; a loading curve arrives below it, so the two
                            limits cannot both be met by one line and a branch cannot retrace
                            the one it arrived on)
    arrive_frac, arrive_factor  over the last `arrive_frac` of a branch's amplitude the slope may
                            not exceed `arrive_factor` x the secant slope (a loading curve
                            arrives below its secant stiffness; a stem does not)
    outer_bias    while a branch is still on the side of the tip it left (unloading, before it
                  crosses zero displacement) it prefers the OUTER path — lowest force leaving a
                  + tip — with at most this fraction of `miss` per column. Without it the path
                  leaves the stem along the first reloading line that crosses it.
    side_free     a branch may not cross to the non-dissipative side of the branch before it
                  (an upward branch stays above the downward one it closes a loop with), except
                  within `side_free` columns of the tip they share
    tip_tol       rows of slack on a first-cycle tip and on the previous-tip waypoint
    tip_forces    optional {"pos": [F...], "neg": [F...]}, the first-cycle tip force of each level
                  when it is known from elsewhere (a published backbone): used instead of reading
                  the outermost pixel, which a load-step label drawn at the tip can capture
    waypoint_slack  a first cycle goes via the previous tip only if that costs at most this
                  much more than going direct (it does while the envelope rises, not after)
    repeat_drop, repeat_min   a repeat cycle's tip is a LINE END (see `line_end_rows`) lying
                  inside the cycle before it by at least `repeat_min` rows and at most
                  `repeat_drop` of the tip force; if the figure shows no such end, the repeat
                  cycle is drawn on top of the one before and takes its tip

    Returns {"u", "f", "col", "row"} the ordered record, "tips" the envelope tips used, and
    "branches": one dict per half cycle with its level, cycle, cost and off-curve fraction."""
    T = _Tracer(mask, max_slope=max_slope, turn=turn, reach=reach, miss=miss, centre=centre)
    tips = envelope_tips(T.mask, axes, levels)
    if tip_forces is not None:
        for side in ("pos", "neg"):
            tips[side] = [(c_, int(round(float(axes.row(F))))) for (c_, _r), F in
                          zip(tips[side], tip_forces[side])]
    r_zero = float(axes.row(0.0))
    c_zero = int(round(float(axes.col(0.0))))
    INF = np.float32(1e9)
    dv = T.dvals
    beta = outer_bias * miss / T.R

    def onehot(r):
        v = np.full(T.R, INF, np.float32)
        v[int(r)] = 0.0
        return v

    cols, rows, branches = [c_zero], [int(round(r_zero))], []
    cur_c, cur_r = c_zero, int(round(r_zero))
    started = False
    prev = None                                          # {col: row} of the branch just traced
    prev_tip_c = c_zero
    last_tip = {}
    order = ("pos", "neg") if positive_first else ("neg", "pos")

    def slope_masks(tc, tr, up):
        sec = abs(tr - r_zero) / max(1.0, abs(tc - c_zero))          # rows per column, secant
        lim_a = max(2.0, arrive_factor * sec)      # never tighter than 2 rows/col: pixels are coarse
        lim_l = max(3.0, leave_factor * sec)
        return lim_a, lim_l

    for k in range(first, len(levels)):
        for cyc in range(cycles[k]):
            for side in order:
                up = side == "pos"                       # heading to the + tip: columns increase
                tc, tr = tips[side][k]
                lim_a, _ = slope_masks(tc, tr, up)
                # the tip being LEFT sets the stem slope; rows grow downward, so unloading from a
                # + tip the row increases, and from a - tip (heading right) it decreases
                leave = None
                if started:
                    sec0 = abs(cur_r - r_zero) / max(1.0, abs(cur_c - c_zero))
                    lim_l = max(3.0, leave_factor * sec0)
                    leave = (dv >= lim_l) if not up else (dv <= -lim_l)
                    if not leave.any():
                        leave = (dv == dv.max()) if not up else (dv == dv.min())
                arrive = np.abs(dv) <= lim_a
                n_arr = max(3, int(arrive_frac * abs(tc - c_zero)))
                # side constraint against the previous branch
                bounds = None
                if prev is not None:
                    bounds = {}
                    # ...but only up to `side_reach` of the amplitude just left on the far side
                    # of zero: beyond that the new branch legitimately CROSSES the previous
                    # unloading stem on its way to a larger displacement
                    far = side_reach * abs(prev_tip_c - c_zero)
                    for c_, r_ in prev.items():
                        if abs(c_ - cur_c) <= side_free:
                            continue
                        if (c_ - c_zero) * (1 if up else -1) > far:
                            continue
                        bounds[c_] = (0, r_) if up else (r_, T.R - 1)
                path_rows, cost = [], 0.0
                c0, start = cur_c, onehot(cur_r)
                outer = (-1 if up else +1) if started else None
                n_lv = max(3, int(leave_frac * abs(cur_c - c_zero))) if started else 0
                if cyc == 0:
                    end = (tr - tip_tol, tr + tip_tol)
                    last_tip[side] = tr
                else:
                    sg = 1 if up else -1                  # inward = toward zero force
                    lt = last_tip[side]
                    lo_r = lt + sg * repeat_min
                    hi_r = tr + sg * repeat_drop * abs(tr - r_zero)
                    a_, b_ = sorted((int(lo_r), int(hi_r)))
                    ends = np.nonzero(line_end_rows(T.mask, tc, 1 if up else -1)[a_:b_ + 1])[0]
                    if len(ends):
                        # the outermost line end inside the previous tip: its own corner
                        rr_ = a_ + (ends.min() if up else ends.max())
                        end = (rr_ - tip_tol, rr_ + tip_tol)
                        last_tip[side] = rr_
                    else:
                        end = (lt - tip_tol, lt + tip_tol)
                kw = dict(bounds=bounds, outer=outer, c_zero=c_zero, beta=beta)
                # direct to the tip
                seg, cst = T.branch(c0, start, tc, leave=leave, n_leave=n_lv, arrive=arrive,
                                    n_arrive=n_arr, end_rows=end, **kw)
                via, direct_cost = False, None
                if cyc == 0 and k > first:
                    # ... or re-joining the envelope at the PREVIOUS tip first, which is what a
                    # first cycle does while the envelope still rises. Once strength degrades the
                    # curve passes below that tip, so the waypoint is kept only if it is no
                    # costlier than going direct.
                    wc, wr = tips[side][k - 1]
                    lim_w, _ = slope_masks(wc, wr, up)
                    s1, c1 = T.branch(c0, start, wc, leave=leave, n_leave=n_lv,
                                      arrive=np.abs(dv) <= lim_w,
                                      n_arrive=max(3, int(arrive_frac * abs(wc - c_zero))),
                                      end_rows=(wr - tip_tol, wr + tip_tol), **kw)
                    s2, c2 = T.branch(wc, onehot(s1[-1]), tc, arrive=arrive,
                                      n_arrive=min(n_arr, abs(tc - wc)), end_rows=end, **kw)
                    direct_cost = cst
                    if c1 + c2 <= cst + waypoint_slack:
                        seg, cst, via = s1[:-1] + s2, c1 + c2, True
                path_rows += seg
                cost += cst
                step = 1 if tc > cur_c else -1
                pc = list(range(cur_c, tc + step, step))
                off = float(np.mean(~T.mask[np.clip(path_rows, 0, T.R - 1), pc]))
                branches.append({"level": k, "cycle": cyc + 1, "to": side, "cost": cost, "via": via, "direct_cost": direct_cost,
                                 "off_curve": off, "n": len(pc)})
                cols += pc[1:]
                rows += path_rows[1:]
                prev = dict(zip(pc, path_rows))
                prev_tip_c = cur_c                       # the tip this branch STARTED from
                cur_c, cur_r = tc, path_rows[-1]
                started = True
    # close the last cycle: back to zero displacement along the unloading path
    up = cur_c < c_zero
    lim_l = max(3.0, leave_factor * abs(cur_r - r_zero) / max(1.0, abs(cur_c - c_zero)))
    leave = (dv <= -lim_l) if up else (dv >= lim_l)
    if not leave.any():
        leave = (dv == dv.min()) if up else (dv == dv.max())
    seg, cst = T.branch(cur_c, onehot(cur_r), c_zero, leave=leave,
                        n_leave=max(3, int(leave_frac * abs(cur_c - c_zero))),
                        outer=-1 if up else +1, c_zero=c_zero, beta=beta)
    step = 1 if c_zero > cur_c else -1
    cols += list(range(cur_c, c_zero + step, step))[1:]
    rows += seg[1:]
    cols, rows = np.array(cols), np.array(rows)
    return {"col": cols, "row": rows, "u": axes.u(cols), "f": axes.f(rows), "tips": tips,
            "branches": branches}


def validate(u, f, axes: Axes, shape, levels, cycles, *, width: int = 3, **kw) -> dict:
    """Measure the tracer on a KNOWN record: draw (u, f) as an image, trace it, and compare the
    traced energy with the exact one, in total and per cycle."""
    mask = render_series(u, f, axes, shape, width=width)
    tr = trace_loops(mask, axes, levels, cycles, **kw)
    exact = cycle_table(u, f)
    traced = cycle_table(tr["u"], tr["f"])
    e0 = sum(c["energy"] for c in exact)
    e1 = sum(c["energy"] for c in traced)
    # tip-anchored cycles (+tip -> +tip) over the traced levels: the comparison that does not
    # depend on where a traced path happens to cross u = 0
    first = kw.get("first", 0)
    delta = 0.25 * float(levels[first])
    lo = 0.9 * float(levels[first])
    exact_tip = tip_cycle_table(u, f, delta=delta, min_amplitude=lo)
    traced_tip = tip_cycle_table(tr["u"], tr["f"], delta=delta, min_amplitude=lo)
    return {"exact_total": e0, "traced_total": e1, "ratio": e1 / e0 if e0 else float("nan"),
            "exact": exact, "traced": traced, "exact_tip": exact_tip, "traced_tip": traced_tip,
            "trace": tr, "mask": mask}
