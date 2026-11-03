"""Generate the personal RW2 run board (an HTML page republished to ONE fixed artifact URL).

    python board/refresh_board.py "<stamp note>"     # pulls samples from the run logs, regenerates
    python board/finished.py <run-dir-name>          # scores a finished run into rw2_finished.json

Then republish `board/out/rw2_board.html` to https://claude.ai/code/artifact/168c1d28-6f3a-4caa-8da9-1674c5cf6c8e
(pass that URL to the Artifact tool; a publish without it creates a second board, which the user
rejected). `rw2_ref.json` is the digitized record (from data/fig9b.npz) baked in for the charts.
STATE holds what is running; FIN (rw2_finished.json) holds finished runs with their figures.
"""
import json, pathlib, datetime
SC = pathlib.Path(__file__).parent
OUT = SC / "out"; OUT.mkdir(exist_ok=True)
REF = json.load(open(SC / "rw2_ref.json"))
NOW = datetime.datetime.now()
T0 = datetime.datetime(2026, 9, 20, 17, 44, 35)
TEST = 163.284
STATE = {
    "stamp_note": 'C FINISHED 27 Oct 18:30 (122.4 h, converged, all 8 levels to +-2.32%): 146.9 kN smoothed = 0.900x the test, 1.08-1.11x the September cyclic at matched displacement; iso 0.02 alone adds 2-3.5% from 0.9% drift on, the rest is the toe fix (D117). Nothing is running.',
    "runs": [
        {"key": "uniform", "name": "uniform 30.5 mm grid", "sub": "bars snapped to the grid · grid-mode control",
         "elements": "4,961 nodes · 22,002 elements", "n": 2726277, "color": "var(--uni)",
         "samples": [(100000,0.0917,75.5,1904),(200000,0.1834,100.9,4057),(300000,0.2751,116.6,6207),(400000,0.3668,130.0,8335),(500000,0.4585,138.3,10372),(600000,0.5502,137.9,12108),(700000,0.6419,128.8,13829),(800000,0.7336,129.6,15613),(900000,0.8253,127.0,17156),(1000000,0.917,125.4,18792),(1100000,1.0087,126.0,20476),(1200000,1.1004,124.4,22169),(1300000,1.1921,124.1,23827),(1400000,1.2838,124.1,25469),(1500000,1.3755,122.1,27190),(1600000,1.4672,123.7,28899),(1700000,1.5589,123.4,30612),(1800000,1.6506,123.7,32310),(1900000,1.7423,122.0,33988),(2000000,1.834,123.6,35662),(2100000,1.9257,123.4,37393),(2200000,2.0174,121.6,39117),(2300000,2.1091,117.9,40792),(2400000,2.2008,115.4,42463),(2500000,2.2925,116.9,44143),(2600000,2.3842,115.7,45842),(2700000,2.4759,116.7,47514)]},
        {"key": "graded", "name": "graded 25 mm grid", "sub": "bars on nodes exactly · the deliverable run",
         "elements": "7,446 nodes · 32,423 elements", "n": 4395483, "color": "var(--gra)",
         "samples": [(100000,0.0569,53.6,2830),(200000,0.1138,85.0,6235),(300000,0.1706,98.1,9602),(400000,0.2275,108.4,13121),(500000,0.2844,118.4,16748),(600000,0.3413,126.6,20006),(700000,0.3981,134.8,23436),(800000,0.455,137.8,26563),(900000,0.5119,138.2,29194),(1000000,0.5688,135.8,31776),(1100000,0.6256,135.5,34267),(1200000,0.6825,135.7,36780),(1300000,0.7394,135.5,39340),(1400000,0.7963,134.7,41846),(1500000,0.8531,129.3,44364),(1600000,0.91,129.1,46885),(1700000,0.9669,128.9,49130),(1800000,1.0238,128.9,51161),(1900000,1.0807,129.2,53138),(2000000,1.1375,127.4,55424),(2100000,1.1944,127.9,58510),(2200000,1.2513,127.9,61658),(2300000,1.3082,127.3,64848),(2400000,1.365,127.7,68049),(2500000,1.4219,127.0,71304),(2600000,1.4788,125.9,74545),(2700000,1.5357,126.5,77806),(2800000,1.5925,126.5,81180),(2900000,1.6494,125.7,84629),(3000000,1.7063,121.6,88064),(3100000,1.7632,121.4,91467),(3200000,1.82,121.0,94336),(3300000,1.8769,118.8,96382),(3400000,1.9338,119.9,98427),(3500000,1.9907,119.7,100476),(3600000,2.0476,120.1,102526),(3700000,2.1044,120.2,104579),(3800000,2.1613,120.1,106630),(3900000,2.2182,119.8,108681),(4000000,2.2751,119.1,110733),(4100000,2.3319,118.7,112771),(4200000,2.3888,117.3,114783),(4300000,2.4457,117.2,117120)]},
    ],
}
HARD = {
    "key": "hardening", "name": "hardening b = 0.015 · f_y 414 · top band",
    "sub": "one-variable twin of the finished run below — only the post-yield slope changes (0.01 → 0.015) · 2.0% target",
    "elements": "4,961 nodes · 22,310 elements", "n": 2208031, "color": "var(--gra)",
    "t0": datetime.datetime(2026, 9, 23, 8, 1, 45),
    "samples": [(50000,0.0453,41.1,717),(100000,0.0906,70.4,1430),(150000,0.1359,86.0,2142),
                (200000,0.1812,96.0,2854),(250000,0.2264,105.4,3566),(300000,0.2717,116.9,4279),
                (350000,0.3170,120.7,4994),(400000,0.3623,127.0,5707),(450000,0.4076,133.6,6419),
                (500000,0.4529,137.2,7131),(550000,0.4982,128.4,7843),(600000,0.5435,130.8,8554)],
}
LIN = {
    "key": "linear", "name": "comp = linear · f_y 414 · top band",
    "sub": "CORRECTED yield 414 (Table 1; 454 was Acun & Sucuoglu) + dense top-zone band 1000 mm · 2.0% target",
    "elements": "4,961 nodes · 22,310 elements", "n": 2208031, "color": "var(--run)",
    "peak": 139.9,
    "t0": datetime.datetime(2026, 9, 22, 16, 44, 2),
    "samples": [(50000,0.0453,42.2,738),(100000,0.0906,71.0,1471),(150000,0.1359,85.2,2204),
                (200000,0.1812,95.9,2937),(250000,0.2264,105.5,3669),(300000,0.2717,113.4,4401),
                (350000,0.3170,120.6,5133),(400000,0.3623,127.6,5866),(450000,0.4076,133.8,6599),
                (500000,0.4529,137.0,7330),(550000,0.4982,138.7,8063),(600000,0.5435,139.7,8795),
                (650000,0.5888,128.5,9527),(700000,0.6340,130.4,10259),(750000,0.6793,131.2,10992),
                (800000,0.7246,131.7,11724),(850000,0.7699,132.3,12455),(900000,0.8152,133.0,13187),
                (950000,0.8605,133.5,13918),(1000000,0.9058,133.8,14650),(1050000,0.9511,133.7,15381),
                (1100000,0.9964,134.2,16113),(1150000,1.0417,134.4,16845),(1200000,1.0869,134.4,17637),
                (1250000,1.1322,132.7,18370),(1300000,1.1775,134.1,19101),(1350000,1.2228,134.6,19833),
                (1400000,1.2681,135.1,20565),(1450000,1.3134,135.7,21296),(1500000,1.3587,135.0,22028),
                (1550000,1.4040,135.8,22760),(1600000,1.4493,136.5,23492),(1650000,1.4945,136.2,24224),
                (1700000,1.5398,136.4,24956),(1750000,1.5851,136.4,25688),(1800000,1.6304,136.2,26420),
                (1850000,1.6757,125.9,27152),(1900000,1.7210,128.4,27885),(1950000,1.7663,129.3,28618),
                (2000000,1.8116,129.7,29349),(2050000,1.8569,129.2,30081),(2100000,1.9021,129.7,30813),
                (2150000,1.9474,129.0,31545),(2200000,1.9927,129.7,32277)],
}
el = (NOW - T0).total_seconds()

FIN = json.load(open(OUT / "rw2_finished.json")) if (OUT / "rw2_finished.json").exists() else {}

# --- the RUNNING job, read straight from its console log every tick (no hand-copied samples) ------
import re
STUDY = SC.parents[1] / "output" / "thomsen_wallace_wall" / "study"
SAMPLE_RE = re.compile(r"step\s+([\d,]+)/([\d,]+)\s+drift\s+([+-][\d.]+)%\s+shear\s+([+-][\d.]+) kN\s+\[\s*(\d+)s\]")
H_MM = 3660.0

def console(pattern):
    d = sorted(STUDY.glob(pattern))[-1]
    txt = (d / "console.log").read_text()
    m = SAMPLE_RE.findall(txt)
    s = [(int(a.replace(",", "")), float(c), float(v), int(t)) for a, n, c, v, t in m]
    n = int(m[0][1].replace(",", "")) if m else None
    return d, s, n

CYC = {"key": "cyclic", "name": "cyclic, the TEST'S OWN protocol · comp = crushing (Concrete02)",
       "sub": "MEASURED materials (f<sub>y</sub> 434/448, kinematic b 0.02 bare-bar per source Tables 2/3, confined boundary f'c 47.6) · steel KINEMATIC ONLY — the --steel-iso 0.02 flag was INERT under --materials measured (D112), so no isotropic hardening reached the bars · top band 1000 · uniform 30.5 · the test's own 8 levels driven at its measured peak displacements (3.05 / 7.4 / 16.0 / 24.35 / 32.95 / 50.2 / 67.2 / 85.0 mm), 1 cycle each",
       "elements": "4,961 nodes · 22,310 elements", "color": "var(--cyc)",
       "glob": "2026-09-24_235853_cyclic_crushing*"}
CYC["dir"], CYC["samples"], CYC["n"] = console(CYC["glob"])
CYC["t0"] = datetime.datetime.strptime(CYC["dir"].name[:17], "%Y-%m-%d_%H%M%S")
CYC["done"] = (CYC["dir"] / "data.json").exists()
import subprocess as _sp
CYC["alive"] = ((NOW.timestamp() - (CYC["dir"] / "console.log").stat().st_mtime) < 1800
                and _sp.run(["pgrep", "-f", "run.py --analysis cyclic"], capture_output=True).returncode == 0)

# next · A (2026-10-21): the pushover twin of the cyclic — same model, iso 0 (what the cyclic actually had, D112)
TWIN = {"key": "twin", "name": "pushover twin of the cyclic · measured inputs",
        "sub": "identical model to the cyclic (coupon f<sub>y</sub> 434/448, kinematic b 0.02, confined boundary f'c 47.6, top band 1000, uniform 30.5), driven monotonically to 85.0 mm = 2.32%, the cyclic's largest level · --steel-iso left OFF so it matches what the cyclic actually ran (D112)",
        "elements": "4,961 nodes · 22,310 elements", "color": "var(--ink)", "glob": "2026-10-21_141746_pushover*"}
TWIN["dir"], TWIN["samples"], TWIN["n"] = console(TWIN["glob"])
TWIN["t0"] = datetime.datetime.strptime(TWIN["dir"].name[:17], "%Y-%m-%d_%H%M%S")
TWIN["done"] = (TWIN["dir"] / "data.json").exists()
TWIN["alive"] = _sp.run(["pgrep", "-f", "run.py --analysis pushover --drift 0.023224"], capture_output=True).returncode == 0

CYC2 = {"key": "cyc2", "name": "C · cyclic with the toe fix + isotropic hardening",
        "sub": "the September cyclic's model with two changes: hoops tied to the edge (D115) and isotropic hardening a1 = a3 = 0.02 that now reaches the bars (D112 fix) · kinematic b 0.02, coupon f<sub>y</sub> 434/448, confined boundary 47.6 · the test's own 8 levels to ±2.32%, 1 cycle each",
        "elements": "4,961 nodes · 22,406 elements", "color": "var(--c2)", "glob": "2026-10-22_170352_cyclic*"}
