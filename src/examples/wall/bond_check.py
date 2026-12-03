"""SW-NC-FF plain-bar bond-slip (D130): the checks to pass BEFORE any long run.

1. LIMIT TEST — springs 1e4 x stiffer (and a stiff transverse) must reproduce PERFECT BOND: the
   bonded model can only approach the shared-node one from below (D121/D123).
2. INITIAL STIFFNESS — the real plain-bar law against perfect bond, uncracked (linear step).
3. A SHORT STATIC PUSHOVER, perfect vs plain, to `--drift` (static solver: this wall's stalls near
   0.3%), reporting base shear and the ROCKING SHARE measured the way the test measured it
   (Sahinkaya et al. 2025, Sec. 3.4): the rotation across a short gauge straddling the wall-pedestal
   interface, minus the flexural curvature over a longer gauge above it, times the height of the
   load point, over the top displacement. The test: 74% rocking at 2.0% drift (20% flexure).

Model gauge (corrected 2026-11-28, D131): the rotation across the first strut row ABOVE the
pedestal (rows y = 0 and +50; the pedestal below is rigid), minus the flexural curvature from rows
+50 and +300 times 50 mm. Each row's rotation is the least-squares slope of uy
across the wall width. Only CONCRETE nodes are read, as the test's LVDTs sat on the concrete.

`--solver dynamic` runs the same comparison with the production solver (`run_cyclic_dynamic`, HHT,
the study's drive rate and damping — exactly what `cyclic.py` marches with), which is the only way past the
static stall (~0.17% with bond-slip) to the drifts where the test's rocking dominated (>0.75%).
Results are also written to `--out` as JSON (drift, shear, rocking share per variant).

Run DETACHED (D111) from examples/wall/:
    uv run python -u bond_check.py [--drift 0.003] [--coeff 0.3] [--solver static|dynamic] [--out f.json]
"""
from __future__ import annotations

import argparse
import json
import time

import numpy as np

from rclattice.builders import select_nodes
from rclattice.model import Load
from rclattice.opensees import run_cyclic_dynamic, run_pushover, run_static

from build import calibrate, nonlinear_wall_lattice
from specimen import (A_SHEAR, DAMPING_RATIO, EPS, HORIZON, LW, MESH, QUASI_STATIC_RATE, base_nodes,
                      control_node, lateral_loads)

ROWS = (0.0, 50.0, 300.0)


def row_nodes(model, y):
    ids = select_nodes(model, (-LW / 2 - EPS, LW / 2 + EPS, y - EPS, y + EPS), kind="concrete")
    xs = np.array([model.nodes[n].coords[0] for n in ids])
    return ids, xs


def lateral_stiffness(model, force=10.0e3):
    """Uncracked lateral stiffness (N/mm) from one linear step under a small lateral load only."""
    model.loads = [Load(ld.node, (ld.values[0] * force / sum(l.values[0] for l in lateral_loads(model)), 0.0))
                   for ld in lateral_loads(model)]
    res = run_static(model)
    if res["ok"] != 0:
        raise RuntimeError("linear step failed")
    return force / res["disps"][control_node(model)][0]


def rocking_share(model, res):
    """Rocking share of the control displacement at each sampled step: (drift_pct, share, theta)."""
    nh = res["node_history"]
    order = list(nh["nodes"])
    vals = np.asarray(nh["values"])          # (n_samples, n_nodes) for dof 2 (uy)
    idx = np.asarray(nh["index"])
    slopes = {}
    for y in ROWS:
        ids, xs = row_nodes(model, y)
        cols = [order.index(n) for n in ids]
        uy = vals[:, cols]
        xc = xs - xs.mean()
        slopes[y] = (uy * xc).sum(axis=1) / (xc * xc).sum()      # rotation of the row, rad
    # D131 correction: the first version straddled y = -50..+50, half of it in the RIGID pedestal,
    # and subtracted curvature over the whole 100 mm with the wrong sign — it reported "rocking"
    # that was really a bending artefact (and impossible negative values once a joint opened).
    # Rocking is the rotation across the first strut row above the pedestal (y = 0..50, where a
    # base crack opens), minus what the bending just above (y = 50..300) accounts for over 50 mm.
    # Positive = the same sense as the drift.
    theta_band = slopes[0.0] - slopes[50.0]
    kappa = (slopes[50.0] - slopes[300.0]) / 250.0
    theta_rock = theta_band - kappa * 50.0
    u = np.asarray(res["disp"])[idx]
    with np.errstate(divide="ignore", invalid="ignore"):
        share = np.where(np.abs(u) > 1e-6, theta_rock * A_SHEAR / u, np.nan)
    return u / A_SHEAR * 100.0, share, theta_rock


