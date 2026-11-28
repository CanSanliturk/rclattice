"""SW-NC-FF — why the corotTruss (P-delta) cyclic run loses a third of its strength at 0.5% drift.

The 2026-11-26 full-protocol run with `--corot` tracked the small-displacement run to within 1-3%
through the first 0.5% cycle, then fell to 0.76x in the second -0.5% excursion and to ~0.63x by
1.0% drift. P-delta alone is worth 3-5 kN there, not ~75 kN. The suspicion (from RW2, D114/D115)
is a geometric mechanism of the compressed, unconfined toe that only a large-displacement element
can form.

This script reruns the SAME model and protocol, but only to 0.5% drift (the excursion where the
drop appears), and records what the full run did not: the in-plane displacement of every node in
the bottom `--zone` mm of the wall, sampled every `--every` steps and at every reversal, plus the
whole-field snapshots at peak shear and at the end. That is enough to compute every strut strain
in the toe through time and see which struts let go, and when.

Run DETACHED (D111), from src/:
    nohup perl -MPOSIX -e 'POSIX::setsid() or die; exec @ARGV' -- uv run python \
        examples/wall/diagnose_corot.py --run-dir <name> > /dev/null 2>&1 &
Output: examples/output/wall/runs/<name>/ (console.log, command.txt, data.json)
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from rclattice.builders import select_nodes
from rclattice.opensees import cyclic_protocol, run_cyclic_dynamic

from build import calibrate, nonlinear_wall_lattice
from specimen import (A_SHEAR, DAMPING_RATIO, EPS, LW, MESH, HORIZON, OUT, QUASI_STATIC_RATE,
                      base_nodes, control_node, protocol)


class _Tee:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, s):
        for st in self.streams:
            st.write(s)
            st.flush()

    def flush(self):
        for st in self.streams:
            st.flush()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--run-dir", required=True)
    ap.add_argument("--drift", type=float, default=0.005, help="protocol target (default 0.5%%)")
    ap.add_argument("--truss", action="store_true", help="small-displacement twin (no P-delta)")
    ap.add_argument("--lean", action="store_true", help="Truss struts + P-delta by a leaning column")
    ap.add_argument("--zone", type=float, default=600.0, help="height of the recorded base zone, mm")
    ap.add_argument("--every", type=int, default=50, help="node-history stride, steps")
    a = ap.parse_args()

    out = OUT / "runs" / a.run_dir
    out.mkdir(parents=True, exist_ok=True)
    (out / "command.txt").write_text(" ".join(sys.argv) + "\n")
    log = open(out / "console.log", "a")
    sys.stdout = _Tee(sys.__stdout__, log)

    element = "Truss" if (a.truss or a.lean) else "corotTruss"
    cal = calibrate(mesh_size=MESH, horizon=HORIZON)
    model = nonlinear_wall_lattice(cal.area, mesh_size=MESH, horizon=HORIZON,
                                   compression="crushing", gf_factor=1.0, strut_element=element)
    print(f"strut element {element}: {len(model.nodes)} nodes, {len(model.elements)} elements")

    zone = select_nodes(model, (-LW / 2 - EPS, LW / 2 + EPS, -EPS, a.zone + EPS))
    print(f"recording ux, uy of {len(zone)} nodes in the bottom {a.zone:.0f} mm, every {a.every} steps")

    peaks, cycles = protocol(a.drift)
    history = cyclic_protocol(peaks, cycles_per_level=cycles)
    print(f"protocol to {a.drift:.2%}: levels {', '.join(f'{p / A_SHEAR:.2%}' for p in peaks)}, "
          f"{sum(cycles)} cycles, {len(history)} reversals")

    ctrl, base = control_node(model), base_nodes(model)
    if a.lean:
        from rclattice.builders import add_leaning_column
        from specimen import HW, N_AXIAL
        top = min((n for n, nd in model.nodes.items() if abs(nd.coords[1] - HW) < 1e-6),
                  key=lambda q: abs(model.nodes[q].coords[0]))
        foot = add_leaning_column(model, top_node=top, axial_load=N_AXIAL, base_y=0.0, offset=1600.0)
        base = list(base) + [foot]
        print(f"leaning column: {N_AXIAL / 1e3:.0f} kN, tied to node {top}, foot {foot} in the base set")
    drive = select_nodes(model, (-LW, LW, A_SHEAR - EPS, A_SHEAR + EPS))
    t0 = time.time()

    def report(i, n, u, s):
        print(f"    step {i:6d}/{n}  drift {u / A_SHEAR:+7.3%}  shear {s / 1e3:+8.1f} kN"
              f"  [{time.time() - t0:6.0f}s]")

    res = run_cyclic_dynamic(model, control_node=ctrl, control_dof=1, history=history,
                             drive_nodes=drive, base_nodes=base, rate=QUASI_STATIC_RATE,
                             steps_per_period=30, damping_ratio=DAMPING_RATIO, quasi_static=True,
                             node_history=(zone, (1, 2)), node_history_every=a.every,
                             capture=True, progress=report)
    print(f"converged {res['converged']}, {res['steps']} steps, {time.time() - t0:.0f} s")

    nh = res["node_history"]
    (out / "data.json").write_text(json.dumps({
        "strut_element": element, "pdelta": "lean" if a.lean else ("none" if a.truss else "corot"), "drift_target": a.drift, "zone_mm": a.zone,
        "disp_mm": res["disp"], "shear_N": res["shear"],
        "node_history": {"nodes": list(nh["nodes"]), "dofs": list(nh.get("dofs", [nh["dof"]])),
                         "index": list(nh["index"]), "values": [list(v) for v in nh["values"]]},
        "disps_peak": {str(k): v for k, v in res["disps_peak"].items()},
        "disps_final": {str(k): v for k, v in res["disps_final"].items()},
        "converged": res["converged"], "steps": res["steps"], "elapsed_s": time.time() - t0,
    }))
    print(f"saved {out / 'data.json'}")


if __name__ == "__main__":
    main()