CYC2["dir"], CYC2["samples"], CYC2["n"] = console(CYC2["glob"])
CYC2["t0"] = datetime.datetime.strptime(CYC2["dir"].name[:17], "%Y-%m-%d_%H%M%S")
CYC2["done"] = (CYC2["dir"] / "report.md").exists()
CYC2["alive"] = _sp.run(["pgrep", "-f", "--", "--steel-iso 0.02 --hoop-edge"], capture_output=True).returncode == 0

HOOP = {"key": "hoop", "name": "option a · hoops tied to the edge (D115)",
        "sub": "A's exact model plus one change: every hoop leg runs out to the edge node line (+96 steel struts), so the corner cover is tied in at the 76 mm hoop pitch · pushed to 85.0 mm = 2.32%",
        "elements": "4,961 nodes · 22,406 elements", "color": "var(--hoop)", "glob": "2026-10-22_002417_pushover*",
        "why": "What it answers: whether the 0.58% release in A is the corner cover being pushed out (D114). If tying the cover in removes or moves the drop, the drop was a lattice mechanism, not concrete behaviour."}
HOOP["dir"], HOOP["samples"], HOOP["n"] = console(HOOP["glob"])
HOOP["t0"] = datetime.datetime.strptime(HOOP["dir"].name[:17], "%Y-%m-%d_%H%M%S")
HOOP["done"] = (HOOP["dir"] / "report.md").exists()
HOOP["alive"] = _sp.run(["pgrep", "-f", "--", "--top-band 1000 --hoop-edge"], capture_output=True).returncode == 0
TWIN["why"] = ("What it answers: the cyclic has no same-input pushover, so cycling's own effect is unknown (D99), "
               "and so is what the measured materials did against the nominal pushovers.")

# the finished cyclic (D113): scored numbers copied from the run's own report.md, figures embedded from
# its figures/ — data.json is 2.45 GB, so nothing here re-reads the series
import base64 as _b64
CYC_FIN = {
    "peak": 139.9, "peak_drift": 0.4367, "raw": 142.7, "ring": 1.020, "resid_kN": 1.3, "resid_pct": 0.9,
    "steady_kN": 77.2, "steady_pct": 55.2, "hours": 123.7, "steps": 34128580, "end": "−0.000%",
    "cmp": [(17.0, 130.3, 126.4, 150.6), (34.0, 132.1, 144.6, 165.9), (51.0, 132.6, 154.9, 169.5),
            (68.0, 135.0, 163.8, 167.3)],
    "damage": ((5008, 22.4, 39, 0.2), (5836, 26.2, 221, 1.0)),
}
_fig = lambda f: "data:image/png;base64," + _b64.b64encode((CYC["dir"] / "figures" / f).read_bytes()).decode()
CYC_FIN["fig_comparison"], CYC_FIN["fig_damage"] = _fig("comparison.png"), _fig("damage.png")

def cyc_finished_block(r, f):
    rows = "".join(f"<tr><td>{u:.0f} mm · {u/36.6:.2f}%</td><td>{m:.1f}</td><td>{t:.1f}</td><td>{a:.1f}</td>"
                   f"<td class='hi'>{m/t:.3f}</td></tr>" for u, m, t, a in f["cmp"])
    tp = tips(r["samples"])
    trows = "".join(
        f"<tr><td>{'+' if s[1] > 0 else '−'}{abs(s[1]):.3f}%</td><td>{s[1]*H_MM/100:+.1f}</td><td>{s[2]:+.1f}</td>"
        + (f"<td>{env_at(s[1]):.1f}</td><td>{abs(s[2])/env_at(s[1]):.3f}</td>" if env_at(s[1]) else "<td class='dim'>—</td><td class='dim'>—</td>")
        + "</tr>" for s in tp)
    (cp, cpp, crp, crpp), (ce, cep, cre, crep) = f["damage"]
    return f'''
    <article class="run" style="--c:{r['color']}">
      <header class="run-h">
        <div><div class="run-name">{r['name']}</div><div class="run-sub">{r['sub']} · {r['elements']}</div></div>
        <span class="chip ok"><i></i>finished · {f['hours']:.1f} h</span>
      </header>
      <div class="bar"><div class="fill" style="width:100%"></div></div>
      <dl class="kv">
        <div><dt>peak, 5 ms smoothed</dt><dd>{f['peak']:.1f} kN · <b>{f['peak']/TEST:.3f} × test</b></dd></div>
        <div><dt>at drift</dt><dd>+{f['peak_drift']:.3f}% · a sharp peak</dd></div>
        <div><dt>raw maximum</dt><dd>{f['raw']:.1f} kN · {f['ring']:.3f} × — ringing, not resistance</dd></div>
        <div><dt>residual, ascending p95</dt><dd>{f['resid_kN']:.1f} kN = {f['resid_pct']:.1f}% of peak — the peak is real</dd></div>
        <div><dt>traced</dt><dd>all 8 levels to ±2.322%, back to {f['end']} · converged</dd></div>
        <div><dt>steps · wall clock</dt><dd>{f['steps']:,} · {f['hours']:.1f} h ≈ {f['hours']/24:.2f} d</dd></div>
        <div><dt>drift capacity</dt><dd>not measured — no failure switch was on</dd></div>
        <div><dt>damage, peak → end</dt><dd>cracked {cpp:.1f}% → {cep:.1f}% · crushed {crp} → {cre}</dd></div>
      </dl>
      <h3>at matched displacement</h3>
      <div class="scroll"><table><thead><tr><th>displacement</th><th>model kN</th><th>test env.</th><th>Aydin</th><th>model / test</th></tr></thead><tbody>{rows}</tbody></table></div>
      <p><b>Stiff, then weak.</b> 1.03 × the test at 17 mm, 0.82 × at 68 mm. The model goes flat at about 130–136 kN once the bars yield. The test keeps climbing to 163 kN on strain hardening and a confined boundary that holds. These ratios come from the harness's raw-window reading (D110, not yet fixed), so they can carry up to ~2% of ringing; the peak above is smoothed and does not.</p>
      <p><b>Read these two limits with every number above.</b> (1) The bars carry <b>kinematic hardening only, b = 0.02</b>, the source's bare-bar value. The <code>--steel-iso 0.02</code> flag on the command line did nothing under <code>--materials measured</code> (D112, fixed since, after this run was built). (2) Steel rupture is off and the concrete residual is 0.2, so the wall <b>cannot fail</b>. "No level fell to 80%" is true by construction and is not a drift capacity.</p>
      <p><b>Fair:</b> peak strength, loop shape and dissipation (Concrete02 has real unload/reload rules, unlike the killed <code>comp = linear</code> attempt, D109), flexural damage location, the load-path split. <b>Not fair:</b> drift capacity, the measured initial stiffness (Table 4 sits above the uncracked section), bar buckling.</p>
      <img src="{f['fig_comparison']}" alt="the finished cyclic loops over the digitized Fig. 9(b) record, its envelope and Aydin's curve" style="border-radius:6px;border:1px solid var(--line)">
      <h3>sampled loop tips vs the test envelope at the same displacement</h3>
      <div class="scroll"><table><thead><tr><th>drift</th><th>mm</th><th>model kN</th><th>test env. kN</th><th>model / test</th></tr></thead><tbody>{trows}</tbody></table></div>
      <p>Tips are raw 50k-step console samples, so a tip can sit up to ~0.045% drift short of the true reversal.</p>
      <img src="{f['fig_damage']}" alt="damage at peak shear and at the end of the protocol: cracked and crushed struts" style="border-radius:6px;border:1px solid var(--line)">
      <p>Damage stays in the flexural zone over the lower half. Crushing is limited to the two boundary toes and grows from {crp} to {cre} struts ({crpp:.1f}% → {crep:.1f}%) over the last levels.</p>
    </article>'''

# the two finished hardening pushovers: full series from their own logs, smoothed peaks from report.md
for _r, _pat in ((HARD, "2026-09-23_080145_pushover*"), (LIN, "2026-09-22_164402_pushover*")):
    _, _r["samples"], _r["n"] = console(_pat)
HARD.update(color="var(--b15)", peak=140.0, peak_drift=1.99,
            sub="one-variable twin of the b = 0.01 run below — only the post-yield slope changes · 2.0% target · "
                "peak on a flat top 1.85–2.00% that ends AT the target, so a LOWER BOUND")
LIN.update(peak_drift=0.56)

def env_at(d_pct):
    """Test envelope (rw2_ref.json `env`, both signs) interpolated at a signed drift."""
    pts = sorted((p for p in REF["env"] if (p[0] > 0) == (d_pct > 0)), key=lambda p: abs(p[0]))
    xs = [abs(p[0]) for p in pts]; ys = [abs(p[1]) for p in pts]; x = abs(d_pct)
    if not xs or x < xs[0] or x > xs[-1]:
        return None
    for i in range(1, len(xs)):
        if xs[i] >= x:
            f = (x - xs[i-1]) / ((xs[i] - xs[i-1]) or 1)
            return ys[i-1] + f * (ys[i] - ys[i-1])
    return ys[-1]

def tips(samples):
    """Sampled loop tips: local extrema of drift in the 50k-step console samples (±0.045% of the true reversal)."""
    out = []
    for k in range(1, len(samples) - 1):
        a, b, c = samples[k-1][1], samples[k][1], samples[k+1][1]
        if (b > a and b >= c and b > 0) or (b < a and b <= c and b < 0):
            out.append(samples[k])
    return out

def finished_block(r, f):
    cmp_rows = "".join(f"<tr><td>{c['at_mm']:.1f} mm · {c['at_mm']/36.6:.2f}%</td><td>{c['model_kN']:.1f}</td>"
                       f"<td>{(c.get('test_envelope_kN') or float('nan')):.1f}</td><td>{(c.get('model_over_test') or float('nan')):.3f}</td></tr>"
                       for c in f["comparison"] if c.get("test_envelope_kN"))
    lp_rows = "".join(f"<tr><td>{a:.1f}%</td><td>{v:.0f}%</td><td>{rb:.0f}%</td><td>{dg:.0f}%</td></tr>" for a, dg, rb, v in f["loadpath"])
    cap = (f"{f['capacity']*100:.2f}% on the 5 ms curve — a ringing dip; windows of 10 ms and longer never cross 80%, and the run ends at {f['end_shear']/f['peak']:.3f} × peak"
           if f.get("capacity") else f"not reached — ends at {f['end_shear']/f['peak']:.3f} × peak")
    return f'''
    <article class="run" style="--c:{r['color']}">
      <header class="run-h">
        <div><div class="run-name">{r['name']}</div><div class="run-sub">{r['sub']} · {r['elements']}</div></div>
        <span class="chip ok"><i></i>finished · {f['hours']:.1f} h</span>
      </header>
      <div class="bar"><div class="fill" style="width:100%"></div></div>
      <dl class="kv">
        <div><dt>peak, {f['window_ms']:g} ms smoothed</dt><dd>{f['peak']:.1f} kN · <b>{f['peak']/TEST:.3f} × test</b></dd></div>
        <div><dt>at drift</dt><dd>{f['peak_drift']:.2f}% · plateau {f['plateau'][0]:.2f}–{f['plateau'][1]:.2f}%</dd></div>
        <div><dt>raw maximum</dt><dd>{f['raw']:.1f} kN · {f['ring']:.2f} × — ringing, not resistance</dd></div>
        <div><dt>end of run</dt><dd>{f['end_shear']:.1f} kN at {f['end_drift']:.2f}% · {f['end_shear']/TEST:.3f} × test</dd></div>
        <div><dt>residual, ascending p95</dt><dd>{f['residual_pct']:.1f}% of peak — the peak is real resistance</dd></div>
        <div><dt>drift capacity (80% drop)</dt><dd>{cap}</dd></div>
      </dl>
      <h3>at matched displacement</h3>
      <div class="scroll"><table><thead><tr><th>displacement</th><th>model kN</th><th>test envelope</th><th>model / test</th></tr></thead><tbody>{cmp_rows}</tbody></table></div>
      <h3>share of the overturning moment across the base cut</h3>
      <div class="scroll"><table><thead><tr><th>drift</th><th>vertical struts</th><th>rebar</th><th>diagonals</th></tr></thead><tbody>{lp_rows}</tbody></table></div>
      <p>The concrete verticals shed from 44% to 32% while the bars pick up 28% → 39%: the compressed boundary element passes its peak strain and hands its share to the steel, which at nominal f<sub>y</sub> without hardening cannot grow. That is the 138 → 125 kN step at 0.6%. Only 66 of 22,002 struts are past ε<sub>c0</sub> at the end, all in the compression toe.</p>
      <img src="{f['fig_comparison']}" alt="this run against the digitized record and Aydin's curve" style="border-radius:6px;border:1px solid var(--line)">
      <img src="{f['fig_damage']}" alt="damage pattern at peak and at the end" style="border-radius:6px;border:1px solid var(--line)">
    </article>'''