def pushover(model, drift, solver="static"):
    probe_nodes = [n for y in ROWS for n in row_nodes(model, y)[0]]
    target = drift * A_SHEAR
    if solver == "dynamic":
        # The SAME runner and integrator as the production cyclic (`cyclic.py`): run_cyclic_dynamic
        # with a one-point history is a monotonic push on HHT(0.7). The Newmark pushover runner
        # (`pushover.py --solver dynamic`) has no numerical damping; on this lattice it rang and
        # diverged at 0.85% drift (2026-11-28, a spurious 662 kN spike), and had only ever been
        # used to 0.3%. Concrete drive row, study rate + damping (D62/D64).
        drive = select_nodes(model, (-LW, LW, A_SHEAR - EPS, A_SHEAR + EPS), kind="concrete")
        t0 = time.time()

        def report(i, n, u, v):
            print(f"      step {i:6d}/{n}  drift {u / A_SHEAR:+7.3%}  shear {v / 1e3:+8.1f} kN"
                  f"  [{time.time() - t0:5.0f}s]", flush=True)
        return run_cyclic_dynamic(model, control_node=control_node(model), control_dof=1,
                                  history=[target], drive_nodes=drive, base_nodes=base_nodes(model),
                                  rate=QUASI_STATIC_RATE, steps_per_period=30,
                                  damping_ratio=DAMPING_RATIO, quasi_static=True,
                                  node_history=(probe_nodes, 2), node_history_every=20,
                                  progress=report, progress_every=500, capture=True)
    return run_pushover(model, lateral_loads=lateral_loads(model), control_node=control_node(model),
                        control_dof=1, dU=target / 300.0, target=target, base_nodes=base_nodes(model),
                        algorithm=("ModifiedNewton", "-initial"), node_history=(probe_nodes, 2),
                        node_history_every=5)


def slip_profile(model, disps):
    """Final bar-axis slip (mm, steel minus concrete along the bar) at every bond spring."""
    out = []
    for e in model.elements:
        if e.etype != "zeroLength":
            continue
        c, st = e.nodes
        k = e.args.index("-orient")
        dx, dy = float(e.args[k + 1]), float(e.args[k + 2])
        uc, us = disps.get(c), disps.get(st)
        if uc is None or us is None:
            continue
        x, y = model.nodes[c].coords[:2]
        out.append([float(x), float(y), (us[0] - uc[0]) * dx + (us[1] - uc[1]) * dy])
    return out


