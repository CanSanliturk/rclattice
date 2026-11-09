"""Build the RW2 strain viewer: an interactive page of every strut's strain at a run's peak and end
snapshots, for inspecting the compressed toe (D114/D115).

    uv run python examples/thomsen_wallace_wall/board/strain_viewer.py

Writes `board/out/rw2_strain_viewer.html`. Each run's own `params.json` rebuilds its model (geometry
only matters here); `data.json` supplies `disps_peak` / `disps_final`. Runs without a data.json yet
are skipped, so re-running after a run lands adds it.

Strain is the CHANGE OF LENGTH, |v1|/|v0| - 1, which is what a corotTruss strut feels. The runner's
damage figure uses the linear projection (u_b - u_a).v/L^2 (`viz.strut_strains`), which reads a strut
that has ROTATED as strained: D114's "strain -2" at the corner was a node that swung, not a crushed
strut. Rotation is therefore stored separately and drawn as its own class.
"""
from __future__ import annotations

import base64
import json
import pathlib
import sys

import numpy as np

SRC = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(SRC / "examples" / "thomsen_wallace_wall" / "study"))
sys.path.insert(0, str(SRC / "examples" / "thomsen_wallace_wall"))
STUDY = SRC / "examples" / "output" / "thomsen_wallace_wall" / "study"
OUT = pathlib.Path(__file__).parent / "out"
TEMPLATE = pathlib.Path(__file__).parent / "strain_viewer.template.html"

RUNS = [  # (key, label, run-dir glob)
    ("cycb", "cyclic B · C + boundary Gfc 195 N/mm (D120)", "2026-11-04_154539_cyclic*"),
    ("optb", "option B · boundary Gfc 195 N/mm (D118)", "2026-11-03_225852_pushover*"),
    ("c2", "C · cyclic, toe fix + iso 0.02", "2026-10-22_170352_cyclic*"),
    ("hoop", "option a · hoops to the edge", "2026-10-22_002417_pushover*"),
    ("twin", "A · pushover twin", "2026-10-21_141746_pushover*"),
    ("cyc", "cyclic · measured protocol", "2026-09-24_235853_cyclic*"),
]
KIND = {"concrete": 0, "longitudinal": 1, "stirrup": 2}
H = 3660.0


def b64(a: np.ndarray) -> str:
    return base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()


def snapshots(path: pathlib.Path) -> dict:
    """`disps_peak` / `disps_final` only, read by memory map: a cyclic data.json is 2.45 GB and
    json.load of the whole file needs many times that in memory."""
    import mmap
    out = {}
    with open(path, "rb") as fh, mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ) as m:
        for key in ("disps_peak", "disps_final"):
            i = m.find(b'\n  "' + key.encode() + b'": {')
            if i < 0:
                continue
            a = m.find(b"{", i)
            b = m.find(b"\n  }", a) + 4  # top-level keys sit at two-space indent (json indent=2)
            out[key] = json.loads(m[a:b])
    return out


def build(run: pathlib.Path):
    import importlib
    import models
    import specimen
    importlib.reload(specimen)
    importlib.reload(models)
    model, _cal, _meta = models.build(json.load(open(run / "params.json")))
    return model


def main() -> None:
    found = []
    for key, label, pat in RUNS:
        dirs = sorted(STUDY.glob(pat))
        if dirs and (dirs[-1] / "data.json").exists():
            found.append((key, label, dirs[-1]))
    if not found:
        raise SystemExit("no finished run found")

    # one master element list: the union of every run's 2-node elements, keyed by node pair + kind
    models_ = {key: build(run) for key, _l, run in found}
    any_model = next(iter(models_.values()))
    node_ids = sorted(any_model.nodes)
    idx = {n: i for i, n in enumerate(node_ids)}
    xy = np.array([any_model.nodes[n].coords[:2] for n in node_ids], float)
    master: dict[tuple, int] = {}
    els: list[tuple[int, int, int]] = []
    for m in models_.values():
        for e in m.elements:
            if len(e.nodes) != 2:
                continue
            k = (min(e.nodes), max(e.nodes), KIND.get(e.kind, 0))
            if k not in master:
                master[k] = len(els)
                els.append((idx[k[0]], idx[k[1]], k[2]))
    E = np.array(els, np.int32)
    v0 = xy[E[:, 1]] - xy[E[:, 0]]
    L0 = np.linalg.norm(v0, axis=1)

    snaps = []
    for key, label, run in found:
        d = snapshots(run / "data.json")
        present = np.zeros(len(E), np.uint8)
        for e in models_[key].elements:
            if len(e.nodes) == 2:
                present[master[(min(e.nodes), max(e.nodes), KIND.get(e.kind, 0))]] = 1
        for snap, what in (("disps_peak", "peak"), ("disps_final", "end")):
            disp = d.get(snap)
            if not disp:
                continue
            u = np.zeros_like(xy)
            for k, v in disp.items():
                u[idx[int(k)]] = v[:2]
            v1 = v0 + u[E[:, 1]] - u[E[:, 0]]
            L1 = np.linalg.norm(v1, axis=1)
            eps = (L1 / L0 - 1.0).astype(np.float32)
            cosang = np.einsum("ij,ij->i", v0, v1) / (L0 * L1 + 1e-12)
            rot = np.degrees(np.arccos(np.clip(cosang, -1, 1))).astype(np.float32)
            eps[present == 0] = np.nan
            top = float(np.mean([u[i, 0] for i in range(len(xy)) if xy[i, 1] > H - 1e-6]))
            conc = (E[:, 2] == 0) & (present == 1)
            stats = {
                "cracked": int(((eps > 6.5e-5) & conc).sum()),
                "crushed": int(((eps < -2.8e-3) & conc).sum()),
                "rotated": int(((rot > 20) & conc).sum()),
                "yielded": int(((np.abs(eps) > 434 / 200000) & (E[:, 2] > 0) & (present == 1)).sum()),
            }
            snaps.append({"run": key, "label": label, "what": what, "top_mm": round(top, 2),
                          "drift_pct": round(top / H * 100, 4), "stats": stats,
                          "eps": b64(eps), "rot": b64(rot), "u": b64(u.astype(np.float32))})
        del d
    payload = {"xy": b64(xy.astype(np.float32)), "el": b64(E.astype(np.int32)),
               "n_nodes": len(xy), "n_el": len(E), "snaps": snaps,
               "zones": {"be_width": 191.0, "be_height": 1220.0, "length": 1220.0, "height": H},
               "thresholds": {"crack": 6.5e-5, "crush": 2.8e-3, "yield": 434 / 200000, "rot_deg": 20}}
    html = TEMPLATE.read_text().replace("/*__DATA__*/null", json.dumps(payload))
    OUT.mkdir(exist_ok=True)
    (OUT / "rw2_strain_viewer.html").write_text(html)
    print(f"{len(snaps)} snapshots from {[k for k, _l, _r in found]}; {len(E)} elements; "
          f"{len(html) / 1e6:.2f} MB")
    for s in snaps:
        print(f"  {s['run']:5s} {s['what']:5s} top {s['top_mm']:+7.1f} mm  {s['stats']}")


if __name__ == "__main__":
    main()