def run_block(r):
    if r["key"] in FIN:
        return finished_block(r, FIN[r["key"]])
    i, d, v, t = r["samples"][-1]; rate = i / t; total_h = r["n"] / rate / 3600
    t0 = r.get("t0", T0); elr = (NOW - t0).total_seconds()
    pct = min(100, (i + rate * (elr - t)) / r["n"] * 100); eta = t0 + datetime.timedelta(hours=total_h)
    peak = max(s[2] for s in r["samples"]); pk_d = [s[1] for s in r["samples"] if s[2] == peak][0]
    done = i >= r["n"] * 0.99
    chip = '<span class="chip ok"><i></i>finished</span>' if done else '<span class="chip live"><i></i>running</span>'
    pk_peak, pk_lbl = (r.get("peak", peak), "peak, 5 ms") if done else (peak, "peak so far")
    if done and "peak_drift" in r:
        pk_d = r["peak_drift"]
    fin_time = f'{total_h:.1f} h' if done else f'{eta:%a %H:%M}'
    fin_lbl = "elapsed" if done else "eta"
    rows = "".join(f"<tr><td>{s[1]:.3f}%</td><td>{s[2]:.1f}</td><td>{s[2]/TEST:.3f}</td>"
                   f"<td class='dim'>{s[0]//1000:,}k</td></tr>" for s in r["samples"])
    return f'''
    <article class="run" style="--c:{r['color']}">
      <header class="run-h">
        <div><div class="run-name">{r['name']}</div><div class="run-sub">{r['sub']} · {r['elements']}</div></div>
        {chip}
      </header>
      <div class="bar"><div class="fill" style="width:{100 if done else pct:.1f}%"></div></div>
      <dl class="kv">
        <div><dt>progress</dt><dd>{100 if done else pct:.0f}% · step {i:,} of {r['n']:,}</dd></div>
        <div><dt>rate</dt><dd>{rate:.0f} steps/s</dd></div>
        <div><dt>{fin_lbl}</dt><dd>{fin_time}</dd></div>
        <div><dt>{pk_lbl}</dt><dd>{pk_peak:.1f} kN · {pk_peak/TEST:.3f} × test · at {pk_d:.2f}%</dd></div>
      </dl>
      <div class="scroll"><table><thead><tr><th>drift</th><th>base shear kN</th><th>/ test</th><th>step</th></tr></thead><tbody>{rows}</tbody></table></div>
    </article>'''


def cyc_block(r):
    S = r["samples"]
    if not S:
        return f'<article class="run" style="--c:{r["color"]}"><div class="run-name">{r["name"]}</div><p>Built, no 50k-step sample yet.</p></article>'
    i, d, v, t = S[-1]
    w = S[-7:] if len(S) >= 7 else S
    rate = (w[-1][0] - w[0][0]) / max(1, w[-1][3] - w[0][3]) if len(w) > 1 else i / max(1, t)
    pct = i / r["n"] * 100
    eta = r["t0"] + datetime.timedelta(seconds=t + (r["n"] - i) / rate)
    pos = max(S, key=lambda s: s[2]); neg = min(S, key=lambda s: s[2])
    reached = max(abs(s[1]) for s in S)
    state = ("finished" if r["done"] else "running" if r["alive"] else "STOPPED — process gone, no data.json")
    chip = ('<span class="chip ok"><i></i>finished</span>' if r["done"] else
            '<span class="chip live"><i></i>running</span>' if r["alive"] else
            '<span class="chip todo">stopped?</span>')
    tp = tips(S)
    trows = "".join(
        f"<tr><td>{'+' if s[1] > 0 else '−'}{abs(s[1]):.3f}%</td><td>{s[1]*H_MM/100:+.1f}</td><td>{s[2]:+.1f}</td>"
        + (f"<td>{env_at(s[1]):.1f}</td><td>{abs(s[2])/env_at(s[1]):.3f}</td>" if env_at(s[1]) else "<td class='dim'>—</td><td class='dim'>—</td>")
        + f"<td class='dim'>{s[0]//1000:,}k</td></tr>" for s in tp)
    tip_tbl = (f'<h3>sampled loop tips vs the test envelope at the same displacement</h3>'
               f'<div class="scroll"><table><thead><tr><th>drift</th><th>mm</th><th>model kN</th><th>test env. kN</th><th>model / test</th><th>step</th></tr></thead>'
               f'<tbody>{trows}</tbody></table></div>') if tp else ""
    return f'''
    <article class="run" style="--c:{r['color']}">
      <header class="run-h">
        <div><div class="run-name">{r['name']}</div><div class="run-sub">{r['sub']} · {r['elements']}</div></div>
        {chip}
      </header>
      <div class="bar"><div class="fill" style="width:{pct:.2f}%"></div></div>
      <dl class="kv">
        <div><dt>progress</dt><dd>{pct:.1f}% · step {i:,} of {r['n']:,}</dd></div>
        <div><dt>rate, last 6 samples</dt><dd>{rate:.1f} steps/s</dd></div>
        <div><dt>eta at that rate</dt><dd>{eta:%a %d %b %H:%M}</dd></div>
        <div><dt>elapsed</dt><dd>{t/3600:.1f} h · {state}</dd></div>
        <div><dt>peak sample so far, +</dt><dd>{pos[2]:+.1f} kN · {pos[2]/TEST:.3f} × test · at {pos[1]:+.3f}%</dd></div>
        <div><dt>peak sample so far, −</dt><dd>{(f'{neg[2]:+.1f} kN · {abs(neg[2])/TEST:.3f} × test · at {neg[1]:+.3f}%' if neg[2] < 0 else 'no negative half-cycle yet')}</dd></div>
        <div><dt>largest drift so far</dt><dd>{reached:.3f}% = {reached*H_MM/100:.1f} mm of 73.2</dd></div>
        <div><dt>last sample</dt><dd>{d:+.3f}% · {v:+.1f} kN</dd></div>
      </dl>
      <p>Peaks here are RAW console samples every 50,000 steps — unsmoothed, so they can carry ringing, and a sampled tip can sit up to 0.045% drift short of the true reversal. The 5 ms smoothed peak exists only when the run finishes.</p>
      {tip_tbl}
    </article>'''

def run_state(r):
    return "finished" if r["done"] else "running" if r["alive"] else "stopped"

def run_chip(r):
    return {"finished": '<span class="chip ok"><i></i>done</span>', "running": '<span class="chip live"><i></i>running</span>',
            "stopped": '<span class="chip todo">stopped?</span>'}[run_state(r)]

TWIN_STATE, TWIN_CHIP = run_state(TWIN), run_chip(TWIN)
HOOP_STATE, HOOP_CHIP = run_state(HOOP), run_chip(HOOP)

def twin_block(r):
    if not r["samples"]:
        return (f'<article class="run" style="--c:{r["color"]}"><header class="run-h"><div><div class="run-name">{r["name"]}</div>'
                f'<div class="run-sub">{r["sub"]} · {r["elements"]}</div></div>{run_chip(r)}</header>'
                f'<p>Launched {r["t0"]:%d %b %H:%M}, detached (own session, ppid = launchd). Built; no 50k-step sample yet.</p></article>')
    i, d, v, t = r["samples"][-1]
    w = r["samples"][-7:]
    rate = (w[-1][0] - w[0][0]) / max(1, w[-1][3] - w[0][3]) if len(w) > 1 else i / max(1, t)
    pct = i / r["n"] * 100
    eta = r["t0"] + datetime.timedelta(seconds=t + (r["n"] - i) / rate)
    pk = max(r["samples"], key=lambda s: s[2])
    rows = "".join(f"<tr><td>{s[1]:.3f}%</td><td>{s[1]*H_MM/100:.1f}</td><td>{s[2]:.1f}</td><td>{s[2]/TEST:.3f}</td>"
                   + (f"<td>{env_at(s[1]):.1f}</td><td>{s[2]/env_at(s[1]):.3f}</td>" if env_at(s[1]) else "<td class='dim'>—</td><td class='dim'>—</td>")
                   + f"<td class='dim'>{s[0]//1000:,}k</td></tr>" for s in r["samples"])
    return f'''
    <article class="run" style="--c:{r['color']}">
      <header class="run-h">
        <div><div class="run-name">{r['name']}</div><div class="run-sub">{r['sub']} · {r['elements']}</div></div>
        {run_chip(r)}
      </header>
      <div class="bar"><div class="fill" style="width:{pct:.2f}%"></div></div>
      <dl class="kv">
        <div><dt>progress</dt><dd>{pct:.1f}% · step {i:,} of {r['n']:,}</dd></div>
        <div><dt>rate, last 6 samples</dt><dd>{rate:.1f} steps/s</dd></div>
        <div><dt>eta at that rate</dt><dd>{eta:%a %d %b %H:%M}</dd></div>
        <div><dt>elapsed</dt><dd>{t/3600:.1f} h · launched {r['t0']:%d %b %H:%M}, detached</dd></div>
        <div><dt>peak sample so far</dt><dd>{pk[2]:.1f} kN · {pk[2]/TEST:.3f} × test · at {pk[1]:.3f}%</dd></div>
        <div><dt>last sample</dt><dd>{d:.3f}% = {d*H_MM/100:.1f} mm of 85.0 · {v:.1f} kN</dd></div>
      </dl>
      <p>{r['why']} Samples are raw, every 50,000 steps; the 5 ms smoothed peak comes at the end.</p>
      <div class="scroll"><table><thead><tr><th>drift</th><th>mm</th><th>kN</th><th>/ test</th><th>test env.</th><th>/ env.</th><th>step</th></tr></thead><tbody>{rows}</tbody></table></div>
    </article>'''

TWIN_FIN = {
    "peak": 143.5, "peak_drift": 0.5774, "plateau": (0.5259, 0.5882), "raw": 158.8, "ring": 1.106,
    "resid_kN": 1.3, "resid_pct": 0.9, "hours": 9.15, "steps": 2534414, "end_shear": 136.4,
    # smoothed (5 ms) at matched displacement, push vs the cyclic's smoothed positive envelope (D110 done ad hoc)
    "cmp": [(17.0, 141.7, 129.2, 126.4), (34.0, 133.9, 131.7, 144.6), (51.0, 133.3, 131.0, 154.9),
            (68.0, 134.8, 131.9, 163.8)],
    "loadpath": [(0.3, 44, 27, 28), (0.577, 39, 24, 36), (0.65, 32, 31, 36), (1.0, 32, 30, 39), (2.32, 31, 29, 40)],
}
if TWIN["done"]:
    _tf = lambda f: "data:image/png;base64," + _b64.b64encode((TWIN["dir"] / "figures" / f).read_bytes()).decode()
    TWIN_FIN["fig_comparison"] = _tf("comparison.png")