def main(drift: float, coeff: float, solver: str = "static", out_json: str | None = None,
         joint: float | None = None, skip_perfect: bool = False) -> None:
    cal = calibrate(mesh_size=MESH, horizon=HORIZON)
    build = lambda **kw: nonlinear_wall_lattice(cal.area, mesh_size=MESH, horizon=HORIZON,  # noqa: E731
                                                joint_ft_factor=joint, **kw)
    if joint is not None:
        print(f"cold joint at the wall-pedestal interface: f_t and G_f x {joint:g} in the first strut row",
              flush=True)

    print("1-2. uncracked lateral stiffness (linear step, 10 kN at the load level)", flush=True)
    k_perfect = lateral_stiffness(build())
    k_stiff = lateral_stiffness(build(bond="plain", bond_coeff=coeff, bond_scale=1.0e4,
                                      bond_transverse=1.0e9))
    m_plain = build(bond="plain", bond_coeff=coeff)
    n_spr = sum(1 for e in m_plain.elements if e.etype == "zeroLength")
    k_plain = lateral_stiffness(m_plain)
    print(f"   perfect bond          {k_perfect:10.1f} N/mm")
    print(f"   springs x1e4 (limit)  {k_stiff:10.1f} N/mm   ratio {k_stiff / k_perfect:.4f}  (must be 1.000, from below)")
    print(f"   plain law, coeff {coeff:g}  {k_plain:10.1f} N/mm   ratio {k_plain / k_perfect:.4f}  ({n_spr} springs)")

    print(f"\n3. {solver} pushover to {drift:.2%} drift, perfect vs plain", flush=True)
    out = {}
    record = {"solver": solver, "drift_target": drift, "coeff": coeff, "joint_ft_factor": joint,
              "k_perfect": k_perfect, "k_stiff": k_stiff, "k_plain": k_plain}
    variants = (("perfect", {}), ("plain", dict(bond="plain", bond_coeff=coeff)))
    if skip_perfect:
        variants = variants[1:]
    for name, kw in variants:
        t0 = time.time()
        model = build(**kw)
        res = pushover(model, drift, solver)
        d, share, theta = rocking_share(model, res)
        out[name] = (res, d, share)
        record[name] = {"drift_pct": [u / A_SHEAR * 100.0 for u in res["disp"]],
                        "shear_kN": [v / 1e3 for v in res["shear"]],
                        "rock_drift_pct": [float(v) for v in d],
                        "rock_share": [None if not np.isfinite(v) else float(v) for v in share],
                        "converged": res["converged"]}
        fin = res.get("disps_final")
        if fin:
            record[name]["disps_final"] = {str(k): list(map(float, v)) for k, v in fin.items()}
            record[name]["coords"] = {str(n): list(map(float, model.nodes[n].coords[:2]))
                                      for n in model.nodes}
            if kw.get("bond") == "plain":
                prof = slip_profile(model, fin)
                record[name]["slip_final"] = prof
                base = [p for p in prof if abs(p[1]) < 1e-6]
                if base:
                    print(f"   slip at the wall-pedestal interface (y = 0) at the end: "
                          + ", ".join(f"x {p[0]:+.0f}: {p[2]:+.2f} mm" for p in sorted(base)),
                          flush=True)
        if out_json:
            with open(out_json, "w") as fh:
                json.dump(record, fh)
        reach = res["disp"][-1] / A_SHEAR
        print(f"   {name:8s} reached {reach:.3%} (converged={res['converged']}), peak "
              f"{max(res['shear']) / 1e3:6.1f} kN, {time.time() - t0:.0f} s", flush=True)
    print("\n   drift %    shear perfect / plain (kN)    rocking share perfect / plain")
    for lv in (0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0):
        row = []
        for name in ("perfect", "plain"):
            if name not in out:
                row.append(None)
                continue
            res, d, share = out[name]
            dd = np.asarray(res["disp"]) / A_SHEAR * 100.0
            if dd.max() < lv:
                row.append(None)
                continue
            i = int(np.argmin(np.abs(dd - lv)))
            j = int(np.nanargmin(np.abs(d - lv)))
            row.append((res["shear"][i] / 1e3, share[j]))
        if all(r is None for r in row):
            continue
        fmt = lambda r, k: "  --  " if r is None else f"{r[k]:6.1f}" if k == 0 else f"{r[k]:6.1%}"  # noqa: E731
        print(f"   {lv:5.2f}      {fmt(row[0], 0)} / {fmt(row[1], 0)}"
              f"                    {fmt(row[0], 1)} / {fmt(row[1], 1)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--drift", type=float, default=0.003)
    ap.add_argument("--coeff", type=float, default=0.3)
    ap.add_argument("--solver", choices=("static", "dynamic"), default="static")
    ap.add_argument("--out", default=None, help="write drift/shear/rocking series here (JSON)")
    ap.add_argument("--joint", type=float, default=None,
                    help="cold-joint factor on f_t and G_f in the first strut row above the pedestal (D131)")
    ap.add_argument("--skip-perfect", action="store_true", help="run the plain-bond model only")
    a = ap.parse_args()
    main(a.drift, a.coeff, a.solver, a.out, a.joint, a.skip_perfect)