def twin_finished_block(r, f):
    rows = "".join(f"<tr><td>{u:.0f} mm · {u/36.6:.2f}%</td><td>{m:.1f}</td><td>{c:.1f}</td><td>{t:.1f}</td>"
                   f"<td class='hi'>{m/t:.3f}</td><td>{c/m:.3f}</td></tr>" for u, m, c, t in f["cmp"])
    lp = "".join(f"<tr><td>{a:g}%</td><td>{v}%</td><td>{dg}%</td><td>{rb}%</td></tr>" for a, v, dg, rb in f["loadpath"])
    return f'''
    <article class="run" style="--c:{r['color']}">
      <header class="run-h">
        <div><div class="run-name">{r['name']}</div><div class="run-sub">{r['sub']} · {r['elements']}</div></div>
        <span class="chip ok"><i></i>finished · {f['hours']:.1f} h</span>
      </header>
      <div class="bar"><div class="fill" style="width:100%"></div></div>
      <dl class="kv">
        <div><dt>peak, 5 ms smoothed</dt><dd>{f['peak']:.1f} kN · <b>{f['peak']/TEST:.3f} × test</b></dd></div>
        <div><dt>at drift</dt><dd>{f['peak_drift']:.2f}% · flat top {f['plateau'][0]:.2f}–{f['plateau'][1]:.2f}%</dd></div>
        <div><dt>raw maximum</dt><dd>{f['raw']:.1f} kN · {f['ring']:.3f} × — ringing at the release</dd></div>
        <div><dt>residual, ascending p95</dt><dd>{f['resid_kN']:.1f} kN = {f['resid_pct']:.1f}% of peak</dd></div>
        <div><dt>traced</dt><dd>to 2.322% = 85.0 mm, converged · ends at {f['end_shear']:.1f} kN</dd></div>
        <div><dt>vs the cyclic peak</dt><dd>{f['peak']/139.9:.3f} × (139.9 kN at 0.44%)</dd></div>
      </dl>
      <h3>smoothed, at matched displacement: push vs the cyclic's envelope</h3>
      <div class="scroll"><table><thead><tr><th>displacement</th><th>push kN</th><th>cyclic env.</th><th>test env.</th><th>push / test</th><th>cyclic / push</th></tr></thead><tbody>{rows}</tbody></table></div>
      <p><b>What cycling cost:</b> about 2% from 34 mm on. At 17 mm it cost 9%, because the cyclic released earlier, during its 0.44% and −0.35% cycles, while the push held on to 0.58%. These are 5 ms smoothed values for both runs, so the D110 ringing problem does not apply to this table.</p>
      <h3>share of the base moment across the cut</h3>
      <div class="scroll"><table><thead><tr><th>drift</th><th>vertical struts</th><th>diagonals</th><th>rebar</th></tr></thead><tbody>{lp}</tbody></table></div>
      <p><b>The step-down is one sudden event.</b> At 21.5 mm (0.58%) the shear drops in a single instant (the vertical streak in the figure) and settles at about 133 kN. The vertical struts' share of the base moment falls from 39% to 32%, and the diagonals take it up; the bars stay at 36%. At the peak snapshot, the edge nodes of the compressed corner (x = 1220 mm, 30–92 mm above the base) had already moved 22–29 mm outward, more than the 21.6 mm at the top of the wall. That looks like the corner cover being pushed out as a truss mechanism, not concrete softening. Two snapshots cannot time it exactly.</p>
      {f'<img src="{f["fig_comparison"]}" alt="the twin pushover against the digitized record, its envelope and Aydin" style="border-radius:6px;border:1px solid var(--line)">' if f.get("fig_comparison") else ""}
    </article>'''

HOOP_FIN = {"peak": 144.8, "plateau": (0.6038, 2.3224), "raw": 161.3, "ring": 1.114, "resid": 1.0, "hours": 9.76,
            # smoothed (5 ms) at matched displacement: option a, A, test envelope
            "cmp": [(17.0, 142.0, 141.7, 126.4), (34.0, 142.6, 133.9, 144.6), (51.0, 143.1, 133.3, 154.9), (68.0, 142.3, 134.8, 163.8)],
            "loadpath": [(0.3, 45, 27, 28), (0.577, 39, 25, 36), (0.65, 38, 26, 36), (1.0, 33, 27, 40), (2.32, 32, 25, 42)]}
if HOOP["done"]:
    HOOP_FIN["fig_comparison"] = "data:image/png;base64," + _b64.b64encode((HOOP["dir"] / "figures" / "comparison.png").read_bytes()).decode()

def hoop_finished_block(r, f):
    rows = "".join(f"<tr><td>{u:.0f} mm · {u/36.6:.2f}%</td><td>{h:.1f}</td><td>{a:.1f}</td><td>{t:.1f}</td>"
                   f"<td class='hi'>{h/t:.3f}</td><td>{a/t:.3f}</td><td>{h/a:.3f}</td></tr>" for u, h, a, t in f["cmp"])
    lp = "".join(f"<tr><td>{x:g}%</td><td>{v}%</td><td>{dg}%</td><td>{rb}%</td></tr>" for x, v, dg, rb in f["loadpath"])
    return f'''
    <article class="run" style="--c:{r['color']}">
      <header class="run-h">
        <div><div class="run-name">{r['name']}</div><div class="run-sub">{r['sub']} · {r['elements']}</div></div>
        <span class="chip ok"><i></i>finished · {f['hours']:.1f} h</span>
      </header>
      <div class="bar"><div class="fill" style="width:100%"></div></div>
      <dl class="kv">
        <div><dt>plateau, 5 ms smoothed</dt><dd>142–145 kN · <b>{f['peak']/TEST:.3f} × test</b> at its top</dd></div>
        <div><dt>flat from</dt><dd>{f['plateau'][0]:.2f}% to {f['plateau'][1]:.2f}% — no release</dd></div>
        <div><dt>raw maximum</dt><dd>{f['raw']:.1f} kN · {f['ring']:.3f} × — ringing</dd></div>
        <div><dt>residual, ascending p95</dt><dd>{f['resid']:.1f}% of peak</dd></div>
      </dl>
      <h3>smoothed, at matched displacement</h3>
      <div class="scroll"><table><thead><tr><th>displacement</th><th>option a kN</th><th>A kN</th><th>test env.</th><th>a / test</th><th>A / test</th><th>a / A</th></tr></thead><tbody>{rows}</tbody></table></div>
      <p><b>The 0.58% release is gone.</b> Tying the corner cover in with the hoops (96 small steel struts) holds the curve at 142–145 kN all the way to 2.32%, where A dropped to 133–135 kN. That is +6–7% at 34–68 mm, and it confirms D114: A's step-down was the cover being pushed out of the corner, a lattice mechanism, not concrete behaviour. One cover node between two hoops (y = 61 mm) still bulges out, but it no longer takes the load path with it.</p>
      <h3>share of the base moment across the cut</h3>
      <div class="scroll"><table><thead><tr><th>drift</th><th>vertical struts</th><th>diagonals</th><th>rebar</th></tr></thead><tbody>{lp}</tbody></table></div>
      <p>The concrete verticals keep 38% of the base moment through 0.65% drift, where A's fell to 32%; the bars then take more as they yield (36% → 42%). The gap that remains to the test is at large drift: the test climbs to 163 kN at 1.5–2%, the model stays flat. That is the steel-hardening question C was planned for.</p>
      {f'<img src="{f["fig_comparison"]}" alt="option a against the digitized record, its envelope and Aydin" style="border-radius:6px;border:1px solid var(--line)">' if f.get("fig_comparison") else ""}
    </article>'''

# C (D117): scored on the 5 ms smoothed series (scratch extract of data.json via mmap; data.json is 2.45 GB)
CYC2_FIN = {"peak": 146.9, "peak_drift": 2.322, "plateau": (0.665, 2.321), "raw": 157.6, "raw_drift": 1.794,
            "ring": 1.073, "resid_kN": 1.3, "resid_pct": 0.9, "steady_kN": 27.6, "steady_pct": 18.8,
            "hours": 440653 / 3600, "steps": 34131359,
            # u mm, C, Sep cyclic, option a push, test envelope — outermost loop through u, smoothed
            "cmp": [(17, 140.8, 130.0, 142.0, 126.4), (34, 144.2, 132.1, 142.6, 144.6), (51, 144.9, 131.2, 143.1, 154.9),
                    (68, 144.6, 132.0, 142.3, 163.8), (-17, -139.6, -129.8, -142.0, -133.9), (-34, -143.2, -130.7, -142.6, -145.4),
                    (-51, -145.5, -131.0, -143.1, -153.9), (-68, -141.2, -130.9, -142.3, -161.3)],
            # level drift %, C +tip, C -tip, Sep +tip, Sep -tip, iso share + , iso share -  ((C/opt-a)/(Sep/A), smoothed tips)
            "iso": [(0.437, 140.0, -139.2, 139.6, -127.9, 1.000, None), (0.665, 145.6, -144.8, 134.0, -133.6, 1.002, 1.000),
                    (0.900, 145.0, -144.0, 133.8, -133.2, 1.022, 1.019), (1.372, 145.2, -146.0, 130.8, -131.4, 1.032, 1.033),
                    (1.836, 144.6, -145.4, 133.4, -133.2, 1.025, 1.032), (2.322, 146.6, -144.6, 133.4, -124.4, 1.035, None)],
            "energy": [(0.083, 135, 135), (0.202, 474, 472), (0.437, 1262, 1231), (0.665, 2248, 2124), (0.900, 3756, 3396),
                       (1.372, 8680, 7573), (1.836, 13962, 11045), (2.322, 19235, 15021)],
            # end-of-protocol snapshot, strain viewer method (change of length; rotation > 20 deg its own class)
            "damage_end": {"C": (4834, 16, 30, 251), "Sep": (4848, 22, 260, 257)}}
if CYC2["done"]:
    CYC2_FIN["fig_comparison"] = "data:image/png;base64," + _b64.b64encode((CYC2["dir"] / "figures" / "comparison.png").read_bytes()).decode()

def c2_finished_block(r, f):
    rows = "".join(f"<tr><td>{u:+.0f} mm · {u/36.6:+.2f}%</td><td>{c:+.1f}</td><td>{s:+.1f}</td><td>{h:+.1f}</td><td>{t:+.1f}</td>"
                   f"<td class='hi'>{c/t:.3f}</td><td>{s/t:.3f}</td><td>{c/s:.3f}</td><td>{c/h:.3f}</td></tr>" for u, c, s, h, t in f["cmp"])
    iso = "".join(f"<tr><td>±{L:.3f}%</td><td>{cp:+.1f} / {cn:+.1f}</td><td>{sp:+.1f} / {sn:+.1f}</td>"
                  f"<td class='hi'>{ip:.3f}</td><td>{(f'{im:.3f}' if im else '<span class=dim>—</span>')}</td></tr>"
                  for L, cp, cn, sp, sn, ip, im in f["iso"])
    en = "".join(f"<tr><td>±{L:.3f}%</td><td>{c:,}</td><td>{s:,}</td><td>{c/s:.3f}</td></tr>" for L, c, s in f["energy"])
    tc, ts = sum(e[1] for e in f["energy"]), sum(e[2] for e in f["energy"])
    (cc, ccr, cro, cy), (sc, scr, sro, sy) = f["damage_end"]["C"], f["damage_end"]["Sep"]
    return f'''
    <article class="run" style="--c:{r['color']}">
      <header class="run-h">
        <div><div class="run-name">{r['name']}</div><div class="run-sub">{r['sub']} · {r['elements']}</div></div>
        <span class="chip ok"><i></i>finished · {f['hours']:.1f} h</span>
      </header>
      <div class="bar"><div class="fill" style="width:100%"></div></div>
      <dl class="kv">
        <div><dt>peak, 5 ms smoothed</dt><dd>{f['peak']:.1f} kN · <b>{f['peak']/TEST:.3f} × test</b></dd></div>
        <div><dt>flat top</dt><dd>within 0.5% from {f['plateau'][0]:.2f}% to {f['plateau'][1]:.2f}% — "drift at peak" is an argmax</dd></div>
        <div><dt>raw maximum</dt><dd>{f['raw']:.1f} kN at {f['raw_drift']:.2f}% · {f['ring']:.3f} × — ringing</dd></div>
        <div><dt>residual, ascending p95</dt><dd>{f['resid_kN']:.1f} kN = {f['resid_pct']:.1f}% of peak — the peak is real</dd></div>
        <div><dt>traced</dt><dd>all 8 levels to ±2.322%, back to −0.000% · converged</dd></div>
        <div><dt>steps · wall clock</dt><dd>{f['steps']:,} · {f['hours']:.1f} h ≈ {f['hours']/24:.2f} d</dd></div>
        <div><dt>vs the September cyclic</dt><dd>{f['peak']/139.9:.3f} × on peak (139.9 kN)</dd></div>
        <div><dt>drift capacity</dt><dd>not measured — no failure switch was on</dd></div>
      </dl>
      <h3>smoothed, at matched displacement — outermost loop through each displacement</h3>
      <div class="scroll"><table><thead><tr><th>displacement</th><th>C</th><th>Sep cyclic</th><th>option a push</th><th>test env.</th><th>C / test</th><th>Sep / test</th><th>C / Sep</th><th>C / opt a</th></tr></thead><tbody>{rows}</tbody></table></div>
      <p><b>8–11% above the September cyclic at every displacement, and on top of the option a push.</b> C tracks the monotonic option a curve to within 2% (0.98–1.02 ×), so with the corner tied in, cycling no longer costs anything measurable. Both the September run and these ratios are 5 ms smoothed, so ringing does not enter them.</p>
      <h3>hardening's own share at the loop tips</h3>
      <div class="scroll"><table><thead><tr><th>level</th><th>C tips + / −</th><th>Sep tips + / −</th><th>iso share +</th><th>iso share −</th></tr></thead><tbody>{iso}</tbody></table></div>
      <p><b>Isotropic hardening adds 2–3.5%, from 0.9% drift on.</b> The share is (C / option a) ÷ (Sep / A) at each tip. That cancels the toe fix (in both numerator and denominator) and the cost of cycling, leaving the iso flag. It is 1.000 up to 0.665%, 1.02 at 0.90%, 1.025–1.035 from 1.37% to 2.32%. So most of C's gain is the toe fix (option a over A is +6–7%). Two tips are left blank: the September run released at −0.437% and dropped again at its last −2.32% tip, and a monotonic pair cannot cancel those.</p>
      <p><b>The large-drift gap stays.</b> C is flat at 144–147 kN from 0.66% to 2.32% while the test climbs to 163.8 kN at 68 mm: 0.88 × there, against 0.81 × for the September run. Closing it would take another ~13% at 68 mm, about four times what iso 0.02 gave.</p>
      <h3>energy dissipated per cycle (∫V du over each full cycle)</h3>
      <div class="scroll"><table><thead><tr><th>level</th><th>C, J</th><th>Sep, J</th><th>C / Sep</th></tr></thead><tbody>{en}<tr><td class="hi">total</td><td class="hi">{tc:,}</td><td class="hi">{ts:,}</td><td class="hi">{tc/ts:.3f}</td></tr></tbody></table></div>
      <p>C's loops are fuller, not only taller: 1.21 × the September energy in total and 1.26–1.28 × in the last two levels, against ~1.09 × on force. The residual drift after each level is unchanged (+1.52 / −1.50% after the last, September +1.53 / −1.53%). There is no test number here, because the digitized record is an unordered point cloud.</p>
      <h3>damage at the end of the protocol (strain viewer, change of length)</h3>
      <div class="scroll"><table><thead><tr><th>run</th><th>cracked</th><th>past ε<sub>c0</sub></th><th>rotated &gt; 20°</th><th>bars yielded</th></tr></thead><tbody>
        <tr><td>C</td><td>{cc:,}</td><td>{ccr}</td><td class="hi">{cro}</td><td>{cy}</td></tr>
        <tr><td>Sep cyclic</td><td>{sc:,}</td><td>{scr}</td><td class="hi">{sro}</td><td>{sy}</td></tr></tbody></table></div>
      <p><b>The corner mechanism is gone under cycling too:</b> 30 rotated struts against 260, with cracking, crushing and yield nearly unchanged.</p>
      <p><b>Limits.</b> Iso a1 = a3 = 0.02 is our assumption; the source steel is kinematic only. Steel rupture is off and the concrete residual is 0.2, so the wall cannot fail and "no level fell to 80%" is not a capacity. Bar buckling is not modelled.</p>
      {f'<img src="{f["fig_comparison"]}" alt="C loops over the digitized Fig. 9(b) record, its envelope and Aydin" style="border-radius:6px;border:1px solid var(--line)">' if f.get("fig_comparison") else ""}
    </article>'''

def sw(kind, color):
    if kind == "run":
        return f'<svg width="34" height="12" viewBox="0 0 34 12"><line x1="1" y1="6" x2="33" y2="6" stroke="{color}" stroke-width="2.2"/><circle cx="8" cy="6" r="3" fill="{color}"/><circle cx="26" cy="6" r="3" fill="{color}"/></svg>'
    if kind == "dash":
        return f'<svg width="34" height="12" viewBox="0 0 34 12"><line x1="1" y1="6" x2="33" y2="6" stroke="{color}" stroke-width="1.8" stroke-dasharray="5 4"/></svg>'
    if kind == "dot":
        return f'<svg width="34" height="12" viewBox="0 0 34 12"><line x1="1" y1="6" x2="33" y2="6" stroke="{color}" stroke-width="1.6" stroke-dasharray="2 3"/></svg>'
    if kind == "fine":
        return f'<svg width="34" height="12" viewBox="0 0 34 12"><line x1="1" y1="6" x2="33" y2="6" stroke="{color}" stroke-width="1.2" stroke-dasharray="1 3"/></svg>'
    if kind == "cloud":
        return f'<svg width="34" height="12" viewBox="0 0 34 12">' + "".join(f'<rect x="{x}" y="{y}" width="1.6" height="1.6" fill="{color}"/>' for x, y in ((3,4),(7,8),(11,3),(15,7),(19,5),(23,9),(27,4),(31,7))) + '</svg>'

CLOUD_LEG = f'<span>{sw("cloud","var(--faint)")}<span><b>test loops</b> — the digitized Fig. 9(b) cyclic record, grey background</span></span>'
LEGEND_PUSH = (
    '<div class="legend">'
    + f'<span>{sw("run","var(--hoop)")}<span><b>option a</b> · twin + hoops tied to the edge · {HOOP_STATE}</span></span>'
    + f'<span>{sw("run","var(--ink)")}<span><b>pushover twin of the cyclic</b> · measured inputs · {TWIN_STATE}</span></span>'
    + f'<span>{sw("run","var(--b15)")}<span><b>b = 0.015</b> · comp linear · f<sub>y</sub> 414 · top band — finished</span></span>'
    + f'<span>{sw("run","var(--run)")}<span><b>b = 0.01</b> · comp linear · f<sub>y</sub> 414 · top band — finished</span></span>'
    + f'<span>{sw("run","var(--uni)")}<span><b>uniform 30.5</b> · crushing · b = 0.01 · Stage 1 — finished</span></span>'
    + f'<span>{sw("run","var(--gra)")}<span><b>graded 25</b> · crushing · b = 0.01 · Stage 1 — finished</span></span>'
    + f'<span>{sw("dash","var(--test)")}<span><b>test envelope</b> — running maximum of the digitized loops</span></span>'
    + f'<span>{sw("fine","var(--test)")}<span><b>163.3 kN</b> — measured peak, Table 4</span></span>'
    + f'<span>{sw("dot","var(--aydin)")}<span><b>Aydin 2019</b> — his lattice, horizon 1.5d, 169.8 kN = 1.040 ×</span></span>'
    + CLOUD_LEG + '</div>')
LEGEND_CYC = (
    '<div class="legend">'
    + f'<span>{sw("run","var(--ink)")}<span><b>pushover twin</b> — same model, monotonic, {TWIN_STATE}</span></span>'
    + f'<span>{sw("run","var(--hoop)")}<span><b>option a</b> — twin + hoops tied to the edge, {HOOP_STATE}</span></span>'
    + f'<span>{sw("run","var(--c2)")}<span><b>C</b> — cyclic, toe fix + iso 0.02, {run_state(CYC2)}, raw 50k-step console samples</span></span>'
    + f'<span>{sw("run","var(--cyc)")}<span><b>model loops</b> — the finished crushing cyclic, measured inputs to ±2.32%, raw 50k-step console samples</span></span>'
    + CLOUD_LEG + '</div>')

uni, gra = STATE["runs"]
u_peak = max(s[2] for s in uni["samples"]); u_last = uni["samples"][-1]
html = f'''<title>RW2 Run Board</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
:root{{
  --ground:#EEF1F3; --surface:#FFFFFF; --sunken:#E3E8EC; --ink:#171B20; --muted:#5A6470;
  --faint:#87919C; --line:#D5DBE1; --line-strong:#B9C2CB;
  --test:#A63D2F; --test-soft:#A63D2F1A; --gra:#1E5A86; --uni:#2E7D5B; --aydin:#7A6AA6;
  --run:#B27A19; --run-soft:#B27A191C; --cyc:#0E7490; --b15:#B8457A; --hoop:#7C3AED; --c2:#C026D3; --ok:#1F6E4A; --ok-soft:#1F6E4A18; --warn:#A63D2F;
  --display:"Archivo",-apple-system,BlinkMacSystemFont,sans-serif; --sans:"IBM Plex Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
}}
@media (prefers-color-scheme:dark){{ :root:not([data-theme="light"]){{
  --ground:#101418; --surface:#181E24; --sunken:#1F262E; --ink:#E6EAEE; --muted:#98A2AD; --faint:#6C7681;
  --line:#2A333C; --line-strong:#3D4854; --test:#D9705C; --test-soft:#D9705C22; --gra:#6FA8D6; --uni:#63B58E; --aydin:#B0A3D6;
  --run:#D6A64A; --run-soft:#D6A64A22; --ok:#5DB58A; --ok-soft:#5DB58A1E; --warn:#D9705C; --cyc:#4FB3CC; --b15:#E08AB0; --hoop:#A78BFA; --c2:#E879F9; }} }}
:root[data-theme="dark"]{{
  --ground:#101418; --surface:#181E24; --sunken:#1F262E; --ink:#E6EAEE; --muted:#98A2AD; --faint:#6C7681;
  --line:#2A333C; --line-strong:#3D4854; --test:#D9705C; --test-soft:#D9705C22; --gra:#6FA8D6; --uni:#63B58E; --aydin:#B0A3D6;
  --run:#D6A64A; --run-soft:#D6A64A22; --ok:#5DB58A; --ok-soft:#5DB58A1E; --warn:#D9705C; --cyc:#4FB3CC; --b15:#E08AB0; --hoop:#A78BFA; --c2:#E879F9; }}
*{{box-sizing:border-box}}
body{{background:var(--ground); color:var(--ink); font:15px/1.55 var(--sans); -webkit-font-smoothing:antialiased; margin:0}}
.wrap{{max-width:700px; margin:0 auto; padding:26px 18px 56px; display:flex; flex-direction:column; gap:28px}}
.eyebrow{{font:500 11px/1 var(--mono); letter-spacing:.14em; text-transform:uppercase; color:var(--faint)}}
h1{{font:700 30px/1.1 var(--display); letter-spacing:-.02em; margin:6px 0 0; text-wrap:balance}}
h2{{font:600 18px/1.2 var(--display); letter-spacing:-.01em; margin:0}}
h3{{font:500 11px/1 var(--mono); letter-spacing:.09em; text-transform:uppercase; color:var(--faint); margin:0; padding-top:4px}}
.stamp{{font:12px/1.5 var(--mono); color:var(--faint); border-top:1px solid var(--line); padding-top:8px; margin-top:10px}}
.sect{{display:flex; flex-direction:column; gap:12px}}
p{{margin:0; color:var(--muted); font-size:14px; max-width:64ch}} p b{{color:var(--ink); font-weight:600}}
.tiles{{display:grid; grid-template-columns:repeat(3,1fr); gap:10px}} @media (max-width:560px){{.tiles{{grid-template-columns:1fr 1fr}}}}
.tile{{background:var(--surface); border:1px solid var(--line); border-radius:6px; padding:12px 13px; display:flex; flex-direction:column; gap:4px}}
.tile .k{{font:500 10.5px/1 var(--mono); letter-spacing:.08em; text-transform:uppercase; color:var(--faint)}}
.tile .v{{font:600 22px/1.1 var(--display); font-variant-numeric:tabular-nums; letter-spacing:-.01em}}
.tile .s{{font:12px/1.4 var(--sans); color:var(--muted)}}
.tile.test{{border-color:var(--test); background:var(--test-soft)}}
.chip{{display:inline-flex; align-items:center; gap:6px; font:500 10.5px/1 var(--mono); letter-spacing:.06em; text-transform:uppercase; padding:4px 8px; border-radius:3px; white-space:nowrap}}
.chip i{{width:6px; height:6px; border-radius:50%; background:currentColor}}
.chip.live{{background:var(--run-soft); color:var(--run)}} .chip.ok{{background:var(--ok-soft); color:var(--ok)}} .chip.todo{{background:var(--sunken); color:var(--faint)}}
.run{{background:var(--surface); border:1px solid var(--line); border-left:4px solid var(--c); border-radius:6px; padding:14px 16px; display:flex; flex-direction:column; gap:11px}}
.run-h{{display:flex; justify-content:space-between; align-items:flex-start; gap:10px}}
.run-name{{font:600 15px/1.2 var(--display)}} .run-sub{{font:12px/1.4 var(--sans); color:var(--muted); margin-top:2px}}
.bar{{height:6px; background:var(--sunken); border-radius:3px; overflow:hidden}} .fill{{height:100%; background:var(--c); border-radius:3px}}
.kv{{display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:8px 14px; margin:0}}
.kv div{{display:flex; flex-direction:column; gap:1px}} .kv dt{{font:500 10px/1 var(--mono); letter-spacing:.08em; text-transform:uppercase; color:var(--faint)}}
.kv dd{{margin:0; font:13.5px/1.3 var(--mono); font-variant-numeric:tabular-nums}}
.scroll{{overflow-x:auto; border:1px solid var(--line); border-radius:4px; background:var(--surface)}}
table{{border-collapse:collapse; width:100%; min-width:360px}}
th,td{{text-align:right; padding:7px 10px; font:12px/1.3 var(--mono); font-variant-numeric:tabular-nums; white-space:nowrap; border-bottom:1px solid var(--line)}}
th{{font-size:10px; letter-spacing:.07em; text-transform:uppercase; color:var(--faint); font-weight:500; background:var(--sunken)}}
th:first-child,td:first-child{{text-align:left}} tbody tr:last-child td{{border-bottom:0}} td.dim{{color:var(--faint)}} td.hi{{font-weight:600}}
canvas{{width:100%; display:block; background:var(--surface); border:1px solid var(--line); border-radius:6px}}
.legend{{display:grid; grid-template-columns:1fr 1fr; gap:6px 16px; font:12px/1.35 var(--sans); color:var(--muted); padding:2px 2px 0}} .legend span{{display:flex; align-items:center; gap:8px}} .legend svg{{flex:none}} .legend b{{color:var(--ink); font-weight:600}} @media (max-width:520px){{.legend{{grid-template-columns:1fr}}}}
.ln{{width:18px; height:0; border-top:2px solid var(--c)}} .ln.dash{{border-top-style:dashed}} .ln.dot{{border-top-style:dotted}}
.gates{{border:1px solid var(--line); border-radius:6px; background:var(--surface)}}
.gate{{display:flex; justify-content:space-between; align-items:center; gap:12px; padding:10px 14px; border-bottom:1px solid var(--line)}} .gate:last-child{{border-bottom:0}}
.gate .t{{font-size:13.5px; font-weight:500}} .gate .d{{font-size:12px; color:var(--muted)}} .gate .v{{font:500 14px/1 var(--mono); font-variant-numeric:tabular-nums; text-align:right; flex:none}}
.v.ok{{color:var(--ok)}} .v.warn{{color:var(--warn)}}
.plan{{display:flex; flex-direction:column; border:1px solid var(--line); border-radius:6px; background:var(--surface)}}
.step{{display:grid; grid-template-columns:96px 1fr auto; gap:12px; align-items:center; padding:10px 14px; border-bottom:1px solid var(--line)}} .step:last-child{{border-bottom:0}}
.step .n{{font:500 11px/1 var(--mono); letter-spacing:.08em; text-transform:uppercase; color:var(--faint)}} .step .w{{font-size:13.5px}} .step .w small{{display:block; font-size:12px; color:var(--muted)}}
.find{{display:flex; flex-direction:column; gap:12px}} .f{{padding-left:12px; border-left:2px solid var(--line-strong); display:flex; flex-direction:column; gap:2px}} .f.alert{{border-left-color:var(--test)}}
.f .t{{font-size:14px; font-weight:600}} .f .b{{font-size:13.5px; color:var(--muted)}}
footer{{font:12px/1.6 var(--mono); color:var(--faint); border-top:1px solid var(--line); padding-top:12px}}
</style>
<div class="wrap">
  <header>
    <div class="eyebrow">Thomsen &amp; Wallace RW2 · lattice study</div>
    <h1>RW2 run board</h1>
    <div class="stamp">{NOW:%H:%M · %Y-%m-%d} — {STATE['stamp_note']}</div>
  </header>

  <section class="sect">
    <h2>Running now</h2>
    {cyc_block(CYC2) if not CYC2["done"] else ''}
    {cyc_block(CYC) if CYC["alive"] and not CYC["done"] else ''}
    {''.join(twin_block(r) for r in (HOOP, TWIN) if not r['done'])}
    {'' if not all(r['done'] for r in (HOOP, TWIN, CYC2)) else '<div class="gates"><div class="gate"><div><div class="t">Nothing is running</div><div class="d">C finished 27 Oct 18:30 · the next run awaits your go</div></div><span class="chip todo">idle</span></div></div>'}
    <div class="tiles">
      <div class="tile"><span class="k">C · cyclic · finished 27 Oct</span><span class="v">{CYC2_FIN['peak']/TEST:.3f} ×</span><span class="s">{CYC2_FIN['peak']:.1f} kN, flat 0.66–2.32% · toe fix + iso 0.02 (Sep cyclic: {CYC_FIN['peak']/TEST:.3f} ×)</span></div>
      <div class="tile"><span class="k">option a · finished 22 Oct</span><span class="v">0.887 ×</span><span class="s">flat 142–145 kN to 2.32% · no release (A: 0.879 ×, then 133)</span></div>
      <div class="tile test"><span class="k">measured · Aydin</span><span class="v">163.3</span><span class="s">kN, Table 4 · Aydin's own lattice 1.040 ×</span></div>
    </div>
  </section>

  <section class="sect">
    <h2>Pushover comparison</h2>
    <canvas id="cPush" style="height:320px" aria-label="Finished pushovers against the test envelope, Aydin 2019 and the measured peak, positive quadrant"></canvas>
    {LEGEND_PUSH}
    <p><b>Read at matched displacement, on the 5 ms smoothed series.</b> The hardening twins share a 0.857 × peak. From 0.8% to 1.6% drift they are within 1% of each other (b.015 / b.01 = 1.008 / 1.011 / 0.991 at 29.3 / 43.9 / 58.6 mm). They separate only after b = 0.01 steps down at ~1.68%: +6.6% at 65.9 mm, +8.0% at 72.0 mm. Against the test envelope both are 0.94 × at 0.8% and 0.86–0.87 × at 1.6%.</p>
    <div class="scroll"><table><thead><tr><th>u mm</th><th>drift</th><th>test env.</th><th>b = 0.01</th><th>b = 0.015</th><th>b.015 / b.01</th></tr></thead><tbody>
      <tr><td>14.6</td><td>0.40%</td><td>126.4</td><td>132.4</td><td>132.5</td><td>1.000</td></tr>
      <tr><td>29.3</td><td>0.80%</td><td>141.2</td><td>132.8</td><td>133.8</td><td>1.008</td></tr>
      <tr><td>43.9</td><td>1.20%</td><td>151.5</td><td>134.4</td><td>135.9</td><td>1.011</td></tr>
      <tr><td>58.6</td><td>1.60%</td><td>157.1</td><td>136.5</td><td>135.2</td><td>0.991</td></tr>
      <tr><td>65.9</td><td>1.80%</td><td>163.3</td><td>129.6</td><td>138.2</td><td class="hi">1.066</td></tr>
      <tr><td>72.0</td><td>1.97%</td><td class="dim">—</td><td>129.4</td><td>139.8</td><td class="hi">1.080</td></tr>
    </tbody></table></div>
    <div class="f alert"><span class="t">Correction (2026-09-23)</span><span class="b">This board and the live doc said b = 0.015 carries +6.0% at 58.6 mm (150.6 vs 142.1 kN, 0.957 × the test envelope). That was ringing: the report's matched-displacement table takes the MAXIMUM raw shear within ±0.73 mm of each target, several ringing periods wide. On the 5 ms smoothed series the two runs differ by −0.9% at 58.6 mm, and b = 0.015 sits at 0.861 × the test. The +7.7% at 73.2 mm survives as +8.0% at 72.0 mm.</span></div>
  </section>

  <section class="sect">
    <h2>Cyclic comparison</h2>
    <canvas id="cCyc" style="height:340px" aria-label="Finished cyclic model loops over the digitized test loops, both quadrants"></canvas>
    {LEGEND_CYC}
  </section>

  <section class="sect">
    <h2>Finished runs</h2>
    {c2_finished_block(CYC2, CYC2_FIN) if CYC2['done'] else ''}
    {hoop_finished_block(HOOP, HOOP_FIN) if HOOP['done'] else ''}
    {twin_finished_block(TWIN, TWIN_FIN) if TWIN['done'] else ''}
    {cyc_finished_block(CYC, CYC_FIN) if CYC['done'] else ''}
    {run_block(HARD)}
    <p><b>Why hardening next.</b> With f<sub>y</sub> corrected to 414, the top band and the compression law both washed out (139.9 vs 139.4 kN) — so peak is left to f<sub>y</sub>-coupon, <b>hardening</b> and confinement. b = 0.01 is the low end for Grade 60; 0.015 is the realistic central value (f<sub>u</sub>/f<sub>y</sub> ≈ 1.55 at 10% strain). RW2's measured peak sits at ~1.5% drift, deep in the bars' strain-hardening range, so unlike squat Aldemir (where b moved capacity but not peak, D101) this should lift the peak here.</p>
    {run_block(LIN)}
    <p><b>What this cell settled.</b> Run at RW2's <b>correct</b> f<sub>y</sub> = 414 (Table 1; the earlier 0.900 × came from f<sub>y</sub> 454, which is Acun &amp; Sucuoglu's specimen, not RW2) plus the dense top-zone band, it peaks at <b>139.9 kN = 0.857 ×</b> — right <b>on</b> the crushing/f<sub>y</sub>414 baseline (139.4). Two things fall out: the <b>top band does not lift the peak</b> (load-introduction, not base flexure — as predicted), and <b>comp = linear equals crushing</b> at fixed f<sub>y</sub> (D87). The gap to the test is now cleanly f<sub>y</sub>-coupon + hardening + confinement, not the compression law. Reaches 72 mm at ~130 kN = 0.79 ×.</p>
    {run_block(uni)}
    {run_block(gra)}
  </section>

  <section class="sect">
    <h2>Stage 1 · complete</h2>
    <div class="tiles">
      <div class="tile"><span class="k">uniform 30.5 · finished</span><span class="v">{FIN['uniform']['peak']/TEST:.3f} ×</span><span class="s">peak {FIN['uniform']['peak']:.1f} kN at {FIN['uniform']['peak_drift']:.2f}% · to 2.5%, converged</span></div>
      <div class="tile"><span class="k">graded 25 · finished</span><span class="v">{FIN['graded']['peak']/TEST:.3f} ×</span><span class="s">peak {FIN['graded']['peak']:.1f} kN at {FIN['graded']['peak_drift']:.2f}% · to 2.5%, converged</span></div>
      <div class="tile test"><span class="k">measured · Aydin</span><span class="v">163.3</span><span class="s">kN, Table 4 · Aydin's own lattice 1.040 ×</span></div>
    </div>
    <p>Both runs are the same cell — <b>crushing / solved / perfect bond</b>, Concrete02, b = 0.01, f<sub>y</sub> 414 (nominal), no rupture switch, ζ = 0.5, 7.6 mm/s, explicit CentralDifference, target <b>2.5% drift</b> — and differ only in the grid. Both runs are finished and scored from their stored series (5 ms smoothing — T1 is 20 ms here, D106).</p>
    <p><b>The two grids give one answer.</b> Peaks 139.4 (uniform) and 138.3 kN (graded), 0.854 and 0.847 × the measured; at matched drift the graded/uniform ratio runs 0.98–1.05 from 0.3% to 2.5%. So the peak, the 0.6% step and the post-peak slide are properties of the model, not of the discretization — the same conclusion Aldemir's mesh 25/50 pair gave (D98). Both are the flexural-yield plateau the section check predicted (134 kN at nominal f<sub>y</sub>, no hardening), and both fall behind a test that keeps rising to 163 kN at ~1.5%.</p>
  </section>

  <section class="sect">
    <h2>Stage 0 · gates</h2>
    <div class="gates">
      <div class="gate"><div><div class="t">Harness regression after the lift (D103)</div><div class="d">master report, payload, 2 smoke runs, 38 run sheets — 45 Aldemir runs before vs after</div></div><span class="v ok">4 / 4 identical</span></div>
      <div class="gate"><div><div class="t">Fig. 9(b) digitized</div><div class="d">envelope peak vs Table 4; the two simulated plateaus 0.994 / 1.018; record unclipped</div></div><span class="v ok">1.003 ×</span></div>
      <div class="gate"><div><div class="t">K<sub>lattice</sub> / K<sub>continuum</sub> — graded grid</div><div class="d">same grid, rebar, BCs. Aldemir gave 0.999; here the D53 flexural under-read (ν<sub>eff</sub> 0.41)</div></div><span class="v">0.951</span></div>
      <div class="gate"><div><div class="t">K<sub>lattice</sub> / K<sub>continuum</sub> — uniform 30.5</div><div class="d">graded is no worse, and puts every bar on its axis</div></div><span class="v">0.941</span></div>
      <div class="gate"><div><div class="t">Published equibiaxial field</div><div class="d">worse again, as on Aldemir — the uniaxial field stays</div></div><span class="v">0.821</span></div>
      <div class="gate"><div><div class="t">Table 4 “initial stiffness” 35.19 kN/mm</div><div class="d">vs the uncracked transformed cantilever 29.9 — impossible for a top-displacement secant (cf. D73); Aydin's 32.26 also sits above it</div></div><span class="v warn">1.18 × section</span></div>
      <div class="gate"><div><div class="t">Strut life at 25 mm</div><div class="d">orthogonal / diagonal — no G<sub>f</sub> factor needed</div></div><span class="v ok">45.3 / 32.4</span></div>
      <div class="gate"><div><div class="t">V<sub>flex</sub> at nominal f<sub>y</sub>, no hardening, N included</div><div class="d">the prediction on record: the baseline lands below the test</div></div><span class="v">0.82 × test</span></div>
    </div>
  </section>

  <section class="sect">
    <h2>The specimen, as the 2019 paper reports it</h2>
    <div class="scroll"><table>
      <thead><tr><th>quantity</th><th>value</th><th>source</th></tr></thead>
      <tbody>
        <tr><td>peak force</td><td class="hi">163.284 kN</td><td class="dim">Table 4</td></tr>
        <tr><td>initial stiffness</td><td>35.19 kN/mm</td><td class="dim">Table 4 — see gate</td></tr>
        <tr><td>max displacement</td><td>72 mm ≈ 1.97% drift</td><td class="dim">Table 2</td></tr>
        <tr><td>axial load</td><td>378 kN = 0.071 A<sub>g</sub>f<sub>c</sub></td><td class="dim">Table 1</td></tr>
        <tr><td>geometry</td><td>1220 × 3660 × 102 · aspect 3.0</td><td class="dim">Fig. 9(a)</td></tr>
        <tr><td>boundary elements</td><td>8-#3 each end · hoops 4.76 @ 76</td><td class="dim">Fig. 9(a)</td></tr>
        <tr><td>web</td><td>8-#2 vertical · #2 @ 191 horizontal</td><td class="dim">Fig. 9(a)</td></tr>
        <tr><td>f<sub>c</sub> / f<sub>t</sub> / E<sub>c</sub></td><td>42.8 / 2.03 / 31,030 MPa</td><td class="dim">Table 1</td></tr>
        <tr><td>f<sub>y</sub></td><td>414 MPa — nominal Grade 60</td><td class="dim">Table 1</td></tr>
        <tr><td class="dim">Aydin, horizon 1.5</td><td class="dim">169.834 kN · 32.26 kN/mm · 1.040 ×</td><td class="dim">Table 4</td></tr>
        <tr><td class="dim">Aydin, horizon 3.01</td><td class="dim">174.544 kN · 38.38 kN/mm</td><td class="dim">Table 4</td></tr>
      </tbody></table></div>
    <p>Neither primary source is in the repo: every number is second-hand through Aydin (2019). Not printed there: the loading levels, coupon strengths, hardening, rupture strain, failure mode.</p>
  </section>

  <section class="sect">
    <h2>Plan</h2>
    <div class="plan">
      <div class="step"><span class="n">stage 0</span><span class="w">Elastic gates<small>continuum, cantilever, both calibration fields, both grids</small></span><span class="chip ok"><i></i>done</span></div>
      <div class="step"><span class="n">stage 1</span><span class="w">Baseline pushover to 2.5%<small>crushing / solved / perfect — uniform 0.854 ×, graded 0.847 ×; grid-objective to 5% at every drift</small></span><span class="chip ok"><i></i>done</span></div>
      <div class="step"><span class="n">stage 2</span><span class="w">The matrix<small>compression law: linear = crushing on peak (139.9 vs 139.4 kN at f<sub>y</sub> 414); hardening pair b 0.01 / 0.015 — equal 0.857 × peaks, +6–8% at 58–73 mm</small></span><span class="chip ok"><i></i>done</span></div>
      <div class="step"><span class="n">stage 3</span><span class="w">Failure model<small>--steel-rupture × --concrete-residual 0, then b × ε<sub>su</sub>; likely also f<sub>y</sub> and a confined boundary grade</small></span><span class="chip todo">queued</span></div>
      <div class="step"><span class="n">stage 4</span><span class="w">Cyclic, measured inputs<small>coupon f<sub>y</sub> 434/448, kinematic b 0.02, confined boundary f'c 47.6, the test's own 8 levels to ±2.32% · 0.857 ×, 123.7 h (D113). Replaced the b 0.015 / invented-ladder plan; --steel-iso was inert (D112)</small></span><span class="chip ok"><i></i>done</span></div>
      <div class="step"><span class="n">next · A</span><span class="w">Monotonic twin of the cyclic<small>143.5 kN = 0.879 × at 0.58%, 1.026 × the cyclic peak; cycling costs ~2% from 34 mm on; same step-down drift as the nominal runs · 9.2 h</small></span>{TWIN_CHIP}</div>
      <div class="step"><span class="n">next · B</span><span class="w">Confined boundary ductility<small>the source's own confined law (Orakcal &amp; Wallace Table 3, r 1.90) falls at ~1,280 MPa per unit strain past its peak; our boundary grade falls at 1,773, the same as our web. B would set one number, the boundary's strain at residual, 0.0245 → ~0.033. A shows it would change the toe struts' stress at the peak by ~7% at most (p99 strain 0.0076: 39.6 vs 42.3 MPa), and the step-down looks like a corner mechanism rather than material softening, so B targets the wrong thing · not recommended as defined</small></span><span class="chip todo">proposed</span></div>
      <div class="step"><span class="n">C</span><span class="w">Cyclic with the toe fix + isotropic hardening<small>the September cyclic plus hoops to the edge (D115) and iso a1 = a3 = 0.02 now applied (D112 fix); the test's 8 levels to ±2.32%, 122.4 h. Result: 146.9 kN = 0.900 ×, 1.08–1.11 × the September cyclic at matched displacement, on top of the option a push; iso alone adds 2–3.5% from 0.9% drift; 0.88 × the test at 68 mm remains (D117) · iso is our assumption: the source steel is kinematic only</small></span>{run_chip(CYC2)}</div>
      <div class="step"><span class="n">option a</span><span class="w">Hoops tied to the edge (D115)<small>A's model with every hoop leg run out to the edge node line, so the corner cover is tied in at the 76 mm hoop pitch; pushed to 2.32%, ~9.5 h. Result: the release is gone, a flat 142–145 kN plateau to 2.32%, +6–7% over A at 34–68 mm — D114 confirmed (D116)</small></span>{HOOP_CHIP}</div>
      <div class="step"><span class="n">fix</span><span class="w">Smoothed matched-displacement tables<small>D110: feed the comparison the 5 ms series, then rescore every RW2 run · no FE run</small></span><span class="chip todo">proposed</span></div>
    </div>
  </section>

  <section class="sect">
    <h2>Findings so far</h2>
    <div class="find">
      <div class="f alert"><span class="t">C: the toe fix carries over to cycling; isotropic hardening adds only 2–3.5%</span><span class="b">146.9 kN smoothed = 0.900 × the test (September cyclic 0.857 ×), flat from 0.66% to 2.32%. At matched displacement C is 1.08–1.11 × the September run and sits on the option a push (0.98–1.02 ×), so cycling costs nothing measurable once the corner is tied in, and the end-of-protocol rotated struts fall from 260 to 30. Isolated as (C / option a) ÷ (Sep / A), iso a1 = a3 = 0.02 adds 1.02 × at 0.90% and 1.025–1.035 × from 1.37% on. The test still climbs to 163.8 kN at 68 mm, where C is 0.88 ×: about +13% that neither fix supplies.</span></div>
      <div class="f alert"><span class="t">Confirmed: the step-down was the corner cover, and tying it in removes it</span><span class="b">Option a (D115) runs every hoop leg out to the edge node line, which is where the real hoop sits on this grid. A's sudden release at 0.58% disappears: the wall holds 142–145 kN to 2.32% drift instead of dropping to 133. The remaining gap to the test (0.87 × at 68 mm) is at large drift, where the test keeps climbing on steel hardening.</span></div>
      <div class="f alert"><span class="t">The step-down looks like a corner mechanism, not crushing</span><span class="b">A releases in one instant at 21.5 mm (0.58%): the shear drops from about 159 to 68 kN and settles at 133. At its peak snapshot the edge nodes 30–92 mm above the base at the compressed corner had moved 22–29 mm outward, more than the top of the wall. The cyclic shows the same at both toes, and in the nominal b 0.015 run a corner node flipped below the base. With corotTruss, a node whose bracing has cracked can swing on the strut it has left. This may replace D106's reading that the step is the toe passing ε<sub>c0</sub>. Two snapshots per run cannot time it, so it is a hypothesis to check.</span></div>
      <div class="f"><span class="t">Twin pushover: 0.879 ×, and cycling costs about 2%</span><span class="b">Same model as the cyclic, pushed monotonically to 2.32%: 143.5 kN at 0.58% drift against the cyclic's 139.9 at 0.44%. On 5 ms smoothed series the cyclic envelope sits at 0.98 × the push from 34 mm on, and at 0.91 × at 17 mm, because it released earlier. Both plateau at 131–137 kN, so the measured steel (b 0.02) does not lift the plateau.</span></div>
      <div class="f alert"><span class="t">Cyclic with measured inputs: 0.857 ×, no level-to-level loss</span><span class="b">139.9 kN at 0.44% drift over the test's own 8 levels, the same 0.857 × as the best pushovers. Sampled loop tips sit at 124–133 kN from 0.65% out to ±2.32%. Whether cycling cost anything is open until a same-input pushover exists (next · A). The bars are kinematic-only b = 0.02 and no failure switch was on, so the flat top is what this model can do, not a capacity.</span></div>
      <div class="f alert"><span class="t">Peak here is a yield quantity, not a cracking one</span><span class="b">V<sub>flex</sub> at nominal f<sub>y</sub> is 0.82 × the test and the run plateaus at 0.85 ×. The f<sub>y</sub> / b / ε<sub>su</sub> axes will matter on this wall the way the compression law did not on Aldemir.</span></div>
      <div class="f"><span class="t">Grid-objective (D107)</span><span class="b">Graded 25 mm (bars on nodes, 32,423 elements, 33.2 h) against uniform 30.5 (bars snapped, 22,002 elements, 13.3 h): peak 0.992 ×, matched-drift ratio 0.98–1.05 throughout, residual 0.6% vs 0.9%. The graded grid buys exact bar placement at 2.5 × the cost and changes no answer; the matrix can run on the uniform grid.</span></div>
      <div class="f alert"><span class="t">Both grids, final: 0.85 × the test, and the model is stiff-then-weak</span><span class="b">139.4 kN at 0.50% against 163.3 measured; at 0.5% drift the model is 1.09 × the test envelope, at 1.5% it is 0.81 ×. No hardening and a toe that sheds to the bars at 0.6% against a test that keeps gaining to 1.5% on hardening and a confined boundary.</span></div>
      <div class="f alert"><span class="t">Early softening under axial load</span><span class="b">7% off the peak by 0.64% drift. First candidate: the compressed boundary element passes ε<sub>c0</sub> = 0.00276 early under 378 kN on a 102 mm wall, and Concrete02 softens to 0.2 f<sub>c</sub> while the real boundary is confined by hoops at 76 mm. The measured-materials grade (47.6 MPa) makes the boundary stronger but keeps the same softening shape, so it adds strength, not ductility (next · B).</span></div>
      <div class="f"><span class="t">5% soft against the continuum, by construction</span><span class="b">The uniaxial-field balance pins E/(1−ν²); bending reads C<sub>11</sub>(1−ν<sub>eff</sub>²) with the lattice's own ν<sub>eff</sub> = 0.41. Recorded as a property of the method, not fitted — a property Aldemir's squat wall hid.</span></div>
      <div class="f"><span class="t">Bars on nodes without a common divisor (D104)</span><span class="b"><code>--grid rebar</code>: bar axes become grid lines, gaps fill at the target, horizon in index space, strut areas scale with tributary width. Costs 2.4 × the uniform grid per run; buys exact bar placement, not a different answer so far.</span></div>
    </div>
  </section>

  <section class="sect">
    <h2>Placed against the repo</h2>
    <div class="scroll"><table>
      <thead><tr><th>specimen</th><th>aspect</th><th>K / K<sub>cont</sub></th><th>peak / test</th><th>bond</th></tr></thead>
      <tbody>
        <tr><td>SW-NC-FF</td><td>3.00</td><td class="dim">0.93 vs transformed</td><td>1.08 / 1.05 cyclic</td><td class="dim">plain bars — unfair</td></tr>
        <tr><td>WSH3</td><td>2.28</td><td class="dim">0.93 vs transformed</td><td>0.950 cyclic</td><td class="dim">deformed — fair</td></tr>
        <tr><td>Aldemir</td><td>0.75</td><td>0.999</td><td>0.997 push · 0.966 cyclic</td><td class="dim">not reported</td></tr>
        <tr><td class="hi">RW2</td><td>3.00</td><td class="hi">0.951</td><td class="hi">0.900 cyclic (toe fix + iso) · 0.887 push (hoops to edge) · 0.879 push · 0.857 cyclic</td><td class="dim">not reported</td></tr>
      </tbody></table></div>
  </section>

  <footer>Still owed: the D110 smoothed matched-displacement fix in the harness and a rescore (done ad hoc for A vs the cyclic); the master report and advisor page (last built 22 Sep, before the cyclic). Done: D113, the cyclic's run sheet; D117, C scored on smoothed series. Source: <code>examples/thomsen_wallace_wall/</code>, runs under <code>examples/output/thomsen_wallace_wall/study/</code>.</footer>
</div>
<script>
(function(){{
  var R={json.dumps(REF)}, TEST={TEST};
  var PUSH={json.dumps([{ "c": r["color"], "pts": [[s[1], s[2]] for s in r["samples"]] } for r in (uni, gra, LIN, HARD, TWIN, HOOP)])};
  var CYCR={json.dumps([{ "c": CYC["color"], "pts": [[s[1], s[2]] for s in CYC["samples"]] }, { "c": TWIN["color"], "pts": [[s[1], s[2]] for s in TWIN["samples"]] }, { "c": HOOP["color"], "pts": [[s[1], s[2]] for s in HOOP["samples"]] }, { "c": CYC2["color"], "pts": [[s[1], s[2]] for s in CYC2["samples"]] }])}, CYC_LIVE={'true' if CYC['alive'] and not CYC['done'] else 'false'};
  function css(v){{return getComputedStyle(document.documentElement).getPropertyValue(v.slice(4,-1)).trim();}}
  function draw(id,xlim,ylim,runs,o){{ o=o||{{}};
    var c=document.getElementById(id); if(!c) return; var W=c.clientWidth||660,Hh=c.clientHeight||300;
    c.width=W*2; c.height=Hh*2; var g=c.getContext('2d'); g.scale(2,2);
    var ink=css('var(--ink)'),faint=css('var(--faint)'),line=css('var(--line)'),test=css('var(--test)'),ayd=css('var(--aydin)');
    var L=46,Rr=12,T=14,B=32, X=function(x){{return L+(x-xlim[0])/(xlim[1]-xlim[0])*(W-L-Rr)}}, Y=function(y){{return T+(ylim[1]-y)/(ylim[1]-ylim[0])*(Hh-T-B)}};
    g.font='10px IBM Plex Mono, monospace'; g.fillStyle=faint; g.strokeStyle=line; g.lineWidth=1;
    for(var y=ylim[0]; y<=ylim[1]+1e-9; y+=(o.ys||50)){{ g.beginPath(); g.moveTo(L,Y(y)); g.lineTo(W-Rr,Y(y)); g.stroke(); g.fillText(y,4,Y(y)+3); }}
    var xs=(xlim[1]-xlim[0])>1?0.5:0.1; for(var x=Math.ceil(xlim[0]/xs-1e-9)*xs; x<=xlim[1]+1e-9; x+=xs){{ g.beginPath(); g.moveTo(X(x),T); g.lineTo(X(x),Hh-B); g.stroke(); g.fillText(x.toFixed(1)+'%',X(x)-11,Hh-B+14); }}
    g.fillStyle=faint; g.globalAlpha=.55; R.cloud.forEach(function(p){{ if(p[0]>=xlim[0]&&p[0]<=xlim[1]&&p[1]>=ylim[0]&&p[1]<=ylim[1]) g.fillRect(X(p[0])-.7,Y(p[1])-.7,1.4,1.4); }}); g.globalAlpha=1;
    function poly(pts,col,w,dash){{ g.strokeStyle=col; g.lineWidth=w; g.setLineDash(dash||[]); g.beginPath(); var f=true; pts.forEach(function(p){{ if(p[0]<xlim[0]||p[0]>xlim[1]) return; var px=X(p[0]),py=Y(Math.max(ylim[0],Math.min(ylim[1],p[1]))); if(f){{g.moveTo(px,py);f=false;}} else g.lineTo(px,py); }}); g.stroke(); g.setLineDash([]); }}
    if(o.refs){{ poly(R.env,test,1.6,[5,4]); poly(R.aydin,ayd,1.4,[2,3]);
      g.strokeStyle=test; g.lineWidth=1.2; g.setLineDash([1,3]); g.beginPath(); g.moveTo(L,Y(TEST)); g.lineTo(W-Rr,Y(TEST)); g.stroke(); g.setLineDash([]);
      g.fillStyle=test; g.font='10px IBM Plex Mono, monospace'; g.fillText('measured 163.3 kN',W-Rr-104,Y(TEST)-4); }}
    if(o.axes0){{ g.strokeStyle=line; g.lineWidth=1.4; g.beginPath(); g.moveTo(X(0),T); g.lineTo(X(0),Hh-B); g.moveTo(L,Y(0)); g.lineTo(W-Rr,Y(0)); g.stroke(); }}
    runs.forEach(function(r){{ var col=css(r.c); poly(r.pts,col,o.lw||2.2); g.fillStyle=col; var rad=o.dot||3.2; r.pts.forEach(function(p){{ if(p[0]>=xlim[0]&&p[0]<=xlim[1]){{ g.beginPath(); g.arc(X(p[0]),Y(Math.max(ylim[0],Math.min(ylim[1],p[1]))),rad,0,6.3); g.fill(); }} }});
      if(o.last&&r.pts.length){{ var q=r.pts[r.pts.length-1]; g.strokeStyle=col; g.lineWidth=2; g.beginPath(); g.arc(X(q[0]),Y(q[1]),6,0,6.3); g.stroke(); }} }});
    g.fillStyle=ink; g.font='11px IBM Plex Sans, sans-serif'; g.fillText('base shear (kN)  vs  drift (%) = top displacement / 3660 mm', L+6, T+12);
  }}
  function all(){{ draw('cPush',[0,2.1],[0,180],PUSH,{{refs:true,ys:30,dot:2.2}}); draw('cCyc',[-2.5,2.5],[-200,200],CYCR,{{axes0:true,lw:1.6,dot:1.8,last:CYC_LIVE}}); }}
  all(); window.addEventListener('resize',all);
  if(window.matchMedia) window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change',all);
}})();
</script>
'''
(OUT / "rw2_board.html").write_text(html)
print(len(html))

# --- tick summary for tick.py (doc widget + running paragraph); cheap, re-derived from the log each time
S = CYC["samples"]
summ = {"dir": CYC["dir"].name, "n": CYC["n"], "done": CYC["done"], "alive": CYC["alive"],
        "samples": [[s[0], s[1], s[2], s[3]] for s in S], "t0": CYC["t0"].isoformat()}
if S:
    i, d, v, t = S[-1]; w = S[-7:] if len(S) >= 7 else S
    rate = (w[-1][0] - w[0][0]) / max(1, w[-1][3] - w[0][3]) if len(w) > 1 else i / max(1, t)
    summ.update(step=i, pct=i / CYC["n"] * 100, rate=rate, elapsed_h=t / 3600,
                eta=(CYC["t0"] + datetime.timedelta(seconds=t + (CYC["n"] - i) / rate)).isoformat(),
                pos=max(S, key=lambda s: s[2]), neg=min(S, key=lambda s: s[2]),
                reached=max(abs(s[1]) for s in S), last=[d, v],
                tips=[[s[1], s[2], env_at(s[1])] for s in tips(S)])
(OUT / "rw2_tick.json").write_text(json.dumps(summ))
