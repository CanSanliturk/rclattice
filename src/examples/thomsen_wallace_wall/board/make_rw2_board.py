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
    "stamp_note": 'NOTHING RUNNING. Bond-slip pushover finished 11 Nov 05:45 (D124): 151.5 kN = 0.928x the test; equal to option B within 2% through the 1.5% level, so perfect bond is NOT why the early levels over-read the test. Its two late releases are hoops slipping at the compressed corner (10.7 mm at the edge node), the D114 corner mechanism reopened by a straight-bar bond law on hoop legs. The next run awaits your go.',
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
CYC2["alive"] = _sp.run(["pgrep", "-f", "--", "--steel-iso 0.02 --hoop-edge --drift"], capture_output=True).returncode == 0

HOOP = {"key": "hoop", "name": "option a · hoops tied to the edge (D115)",
        "sub": "A's exact model plus one change: every hoop leg runs out to the edge node line (+96 steel struts), so the corner cover is tied in at the 76 mm hoop pitch · pushed to 85.0 mm = 2.32%",
        "elements": "4,961 nodes · 22,406 elements", "color": "var(--hoop)", "glob": "2026-10-22_002417_pushover*",
        "why": "What it answers: whether the 0.58% release in A is the corner cover being pushed out (D114). If tying the cover in removes or moves the drop, the drop was a lattice mechanism, not concrete behaviour."}
HOOP["dir"], HOOP["samples"], HOOP["n"] = console(HOOP["glob"])
HOOP["t0"] = datetime.datetime.strptime(HOOP["dir"].name[:17], "%Y-%m-%d_%H%M%S")
HOOP["done"] = (HOOP["dir"] / "report.md").exists()
HOOP["alive"] = _sp.run(["pgrep", "-f", "--", "--top-band 1000 --hoop-edge"], capture_output=True).returncode == 0
OPTB = {"key": "optb", "name": "option B · confined boundary fracture energy (D118)",
        "sub": "option a's exact model (measured inputs, hoops to the edge, top band 1000, uniform 30.5, iso 0) plus one number: the confined boundary grade's compressive fracture energy G<sub>fc</sub> = 195 N/mm instead of the regularizer's 18.75 — the source's confined line (−1,280 MPa per unit strain, Table 3) integrated over its 229 mm LVDT gauge. Through the crack-band rule the boundary struts' crushing strain goes 0.0246 → 0.227 at the same 0.2 f'c floor; peak, E, f'c and the web are untouched · pushed to 85.0 mm = 2.32%",
        "elements": "4,961 nodes · 22,406 elements", "color": "var(--optb)", "glob": "2026-11-03_225852_pushover*",
        "why": "What it answers: D118 traced C's flat plateau to the two corner struts sitting on the 0.2 f'c floor (−32 kN·m) plus P·Δ (+25) absorbing the bars' +49 kN·m. The slope alone was shown inert on the stored snapshot (0.3%); this energy form reaches those struts (0.20 → 0.80 f'c) and is PREDICTED to lift the plateau by ≤ 3%, not the 10% the last level needs. Identical to option a until the toe passes ε<sub>c0</sub>, so the early samples should match option a exactly."}
OPTB["dir"], OPTB["samples"], OPTB["n"] = console(OPTB["glob"])
OPTB["t0"] = datetime.datetime.strptime(OPTB["dir"].name[:17], "%Y-%m-%d_%H%M%S")
OPTB["done"] = (OPTB["dir"] / "report.md").exists()
OPTB["alive"] = _sp.run(["pgrep", "-f", "analysis pushover.*--gfc-be 195"], capture_output=True).returncode == 0
# Gfc BRACKET (D121): option B's exact command with the boundary Gfc at 100 and 300 N/mm, launched 9 Nov 17:36
GFB = []
for _g, _col, _glob in ((100, "var(--g100)", "2026-11-09_173603_pushover*"), (300, "var(--g300)", "2026-11-09_173605_pushover*")):
    _r = {"key": f"gfc{_g}", "name": f"G<sub>fc</sub> {_g} · fracture-energy bracket (D121)",
          "sub": f"option B's exact model with one number changed: the confined boundary grade's compressive fracture energy at {_g} N/mm instead of 195 · pushed to 85.0 mm = 2.32% · launched 9 Nov 17:36, detached, in parallel with its twin",
          "elements": "4,961 nodes · 22,406 elements", "color": _col, "glob": _glob,
          "why": f"What it answers: how much of option B's gain over option a (18.75 N/mm) depends on the derived 195 N/mm. With option a and option B this is one of four points on peak and per-level response against G<sub>fc</sub>."}
    _r["dir"], _r["samples"], _r["n"] = console(_r["glob"])
    _r["t0"] = datetime.datetime.strptime(_r["dir"].name[:17], "%Y-%m-%d_%H%M%S")
    _r["done"] = (_r["dir"] / "report.md").exists()
    _r["alive"] = _sp.run(["pgrep", "-f", f"analysis pushover.*--gfc-be {_g} "], capture_output=True).returncode == 0
    GFB.append(_r)
GF100, GF300 = GFB
# BOND-SLIP (D123): option B's model with MC2010 bond-slip springs on every bar node, launched 10 Nov 10:51
BSLIP = {"key": "bslip", "name": "bond-slip · option B with MC2010 bond-slip springs (D123)",
         "sub": "option B's exact model with one change: every bar node gets its own steel node, coincident with its concrete node and tied to it by a zero-length spring along the bar carrying the fib Model Code 2010 bond-slip law (deformed bars, good bond: 2.5√f'c peak at 1 mm slip), stiff across the bar · pushed to 85.0 mm = 2.32% · launched 10 Nov 10:51, detached",
         "elements": "8,145 nodes · 25,590 elements (3,184 bond springs)", "color": "var(--bslip)", "glob": "2026-11-10_105110_pushover*",
         "why": "What it answers: whether perfect bond is why the model is too stiff and strong early (1.15× the test at 0.75%, 1.08× at 1.0%). The springs pass the limit test: made 1,000× stiffer they reproduce perfect bond to 1.0000, and with the real law the uncracked wall is 0.999× perfect bond. Identical to option B until bars carry real force after cracking."}
BSLIP["dir"], BSLIP["samples"], BSLIP["n"] = console(BSLIP["glob"])
BSLIP["t0"] = datetime.datetime.strptime(BSLIP["dir"].name[:17], "%Y-%m-%d_%H%M%S")
BSLIP["done"] = (BSLIP["dir"] / "report.md").exists()
BSLIP["alive"] = _sp.run(["pgrep", "-f", "--", "--bond mc2010 --progress"], capture_output=True).returncode == 0
CYCB = {"key": "cycb", "name": "cyclic B · C's model + the confined boundary fracture energy (D119)",
        "sub": "C's exact model (measured inputs, hoops to the edge, iso 0.02, top band 1000, uniform 30.5) plus option B's one number: boundary G<sub>fc</sub> = 195 N/mm · the test's own 8 levels to ±2.32%, 1 cycle each · launched 4 Nov 15:45, detached",
        "elements": "4,961 nodes · 22,406 elements", "color": "var(--cycb)", "glob": "2026-11-04_154539_cyclic*",
        "why": "What it answers: whether option B's +3 to +7% over option a survives cycling. C showed cycling costs nothing once the corner is tied in (0.98–1.02× the option-a push); if the toe that now crushes over 29 struts instead of 2 also holds under reversal, the cyclic should sit on the option B push, 0.93–0.94× at the top levels. Identical to C until the toe passes ε<sub>c0</sub> (~0.46%), so the first three levels should match C exactly."}
CYCB["dir"], CYCB["samples"], CYCB["n"] = console(CYCB["glob"])
CYCB["t0"] = datetime.datetime.strptime(CYCB["dir"].name[:17], "%Y-%m-%d_%H%M%S")
CYCB["done"] = (CYCB["dir"] / "report.md").exists()
CYCB["alive"] = _sp.run(["pgrep", "-f", "--", "--hoop-edge --gfc-be 195 --drift"], capture_output=True).returncode == 0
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

# --- running vs best-so-far vs experiment, PER PROTOCOL LEVEL (D118 axis) -----------------------
# label, applied drive (mean of +/- peaks, mm), flexural column (c) +/- mm, test tip +/- kN (envelope
# at column (c)). The model's u is the APPLIED displacement, the record's is the FLEXURAL one, so the
# comparison is made per level, never at matched displacement (D118). Levels 0.1 / 0.25% are below the
# record's resolution and are not scored.
LEVELS_D118 = [("0.5%", 16.00, 9.9, 10.6, 112.1, 96.4), ("0.75%", 24.35, 16.2, 17.1, 126.4, 134.1),
               ("1.0%", 32.95, 23.4, 24.5, 136.6, 139.0), ("1.5%", 50.20, 39.4, 39.8, 147.5, 147.6),
               ("2.0%", 67.20, 54.2, 54.6, 154.9, 153.9), ("2.5%", 85.00, 70.6, 70.5, 163.8, 162.2)]

def level_tips(samples):
    """{level label: [+tip kN, -tip kN]} from the raw 50k-step console samples of a CYCLIC run: each
    sampled reversal is assigned to the nearest protocol level (within the sampling tolerance)."""
    out = {}
    for s_ in tips(samples):
        d_mm = s_[1] * H_MM / 100
        lab, a = min(LEVELS_D118, key=lambda L: abs(abs(d_mm) - L[1]))[:2]
        if abs(abs(d_mm) - a) > 0.08 * a + 1.8:
            continue
        k = 0 if s_[1] > 0 else 1
        cur = out.setdefault(lab, [None, None])
        if cur[k] is None or abs(s_[2]) > abs(cur[k]):
            cur[k] = s_[2]
    return out

def level_push(samples):
    """{level label: [+V kN, None]} for a PUSHOVER run: the sample nearest the level's applied drive."""
    out = {}
    for lab, a, *_ in LEVELS_D118:
        near = [s_ for s_ in samples if abs(s_[1] * H_MM / 100 - a) <= 1.8]
        if near:
            out[lab] = [max(s_[2] for s_ in near), None]
    return out

def vs_best_block(run, best, kind):
    """The RUNNING analysis vs our BEST finished run of the same kind vs the EXPERIMENT, per level."""
    get = level_tips if kind == "cyclic" else level_push
    cur, ref = get(run["samples"]), get(best["samples"])
    fmt = lambda v: "—" if v is None else f"{v:+.1f}"
    mag = lambda pair: None if not pair or all(v is None for v in pair) else sum(abs(v) for v in pair if v is not None) / sum(1 for v in pair if v is not None)
    rows, pts = [], []
    for lab, a, fc_p, fc_m, t_p, t_m in LEVELS_D118:
        c, b = cur.get(lab, [None, None]), ref.get(lab, [None, None])
        tm = (t_p + t_m) / 2 if kind == "cyclic" else t_p
        cm, bm = mag(c), mag(b)
        pts.append((lab, tm, bm, cm))
        rc = f"{cm / bm:.3f}" if cm and bm else "—"; rt = f"{cm / tm:.3f}" if cm else "—"; bt = f"{bm / tm:.3f}" if bm else "—"
        tcell = f"{t_p:.1f} / −{t_m:.1f}" if kind == "cyclic" else f"{t_p:.1f}"
        bcell = f"{fmt(b[0])} / {fmt(b[1])}" if kind == "cyclic" else fmt(b[0])
        ccell = f"{fmt(c[0])} / {fmt(c[1])}" if kind == "cyclic" else fmt(c[0])
        cls = "" if cm else " class='dim'"
        rows.append(f"<tr{cls}><td>{lab}<br><small>{a:.1f} mm applied · {fc_p:.1f} mm flexural</small></td><td>{tcell}</td>"
                    f"<td>{bcell}<br><small>{bt}× test</small></td><td><b>{ccell}</b></td><td>{rc}</td><td>{rt}</td></tr>")
    # inline SVG of the three envelopes vs level (mean of |+| and |-|), theme tokens for colour
    W, Hh, L, T, R, B = 420, 190, 40, 16, 12, 30
    labs = [p[0] for p in pts]; X = lambda i: L + i * (W - L - R) / (len(labs) - 1)
    ymin, ymax = 80, 180; Y = lambda v: T + (ymax - v) / (ymax - ymin) * (Hh - T - B)
    grid = "".join(f"<line x1='{L}' y1='{Y(v):.1f}' x2='{W-R}' y2='{Y(v):.1f}' stroke='currentColor' opacity='.12'/>"
                   f"<text x='{L-4}' y='{Y(v)+3:.1f}' text-anchor='end' font-size='9' fill='currentColor' opacity='.6'>{v}</text>" for v in range(ymin, ymax + 1, 20))
    xl = "".join(f"<text x='{X(i):.1f}' y='{Hh-B+13}' text-anchor='middle' font-size='9' fill='currentColor' opacity='.7'>{lab}</text>" for i, lab in enumerate(labs))
    def series(idx, col, w, dash=""):
        p_ = [(X(i), Y(pt[idx])) for i, pt in enumerate(pts) if pt[idx]]
        if not p_: return ""
        path = " ".join(f"{x:.1f},{y:.1f}" for x, y in p_)
        dots = "".join(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='3' fill='{col}'/>" for x, y in p_)
        return f"<polyline points='{path}' fill='none' stroke='{col}' stroke-width='{w}' {dash}/>{dots}"
    svg = (f"<svg viewBox='0 0 {W} {Hh}' style='width:100%;max-width:560px;display:block'>{grid}{xl}"
           + series(1, "var(--test)", 1.6, "stroke-dasharray='5 4'") + series(2, best["color"], 2) + series(3, run["color"], 2.6)
           + f"<text x='{L+6}' y='{T+10}' font-size='10' fill='currentColor' opacity='.8'>kN at each protocol level (mean of |+| and |−| tips)</text></svg>")
    reached = [p[0] for p in pts if p[3]]
    md_rows = []
    for (lab, a, fc_p, fc_m, t_p, t_m), (_, tm, bm, cm) in zip(LEVELS_D118, pts):
        c, b = cur.get(lab, [None, None]), ref.get(lab, [None, None])
        f2 = lambda v: "—" if v is None else f"{v:+.1f}".replace("-", "−")
        md_rows.append(f"| {lab} | {t_p:.1f} / −{t_m:.1f} | {f2(b[0])} / {f2(b[1])} ({bm/tm:.2f}× test) | {f2(c[0])} / {f2(c[1])} | "
                       f"{(f'{cm/bm:.3f}' if cm and bm else '—')} | {(f'{cm/tm:.3f}' if cm else '—')} |")
    md = ("| level | test + / − (kN) | " + best["name"].split(" · ")[0] + ", best so far + / − | " + run["name"].split(" · ")[0]
          + ", running + / − | running / best | running / test |\n|---|---|---|---|---|---|\n" + "\n".join(md_rows))
    (OUT / "rw2_vsbest.json").write_text(json.dumps({"markdown": md, "reached": reached,
        "levels": {p[0]: {"test": p[1], "best": p[2], "running": p[3]} for p in pts}}))
    verdict = ("No scored level reached yet (the first scored level is 0.5%)." if not reached else
               f"Through the {reached[-1]} level the running run reads " + ", ".join(f"{p[3]/p[2]:.3f}×" for p in pts if p[3] and p[2]) +
               f" the best finished run and " + ", ".join(f"{p[3]/p[1]:.3f}×" for p in pts if p[3]) + " the test.")
    return f'''
    <article class="run" style="--c:{run['color']}">
      <header class="run-h"><div><div class="run-name">running vs our best {kind} so far vs the experiment</div>
        <div class="run-sub">per protocol level (D118): the model at its APPLIED drive, the record read at the FLEXURAL displacement of the same level (Orakcal &amp; Wallace Table 1 col. c). Model values are raw 50k-step console samples for both runs (same sampling, same ringing); the finished run's 5 ms smoothed tips sit 1–3% lower.</div></div></header>
      {svg}
      <div class="legend">
        <span>{sw("dash","var(--test)")}<span><b>experiment</b> — envelope tip at column (c)</span></span>
        <span>{sw("run",best["color"])}<span><b>{best["name"].split(" · ")[0]}</b> — best finished {kind}</span></span>
        <span>{sw("run",run["color"])}<span><b>{run["name"].split(" · ")[0]}</b> — running</span></span>
      </div>
      <div class="scroll"><table><thead><tr><th>level</th><th>test + / − (kN)</th><th>best so far + / −</th><th>running + / −</th><th>running / best</th><th>running / test</th></tr></thead>
      <tbody>{"".join(rows)}</tbody></table></div>
      <p>{verdict} Rows in grey are not reached yet.</p>
    </article>'''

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

def live_loops_block(run, best):
    """The RUNNING run's whole force-deformation record so far, alone: every raw 50k-step sample as loops,
    the best finished run of the same kind faint behind it, the digitized test loops as the grey cloud,
    and a ring on the current position. The comparison chart further down stacks five runs on one
    canvas, where a running run is buried; this one is the running run's own graph."""
    if not run["samples"]:
        return ""
    i, d, v, t = run["samples"][-1]
    return f'''
    <article class="run" style="--c:{run['color']}">
      <header class="run-h"><div><div class="run-name">the running run's loops so far</div>
        <div class="run-sub">every raw 50k-step console sample of {run["name"].split(" · ")[0]} to now ({d:+.3f}% drift, {v:+.1f} kN, ringed), both quadrants, over the best finished cyclic (faint) and the digitized test loops (grey). Raw samples, so tips can ring 1–3% high.</div></div></header>
      <canvas id="cLive" style="height:340px" aria-label="The running cyclic's loops so far over the best finished cyclic and the test loops"></canvas>
      <div class="legend">
        <span>{sw("run",run["color"])}<span><b>{run["name"].split(" · ")[0]}</b> — running, ring = current position</span></span>
        <span>{sw("run",best["color"])}<span><b>{best["name"].split(" · ")[0]}</b> — best finished cyclic, faint</span></span>
        <span>{sw("cloud","var(--faint)")}<span><b>test loops</b> — the digitized Fig. 9(b) cyclic record</span></span>
      </div>
    </article>'''

def running_vs_test_block(runs):
    """RUNNING NOW vs THE EXPERIMENT (user, 2026-11-10): one chart per analysis kind that shows ONLY the
    analyses currently running against the test data — no finished runs, no Aydin. A running pushover is
    drawn as its curve in the positive quadrant; a running cyclic as its loops in both quadrants. Each run
    has its own strong colour and a ring on its current position."""
    push = [r for r in runs if r.get("kind") == "pushover" and r["samples"]]
    cyc = [r for r in runs if r.get("kind") == "cyclic" and r["samples"]]
    if not push and not cyc:
        return ""
    def leg(rs):
        out = []
        for r in rs:
            i, d, v, t = r["samples"][-1]
            out.append(f'<span>{sw("run", r["color"])}<span><b>{r["short"]}</b> — running, {i / r["n"] * 100:.0f}% done; '
                       f'ring = now, {d:+.2f}% drift = {d * H_MM / 100:+.1f} mm, {v:+.1f} kN (raw)</span></span>')
        return "".join(out)
    exp = (f'<span>{sw("cloud","var(--faint)")}<span><b>test loops</b> — Thomsen &amp; Wallace RW2, digitized from Aydin et al. 2019 Fig. 9(b)</span></span>'
           f'<span>{sw("dash","var(--test)")}<span><b>test envelope</b> — the outline of those loops</span></span>'
           f'<span>{sw("fine","var(--test)")}<span><b>163.3 kN</b> — measured peak, Aydin et al. 2019 Table 4</span></span>')
    note = ('Model: raw 50k-step console samples (tips can ring 1–3% high), base shear against the APPLIED top displacement. '
            'Test: plotted on its own FLEXURAL displacement axis (Orakcal &amp; Wallace 2006 Table 1 col. c), so at the same drift the test sits '
            '12–24% further right than an applied-displacement curve would (D118); per-level ratios are in the table below.')
    parts = []
    if push:
        parts.append(f'''
      <h3>running pushover{'s' if len(push) > 1 else ''} vs the test</h3>
      <canvas id="cRunPush" style="height:360px" aria-label="Running pushover analyses against the test envelope and loops, positive quadrant"></canvas>
      <div class="legend">{leg(push)}{exp}</div>''')
    if cyc:
        parts.append(f'''
      <h3>running cyclic analys{'es' if len(cyc) > 1 else 'is'} vs the test</h3>
      <canvas id="cRunCyc" style="height:380px" aria-label="Running cyclic analyses against the test loops, both quadrants"></canvas>
      <div class="legend">{leg(cyc)}{exp}</div>''')
    return f'''
    <article class="run" style="--c:var(--test)">
      <header class="run-h"><div><div class="run-name">Running now vs the experiment</div>
        <div class="run-sub">{note}</div></div></header>{"".join(parts)}
    </article>'''

def run_state(r):
    return "finished" if r["done"] else "running" if r["alive"] else "stopped"

def run_chip(r):
    return {"finished": '<span class="chip ok"><i></i>done</span>', "running": '<span class="chip live"><i></i>running</span>',
            "stopped": '<span class="chip todo">stopped?</span>'}[run_state(r)]

TWIN_STATE, TWIN_CHIP = run_state(TWIN), run_chip(TWIN)
OPTB_STATE, OPTB_CHIP = run_state(OPTB), run_chip(OPTB)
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

OPTB_FIN = {"peak": 153.2, "peak_drift": 2.012, "plateau": (1.887, 2.157), "raw": 165.7, "ring": 1.081, "resid": 0.8, "hours": 33925 / 3600,
            # smoothed (5 ms): option B, option a, test envelope — at matched displacement (record on the flexural axis, D118)
            "cmp": [(17.0, 142.0, 142.0, 126.8), (34.0, 147.3, 142.6, 144.1), (51.0, 151.1, 143.1, 154.9), (68.0, 152.2, 142.3, 163.8), (85.0, 150.5, 144.8, 163.8)],
            # per protocol LEVEL: name, applied mm, flexural mm, test tip, option a, option B
            "levels": [("0.75%", 24.5, 16.2, 126.4, 144.0, 144.8), ("1.0%", 33.1, 23.4, 136.6, 142.7, 147.1), ("1.5%", 50.6, 39.4, 147.5, 142.9, 151.1),
                       ("2.0%", 67.9, 54.2, 154.9, 142.3, 152.1), ("2.5%", 85.0, 70.6, 163.8, 144.8, 150.5)],
            # base-moment split, kN.m: drift, (a: vert, diag, rebar), (B: vert, diag, rebar)
            "moment": [(0.5, (210, 131, 189), (212, 129, 188)), (0.8, (178, 148, 203), (212, 137, 201)), (1.37, (182, 143, 219), (214, 136, 223)),
                       (2.0, (178, 139, 231), (218, 137, 233)), (2.32, (182, 142, 238), (196, 146, 242))]}
if OPTB["done"]:
    OPTB_FIN["fig_comparison"] = "data:image/png;base64," + _b64.b64encode((OPTB["dir"] / "figures" / "comparison.png").read_bytes()).decode()

def optb_finished_block(r, f):
    rows = "".join(f"<tr><td>{u:.0f} mm · {u/36.6:.2f}%</td><td>{b:.1f}</td><td>{a:.1f}</td><td>{t:.1f}</td>"
                   f"<td class='hi'>{b/t:.3f}</td><td>{a/t:.3f}</td><td>{b/a:.3f}</td></tr>" for u, b, a, t in f["cmp"])
    lv = "".join(f"<tr><td>{n}</td><td>{ua:.1f}</td><td>{uc:.1f}</td><td>{t:.1f}</td><td>{a:.1f}</td><td>{b:.1f}</td><td class='hi'>{b/t:.3f}</td><td>{a/t:.3f}</td><td>{b/a:.3f}</td></tr>"
                 for n, ua, uc, t, a, b in f["levels"])
    mo = "".join(f"<tr><td>{d:g}%</td><td>{a[0]}</td><td>{b[0]}</td><td>{a[1]}</td><td>{b[1]}</td><td>{a[2]}</td><td>{b[2]}</td><td>{sum(a)}</td><td>{sum(b)}</td></tr>" for d, a, b in f["moment"])
    return f'''
    <article class="run" style="--c:{r['color']}">
      <header class="run-h">
        <div><div class="run-name">{r['name']}</div><div class="run-sub">{r['sub']} · {r['elements']}</div></div>
        <span class="chip ok"><i></i>finished · {f['hours']:.1f} h</span>
      </header>
      <div class="bar"><div class="fill" style="width:100%"></div></div>
      <dl class="kv">
        <div><dt>peak, 5 ms smoothed</dt><dd>{f['peak']:.1f} kN · <b>{f['peak']/TEST:.3f} × test</b> at {f['peak_drift']:.2f}%</dd></div>
        <div><dt>flat top</dt><dd>{f['plateau'][0]:.2f}% to {f['plateau'][1]:.2f}% within 0.5% · 150.5 kN at the end (2.32%)</dd></div>
        <div><dt>raw maximum</dt><dd>{f['raw']:.1f} kN · {f['ring']:.3f} × — ringing</dd></div>
        <div><dt>residual, ascending p95</dt><dd>{f['resid']:.1f}% of peak</dd></div>
      </dl>
      <p><b>Identical to option a to 0.46% drift, then it keeps climbing where option a went flat.</b> The one change is the confined boundary's compressive fracture energy (195 N/mm instead of 18.75, D118), which through the crack-band rule lets the corner struts carry 0.8 f'c at the strains that put them on the 0.2 f'c floor in option a. <b>The D118 prediction (at most +3%) was wrong by a factor of two:</b> the end-snapshot proxy priced only the struts that had already localized and missed that a toe which holds lets the whole section carry more.</p>
      <h3>per protocol level — the record read on its own axis (D118)</h3>
      <div class="scroll"><table><thead><tr><th>level</th><th>applied mm</th><th>flexural mm</th><th>test tip</th><th>option a</th><th>option B</th><th>B / test</th><th>a / test</th><th>B / a</th></tr></thead><tbody>{lv}</tbody></table></div>
      <h3>smoothed, at matched displacement (model total vs test flexural — the older convention, for continuity)</h3>
      <div class="scroll"><table><thead><tr><th>displacement</th><th>option B</th><th>option a</th><th>test env.</th><th>B / test</th><th>a / test</th><th>B / a</th></tr></thead><tbody>{rows}</tbody></table></div>
      <h3>base moment across the cut, kN·m (a | B)</h3>
      <div class="scroll"><table><thead><tr><th>drift</th><th>verticals a</th><th>B</th><th>diagonals a</th><th>B</th><th>rebar a</th><th>B</th><th>sum a</th><th>B</th></tr></thead><tbody>{mo}</tbody></table></div>
      <p><b>Where the gain comes from.</b> The verticals: option a loses 32 kN·m by 0.8% and never recovers; B holds 212–218 kN·m to 2.0%. The bars gain the same +49 kN·m in both. So the section moment climbs 530 → 589 kN·m in B against 530 → 548 in a, and with P·Δ identical the extra 40 kN·m is 11 kN of shear. At the last level B eases to 150.5 kN as the verticals finally shed to 196 kN·m: the toe is still the lever, and what remains at 2.5% (0.92 ×) is 8%.</p>
      {f'<img src="{f["fig_comparison"]}" alt="option B against the digitized record, its envelope and Aydin" style="border-radius:6px;border:1px solid var(--line)">' if f.get("fig_comparison") else ""}
    </article>'''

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

# cyclic B (D120): scored on the 5 ms smoothed series by memory map (score_cycb.py approach); tips are the
# drive's true reversals, one per protocol level; energy is ∫V du from the upward zero crossing to the next,
# recomputed for C with the SAME definition (so these C numbers are not D117's)
CYCB_FIN = {"peak": 154.8, "peak_drift": 2.3215, "raw": 158.1, "raw_drift": 2.0888, "ring": 1.022,
            "resid_kN": 1.3, "resid_pct": 0.8, "steady_kN": 22.7, "steady_pct": 14.7,
            "hours": 431041 / 3600, "steps": 34131359,
            # level, applied mm, B +tip, B -tip, test +, test -, C +, C -, option B push (+)
            "levels": [("0.5%", 16.0, 140.6, -138.9, 112.1, -96.4, 140.0, -139.2, None),
                       ("0.75%", 24.3, 147.0, -142.8, 126.4, -134.1, 145.6, -144.8, 144.8),
                       ("1.0%", 33.0, 145.2, -145.5, 136.6, -139.0, 145.0, -144.0, 147.1),
                       ("1.5%", 50.2, 149.5, -148.9, 147.5, -147.6, 145.2, -146.0, 151.1),
                       ("2.0%", 67.2, 152.3, -152.2, 154.9, -153.9, 144.6, -145.4, 152.1),
                       ("2.5%", 85.0, 154.0, -151.9, 163.8, -162.2, 146.6, -144.6, 150.5)],
            # level drift %, C J, B J (same definition)
            "energy": [(0.083, 22, 22), (0.202, 151, 147), (0.437, 404, 415), (0.665, 1967, 1877), (0.900, 3755, 3770),
                       (1.372, 9038, 8833), (1.836, 14455, 14066), (2.322, 19502, 19857)],
            # end-of-protocol snapshot, strain viewer: cracked, past eps_c0, rotated > 20 deg, bars yielded
            "damage_end": {"B": (4841, 16, 43, 208), "C": (4834, 16, 30, 251)},
            "damage_peak": (6070, 21, 37, 360)}
if CYCB["done"]:
    CYCB_FIN["fig_comparison"] = "data:image/png;base64," + _b64.b64encode((CYCB["dir"] / "figures" / "comparison.png").read_bytes()).decode()

def cycb_finished_block(r, f):
    lv = "".join(f"<tr><td>{n}</td><td>{ua:.1f}</td><td>{bp:+.1f} / {bn:+.1f}</td><td>{tp:+.1f} / {tn:+.1f}</td>"
                 f"<td class='hi'>{bp/tp:.3f} / {bn/tn:.3f}</td><td>{bp/cp:.3f} / {bn/cn:.3f}</td>"
                 f"<td>{(f'{bp/ob:.3f}' if ob else '<span class=dim>—</span>')}</td></tr>"
                 for n, ua, bp, bn, tp, tn, cp, cn, ob in f["levels"])
    en = "".join(f"<tr><td>±{L:.3f}%</td><td>{b:,}</td><td>{c:,}</td><td>{b/c:.3f}</td></tr>" for L, c, b in f["energy"])
    tc, tb = sum(e[1] for e in f["energy"]), sum(e[2] for e in f["energy"])
    (bc, bcr, bro, by), (cc, ccr, cro, cy) = f["damage_end"]["B"], f["damage_end"]["C"]
    pc, pcr, pro, py = f["damage_peak"]
    return f'''
    <article class="run" style="--c:{r['color']}">
      <header class="run-h">
        <div><div class="run-name">{r['name']}</div><div class="run-sub">{r['sub']} · {r['elements']}</div></div>
        <span class="chip ok"><i></i>finished · {f['hours']:.1f} h</span>
      </header>
      <div class="bar"><div class="fill" style="width:100%"></div></div>
      <dl class="kv">
        <div><dt>peak, 5 ms smoothed</dt><dd>{f['peak']:.1f} kN · <b>{f['peak']/TEST:.3f} × test</b> at {f['peak_drift']:.2f}% — the best RW2 number</dd></div>
        <div><dt>shape</dt><dd>still climbing at the last tip, not a plateau</dd></div>
        <div><dt>raw maximum</dt><dd>{f['raw']:.1f} kN at {f['raw_drift']:.2f}% · {f['ring']:.3f} × the smoothed peak — ringing</dd></div>
        <div><dt>residual, ascending p95</dt><dd>{f['resid_kN']:.1f} kN = {f['resid_pct']:.1f}% of peak — the peak is real</dd></div>
        <div><dt>traced</dt><dd>all 8 levels to ±2.322%, back to −0.000% · converged</dd></div>
        <div><dt>steps · wall clock</dt><dd>{f['steps']:,} · {f['hours']:.1f} h ≈ {f['hours']/24:.2f} d</dd></div>
        <div><dt>vs C · vs option B push</dt><dd>{f['peak']/CYC2_FIN['peak']:.3f} × C's peak · {f['peak']/OPTB_FIN['peak']:.3f} × the push's</dd></div>
        <div><dt>drift capacity</dt><dd>not measured — no failure switch was on</dd></div>
      </dl>
      <h3>per protocol level, smoothed loop tips (record read on its own flexural axis, D118)</h3>
      <div class="scroll"><table><thead><tr><th>level</th><th>applied mm</th><th>B tips + / −</th><th>test + / −</th><th>B / test</th><th>B / C</th><th>B / option B push (+)</th></tr></thead><tbody>{lv}</tbody></table></div>
      <p><b>Option B's gain survives cycling.</b> B equals C to 1% through the 1.0% level, as expected: the boundary fracture energy acts only once the toe is past ε<sub>c0</sub>. From there it opens to +2 to +3% at 1.5% and +5% at 2.0% and 2.5%, on both sides. The cyclic tips sit on the option B push (0.99–1.00 × at 1.5–2.0%) and 2% above it at 2.5%, where iso 0.02 has had the most reversals to act (the push ran with iso 0).</p>
      <p><b>Against the test:</b> 1.06 / 1.05 × at the 1.0% level, 1.01 / 1.01 at 1.5%, 0.98 / 0.99 at 2.0%, 0.94 / 0.94 at 2.5%. C read 0.90 / 0.89 at 2.5%, so the large-drift gap shrinks from 10% to 6%. The 0.5% row is the steep-rise slope artefact of the axis correction, not a strength error.</p>
      <h3>energy dissipated per cycle (∫V du, upward zero crossing to the next; C recomputed the same way)</h3>
      <div class="scroll"><table><thead><tr><th>level</th><th>B, J</th><th>C, J</th><th>B / C</th></tr></thead><tbody>{en}<tr><td class="hi">total</td><td class="hi">{tb:,}</td><td class="hi">{tc:,}</td><td class="hi">{tb/tc:.3f}</td></tr></tbody></table></div>
      <p><b>Stronger, not fuller.</b> Total dissipation is {tb/tc:.3f} × C's: the boundary fracture energy adds resistance at the tips without widening the loops. These C numbers differ from D117's table because the cycle definition differs; only same-definition ratios are quoted.</p>
      <h3>damage (strain viewer, change of length)</h3>
      <div class="scroll"><table><thead><tr><th>snapshot</th><th>cracked</th><th>past ε<sub>c0</sub></th><th>rotated &gt; 20°</th><th>bars yielded</th></tr></thead><tbody>
        <tr><td>B at its peak, +76.5 mm</td><td>{pc:,}</td><td>{pcr}</td><td>{pro}</td><td>{py}</td></tr>
        <tr><td>B at the end</td><td>{bc:,}</td><td>{bcr}</td><td class="hi">{bro}</td><td>{by}</td></tr>
        <tr><td>C at the end</td><td>{cc:,}</td><td>{ccr}</td><td class="hi">{cro}</td><td>{cy}</td></tr></tbody></table></div>
      <p>At the end B and C have the same cracking and crushing. B has fewer yielded bars (208 vs 251), because the toe concrete keeps more of the moment. Rotated struts stay in the tens (43 vs 30), so the corner mechanism does not come back.</p>
      <p><b>Limits.</b> G<sub>fc</sub> 195 N/mm is derived (source line × gauge), not fitted; its sensitivity is unmeasured. Iso 0.02 is our assumption. Steel rupture is off and the concrete residual is 0.2, so the wall cannot fail and there is no capacity. Bar buckling is not modelled.</p>
      {f'<img src="{f["fig_comparison"]}" alt="cyclic B loops over the digitized Fig. 9(b) record, its envelope and Aydin" style="border-radius:6px;border:1px solid var(--line)">' if f.get("fig_comparison") else ""}
    </article>'''

# Gfc BRACKET (D122): 5 ms smoothed, value at each level's applied +peak (option a and option B recomputed the
# same way; option B reproduces D119 to 0.1 kN)
GFB_FIN = {"levels": [("0.75%", 24.5, 126.4, 144.0, 144.7, 144.7, 144.8), ("1.0%", 33.1, 136.6, 142.7, 147.0, 147.1, 147.1),
                      ("1.5%", 50.6, 147.5, 142.9, 151.0, 151.1, 151.1), ("2.0%", 67.9, 154.9, 142.3, 151.9, 152.1, 148.8),
                      ("2.5%", 85.0, 163.8, 144.8, 153.2, 150.5, 150.4)],
           "peaks": [("option a", 18.75, 144.8, 2.322), ("G<sub>fc</sub> 100", 100, 153.5, 2.253), ("option B", 195, 153.2, 2.012), ("G<sub>fc</sub> 300", 300, 151.9, 1.538)],
           "hours": 43881 / 3600, "raw": (169.3, 161.2), "resid": (0.8, 0.9)}

def bracket_finished_block(f):
    lv = "".join(f"<tr><td>{n}</td><td>{ua:.1f}</td><td>{t:.1f}</td><td>{a:.1f}</td><td>{g1:.1f}</td><td>{b:.1f}</td><td>{g3:.1f}</td>"
                 f"<td class='hi'>{g1/b:.3f}</td><td class='hi'>{g3/b:.3f}</td><td>{g1/t:.3f}</td><td>{g3/t:.3f}</td></tr>"
                 for n, ua, t, a, g1, b, g3 in f["levels"])
    pk = "".join(f"<tr><td>{n}</td><td>{g:g}</td><td>{v:.1f}</td><td class='hi'>{v/TEST:.3f}</td><td>{d:.2f}%</td></tr>" for n, g, v, d in f["peaks"])
    return f'''
    <article class="run" style="--c:var(--g100)">
      <header class="run-h">
        <div><div class="run-name">G<sub>fc</sub> bracket · 100 and 300 N/mm (D122)</div><div class="run-sub">option B's exact model with the confined boundary's compressive fracture energy at 100 and 300 N/mm instead of 195 · two pushovers to 2.32%, launched 9 Nov 17:36, detached, in parallel · 4,961 nodes · 22,406 elements</div></div>
        <span class="chip ok"><i></i>finished · {f['hours']:.1f} h</span>
      </header>
      <div class="bar"><div class="fill" style="width:100%"></div></div>
      <h3>peak, 5 ms smoothed, against G<sub>fc</sub></h3>
      <div class="scroll"><table><thead><tr><th>run</th><th>G<sub>fc</sub>, N/mm</th><th>peak, kN</th><th>/ test</th><th>at drift</th></tr></thead><tbody>{pk}</tbody></table></div>
      <h3>per protocol level, 5 ms smoothed (record on its flexural axis, D118)</h3>
      <div class="scroll"><table><thead><tr><th>level</th><th>applied mm</th><th>test</th><th>18.75 (a)</th><th>100</th><th>195 (B)</th><th>300</th><th>100 / B</th><th>300 / B</th><th>100 / test</th><th>300 / test</th></tr></thead><tbody>{lv}</tbody></table></div>
      <p><b>The gain saturates by 100 N/mm.</b> Going from 18.75 to 100 N/mm gives the whole of option B's lift over option a (+3 to +7% from the 1.0% level on). From 100 to 300 N/mm every level moves by at most 2.2% and in no consistent direction: 300 N/mm is 2.2% below option B at 2.0%, and 100 N/mm is 1.8% above it at 2.5%. Peaks are 0.940 / 0.938 / 0.930 × the test at 100 / 195 / 300. So the 0.938 × result does not rest on the derived 195 N/mm: any value from 100 to 300 gives the same answer within run-to-run scatter.</p>
      <p>Raw maxima {f['raw'][0]:.1f} / {f['raw'][1]:.1f} kN are ringing; ascending-branch residuals {f['resid'][0]:.1f}% / {f['resid'][1]:.1f}% of peak. Both converged to 2.32%. No failure switch, so no capacity.</p>
    </article>'''

# BOND-SLIP pushover (D124): 5 ms smoothed (each run's own window), max inside level +-1.8 mm of the applied
# displacement (2.5%: 83.2 mm to the end at 85.0)
BSLIP_FIN = {"levels": [("0.5%", 16.0, 112.1, 142.8, 140.2), ("0.75%", 24.35, 126.4, 145.6, 146.9),
                        ("1.0%", 32.95, 136.6, 147.8, 148.4), ("1.5%", 50.2, 147.5, 151.4, 151.2),
                        ("2.0%", 67.2, 154.9, 152.5, 142.8), ("2.5%", 85.0, 163.8, 150.5, 144.5)],
             "peak": 151.5, "peak_drift": 1.317, "hours": 67986 / 3600, "raw": 169.9, "resid": 1.1}

def bslip_finished_block(f):
    lv = "".join(f"<tr><td>{n}</td><td>{ua:.2f}</td><td>{t:.1f}</td><td>{b:.1f}</td><td>{s:.1f}</td>"
                 f"<td class='hi'>{s/b:.3f}</td><td>{b/t:.2f}</td><td>{s/t:.2f}</td></tr>"
                 for n, ua, t, b, s in f["levels"])
    return f'''
    <article class="run" style="--c:var(--bslip)">
      <header class="run-h">
        <div><div class="run-name">bond-slip pushover · option B with MC2010 bond-slip springs (D123/D124)</div><div class="run-sub">option B's exact model, every bar node tied to its concrete node by a zero-length spring along the bar carrying the fib Model Code 2010 bond-slip law · pushover to 2.32%, launched 10 Nov 10:51, detached · 8,145 nodes · 25,590 elements (3,184 springs)</div></div>
        <span class="chip ok"><i></i>finished · {f['hours']:.1f} h</span>
      </header>
      <div class="bar"><div class="fill" style="width:100%"></div></div>
      <div class="tiles">
        <div class="tile"><span class="k">peak, 5 ms smoothed</span><span class="v">{f['peak']/TEST:.3f} ×</span><span class="s">{f['peak']:.1f} kN at {f['peak_drift']:.2f}% · option B 0.938 × at 2.01%</span></div>
        <div class="tile"><span class="k">through the 1.5% level</span><span class="v">0.98–1.01 × B</span><span class="s">bond slip along the height leaves the early response unchanged</span></div>
        <div class="tile"><span class="k">largest slip, vertical bars</span><span class="v">0.26 mm</span><span class="s">none near the 1 mm peak-bond slip</span></div>
        <div class="tile"><span class="k">largest slip, hoops</span><span class="v">10.7 mm</span><span class="s">at the compressed corner edge node (1220, 30.5); 5 hoop springs past 1 mm</span></div>
      </div>
      <h3>per protocol level, 5 ms smoothed (record on its flexural axis, D118)</h3>
      <div class="scroll"><table><thead><tr><th>level</th><th>applied mm</th><th>test</th><th>option B</th><th>bond-slip</th><th>bond-slip / B</th><th>B / test</th><th>bond-slip / test</th></tr></thead><tbody>{lv}</tbody></table></div>
      <p><b>Perfect bond is not why the early levels over-read the test.</b> Through the 1.5% level the bond-slip wall equals option B within 2%, and its ratio to the test stays 1.25 / 1.16 / 1.09 / 1.03 × at 0.5 / 0.75 / 1.0 / 1.5%. The vertical bars never slip more than 0.26 mm.</p>
      <p><b>Two releases, both at the compressed corner.</b> 151.5 → 123.1 kN between 48.2 and 53.3 mm, then a plateau creeping from 136 to 144 kN; and 144.5 → 134.0 kN at 83.6–83.8 mm. Across the first, the vertical struts lose 48.5 kN·m of base moment. Every large slip is a hoop leg at x = 1037–1220 mm, y = 30–183 mm, the largest at the edge node that the hoop-to-edge fix (D115) ties in, and the 8 struts that crush between snapshots all lie there. So the springs reopened the corner mechanism of D114. A straight-bar pull-out law on hoop legs is a modelling artefact: real hoops are anchored by their bends and hooks.</p>
      <p>Raw maximum {f['raw']:.1f} kN is ringing; ascending-branch residual {f['resid']:.1f}% of peak. Converged to 2.32%. Slip into the foundation is not modelled. No failure switch, so no capacity.</p>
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

# every analysis the board knows, tagged with its kind and a short legend name; RUNNING = alive and not done
for _r, _k, _short in ((BSLIP, "pushover", "bond-slip pushover"), (GF100, "pushover", "Gfc 100 pushover"),
                       (GF300, "pushover", "Gfc 300 pushover"), (OPTB, "pushover", "option B pushover"),
                       (HOOP, "pushover", "option a pushover"), (TWIN, "pushover", "pushover twin"),
                       (CYCB, "cyclic", "cyclic B"), (CYC2, "cyclic", "cyclic C"), (CYC, "cyclic", "September cyclic")):
    _r["kind"], _r["short"] = _k, _short
RUNNING = [r for r in (BSLIP, GF100, GF300, OPTB, HOOP, TWIN, CYCB, CYC2, CYC) if r["alive"] and not r["done"]]

CLOUD_LEG = f'<span>{sw("cloud","var(--faint)")}<span><b>test loops</b> — the digitized Fig. 9(b) cyclic record, grey background</span></span>'
LEGEND_PUSH = (
    '<div class="legend">'
    + f'<span>{sw("run","var(--bslip)")}<span><b>bond-slip</b> · option B + MC2010 springs · {run_state(BSLIP)}</span></span>'
    + f'<span>{sw("run","var(--g100)")}<span><b>G<sub>fc</sub> 100</b> · option B at 100 N/mm · {run_state(GF100)}</span></span>'
    + f'<span>{sw("run","var(--g300)")}<span><b>G<sub>fc</sub> 300</b> · option B at 300 N/mm · {run_state(GF300)}</span></span>'
    + f'<span>{sw("run","var(--optb)")}<span><b>option B</b> · option a + boundary G<sub>fc</sub> 195 N/mm · {OPTB_STATE}</span></span>'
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
    + f'<span>{sw("run","var(--cycb)")}<span><b>cyclic B</b> — C + boundary G<sub>fc</sub> 195, {'finished 9 Nov' if CYCB['done'] else run_state(CYCB)}, raw 50k-step console samples</span></span>'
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
  --run:#B27A19; --run-soft:#B27A191C; --cyc:#0E7490; --b15:#B8457A; --hoop:#7C3AED; --c2:#C026D3; --optb:#B45309; --cycb:#15803D; --g100:#0F766E; --g300:#9F1239; --bslip:#1D4ED8; --ok:#1F6E4A; --ok-soft:#1F6E4A18; --warn:#A63D2F;
  --display:"Archivo",-apple-system,BlinkMacSystemFont,sans-serif; --sans:"IBM Plex Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace;
}}
@media (prefers-color-scheme:dark){{ :root:not([data-theme="light"]){{
  --ground:#101418; --surface:#181E24; --sunken:#1F262E; --ink:#E6EAEE; --muted:#98A2AD; --faint:#6C7681;
  --line:#2A333C; --line-strong:#3D4854; --test:#D9705C; --test-soft:#D9705C22; --gra:#6FA8D6; --uni:#63B58E; --aydin:#B0A3D6;
  --run:#D6A64A; --run-soft:#D6A64A22; --ok:#5DB58A; --ok-soft:#5DB58A1E; --warn:#D9705C; --cyc:#4FB3CC; --b15:#E08AB0; --hoop:#A78BFA; --c2:#E879F9; --optb:#F59E0B; --cycb:#4ADE80; --g100:#2DD4BF; --g300:#FB7185; --bslip:#60A5FA; }} }}
:root[data-theme="dark"]{{
  --ground:#101418; --surface:#181E24; --sunken:#1F262E; --ink:#E6EAEE; --muted:#98A2AD; --faint:#6C7681;
  --line:#2A333C; --line-strong:#3D4854; --test:#D9705C; --test-soft:#D9705C22; --gra:#6FA8D6; --uni:#63B58E; --aydin:#B0A3D6;
  --run:#D6A64A; --run-soft:#D6A64A22; --ok:#5DB58A; --ok-soft:#5DB58A1E; --warn:#D9705C; --cyc:#4FB3CC; --b15:#E08AB0; --hoop:#A78BFA; --c2:#E879F9; --optb:#F59E0B; --cycb:#4ADE80; --g100:#2DD4BF; --g300:#FB7185; --bslip:#60A5FA; }}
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
    {running_vs_test_block(RUNNING)}
    {cyc_block(CYCB) if not CYCB["done"] else ''}
    {vs_best_block(CYCB, CYC2, "cyclic") if not CYCB["done"] else ''}
    {cyc_block(CYC2) if not CYC2["done"] else ''}
    {cyc_block(CYC) if CYC["alive"] and not CYC["done"] else ''}
    {''.join(twin_block(r) for r in (OPTB, HOOP, TWIN) if not r['done'])}
    {twin_block(BSLIP) + vs_best_block(BSLIP, OPTB, 'pushover') if not BSLIP['done'] else ''}
    {''.join(twin_block(r) + vs_best_block(r, OPTB, 'pushover') for r in GFB if not r['done'])}
    {'' if not all(r['done'] for r in (CYCB, OPTB, HOOP, TWIN, CYC2, GF100, GF300, BSLIP)) else '<div class="gates"><div class="gate"><div><div class="t">Nothing is running</div><div class="d">bond-slip pushover finished 11 Nov 05:45 · the next run awaits your go</div></div><span class="chip todo">idle</span></div></div>'}
    <div class="tiles">
      <div class="tile"><span class="k">bond-slip pushover · finished 11 Nov</span><span class="v">{BSLIP_FIN['peak']/TEST:.3f} ×</span><span class="s">{BSLIP_FIN['peak']:.1f} kN · equal to option B within 2% through the 1.5% level, so perfect bond is not the early over-read · late releases are hoops slipping at the compressed corner (D124)</span></div>
      <div class="tile"><span class="k">G<sub>fc</sub> bracket · finished 10 Nov</span><span class="v">0.930–0.940 ×</span><span class="s">peak at 100 / 195 / 300 N/mm: 153.5 / 153.2 / 151.9 kN · every level within 2.2% of option B · the gain saturates by 100 N/mm (D122)</span></div>
      <div class="tile"><span class="k">cyclic B · finished 9 Nov</span><span class="v">{CYCB_FIN['peak']/TEST:.3f} ×</span><span class="s">{CYCB_FIN['peak']:.1f} kN at 2.32% · C + boundary G<sub>fc</sub> 195 · per level 1.06 / 1.01 / 0.98 / 0.94 at 1.0 / 1.5 / 2.0 / 2.5% (C: 1.06 / 0.98 / 0.93 / 0.90)</span></div>
      <div class="tile"><span class="k">option B · finished 4 Nov</span><span class="v">{OPTB_FIN['peak']/TEST:.3f} ×</span><span class="s">{OPTB_FIN['peak']:.1f} kN at 2.0% · boundary G<sub>fc</sub> 195 · per level 1.08 / 1.02 / 0.98 / 0.92 at 1.0 / 1.5 / 2.0 / 2.5% (option a: 0.887 ×)</span></div>
      <div class="tile"><span class="k">C · cyclic · finished 27 Oct</span><span class="v">{CYC2_FIN['peak']/TEST:.3f} ×</span><span class="s">{CYC2_FIN['peak']:.1f} kN, flat 0.66–2.32% · toe fix + iso 0.02 (Sep cyclic: {CYC_FIN['peak']/TEST:.3f} ×)</span></div>
      <div class="tile"><span class="k">C per protocol level (D118)</span><span class="v">0.90 ×</span><span class="s">at the 2.5% level · 0.93 at 2.0% · 0.98 at 1.5% · 1.06 at 1.0% — record read at the flexural displacement, Table 1 col. c</span></div>
      <div class="tile"><span class="k">option a · finished 22 Oct</span><span class="v">0.887 ×</span><span class="s">flat 142–145 kN to 2.32% · no release (A: 0.879 ×, then 133)</span></div>
      <div class="tile test"><span class="k">measured · Aydin</span><span class="v">163.3</span><span class="s">kN, Table 4 · Aydin's own lattice 1.040 ×</span></div>
    </div>
  </section>

  <section class="sect">
    <h2>Pushover comparison</h2>
    <canvas id="cPush" style="height:320px" aria-label="Finished pushovers against the test envelope, Aydin 2019 and the measured peak, positive quadrant"></canvas>
    {LEGEND_PUSH}
    <div class="f alert"><span class="t">Axis correction (D118, 3 Nov)</span><span class="b">The digitized record spans ±71 mm: it is plotted on the wall's FLEXURAL displacement (Orakcal &amp; Wallace Table 1 col. c, 70.6 mm at the 2.5% level), while the protocol levels and every model curve here are the APPLIED displacement (col. a, 86.2 mm at that level). Every "at matched displacement" ratio on this board reads the model at a total displacement against the test at a flexural one 12–24% smaller. The like-for-like read is per protocol level, the source's own convention: C is 1.25 / 1.44 × at the 0.5% level (steep rise, slope artefact), 1.15 / 1.08 at 0.75%, 1.06 / 1.04 at 1.0%, 0.98 / 0.99 at 1.5%, 0.93 / 0.95 at 2.0%, 0.90 / 0.89 at 2.5% (+ / −). Peak-vs-peak 0.900 × is unchanged.</span></div>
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
    {bslip_finished_block(BSLIP_FIN) if BSLIP['done'] else ''}
    {bracket_finished_block(GFB_FIN) if all(r['done'] for r in GFB) else ''}
    {cycb_finished_block(CYCB, CYCB_FIN) if CYCB['done'] else ''}
    {optb_finished_block(OPTB, OPTB_FIN) if OPTB['done'] else ''}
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
      <div class="step"><span class="n">option B</span><span class="w">Confined boundary fracture energy (D118)<small>REDEFINED 3 Nov: the slope form (0.0245 → 0.033 at residual) was shown inert on option a's end snapshot — one strut of 1,995 sits in the window a slope changes, the two corner struts carrying the toe's −32 kN·m are at strains of 0.06, on the floor under both laws. Instead the boundary grade gets its own compressive fracture energy through the crack-band regularizer: --gfc-be 195 N/mm (the source's −1,280 line over its 229 mm gauge), crushing strain 0.0246 → 0.227, same 0.2 f'c floor. Predicted ≤ 3% on the plateau. RESULT (4 Nov, 9.4 h): 153.2 kN = 0.938 ×, +3 to +7% over option a from 1.0% on, the verticals hold their moment to 2.0% — prediction wrong by 2× (D119)</small></span>{OPTB_CHIP}</div>
      <div class="step"><span class="n">bracket</span><span class="w">Boundary G<sub>fc</sub> bracket (D121)<small>option B at 100 and 300 N/mm, two pushovers to 2.32%, 12.2 h. Result: peaks 0.940 / 0.930 × against option B's 0.938 ×, every level within 2.2%: the gain saturates by 100 N/mm and does not rest on the derived 195 (D122)</small></span>{run_chip(GF100)}</div>
      <div class="step"><span class="n">bond</span><span class="w">Perfect-bond test (D121/D123)<small>the old ring bond elements are 1.78× stiffer, so they could not test it (D121). Replaced by coincident zero-length springs with the MC2010 bond-slip law: limit test passed (1.0000), real law 0.999× elastically. Pushover to 2.32% finished 11 Nov: equal to option B within 2% through 1.5%, so perfect bond is not the early over-read; late releases are hoops slipping at the compressed corner (D124)</small></span>{run_chip(BSLIP)}</div>
      <div class="step"><span class="n">cyclic B</span><span class="w">Cyclic twin of option B<small>C's model plus --gfc-be 195: does the +3 to +7% hold under the test's own reversals? Launched 4 Nov 15:45 at 2.32%, 119.7 h. Result: 154.8 kN = 0.948 ×; equal to C through 1.0%, then +3% at 1.5% and +5% at 2.0–2.5%; on the option B push; per level 1.06 / 1.01 / 0.98 / 0.94 at 1.0 / 1.5 / 2.0 / 2.5%; dissipation 0.994 × C (D120)</small></span>{run_chip(CYCB)}</div>
      <div class="step"><span class="n">C</span><span class="w">Cyclic with the toe fix + isotropic hardening<small>the September cyclic plus hoops to the edge (D115) and iso a1 = a3 = 0.02 now applied (D112 fix); the test's 8 levels to ±2.32%, 122.4 h. Result: 146.9 kN = 0.900 ×, 1.08–1.11 × the September cyclic at matched displacement, on top of the option a push; iso alone adds 2–3.5% from 0.9% drift; 0.88 × the test at 68 mm remains (D117) · iso is our assumption: the source steel is kinematic only</small></span>{run_chip(CYC2)}</div>
      <div class="step"><span class="n">option a</span><span class="w">Hoops tied to the edge (D115)<small>A's model with every hoop leg run out to the edge node line, so the corner cover is tied in at the 76 mm hoop pitch; pushed to 2.32%, ~9.5 h. Result: the release is gone, a flat 142–145 kN plateau to 2.32%, +6–7% over A at 34–68 mm — D114 confirmed (D116)</small></span>{HOOP_CHIP}</div>
      <div class="step"><span class="n">fix</span><span class="w">Smoothed matched-displacement tables<small>D110: feed the comparison the 5 ms series, then rescore every RW2 run · no FE run</small></span><span class="chip todo">proposed</span></div>
    </div>
  </section>

  <section class="sect">
    <h2>Findings so far</h2>
    <div class="find">
      <div class="f alert"><span class="t">Option B: the confined toe's fracture energy lifts RW2 to 0.938 ×, and the prediction was wrong by two</span><span class="b">153.2 kN smoothed at 2.0% drift, converged to 2.32% in 9.4 h, ascending residual 0.8%. Identical to option a to 0.46%, then +3.0 / +5.8 / +6.9 / +4.0% at the 1.0 / 1.5 / 2.0 / 2.5% protocol levels. The verticals keep 212–218 kN·m of base moment to 2.0% where option a dropped to 178 by 0.8%; the bars gain the same +49 kN·m in both runs. Per level against the test on its own axis: 1.08 / 1.02 / 0.98 / 0.92 ×. D118 predicted at most +3% from the end snapshot, which priced only the struts already on the floor; a toe that holds lets the section carry more than the proxy could see. The last level still eases (150.5 kN, verticals down to 196), so 8% remains at 2.5%, and the Gfc value is the source's confined line over its gauge, not a fit.</span></div>
      <div class="f alert"><span class="t">D118: the plateau is flat because the toe and P·Δ absorb the hardening; and the test record is on the flexural axis</span><span class="b">The bars harden exactly as the law says (1.22 f<sub>y</sub> at 2.6% strain at 2.32% drift, the real coupon's value). Option a's base-moment split: rebar +49 kN·m from 0.5% to 2.32%, concrete verticals −32 by 0.8% (two corner struts at strains of 0.06 on the 0.2 f'c floor; only 10 of 1,995 boundary struts pass ε<sub>c0</sub>), P·Δ +25 (M = V·H + 378·Δ holds to 0.3 kN·m). Net zero, hence 142–147 kN flat. Over the test's 229 mm gauge the model's toe strain is −0.012 to −0.016, what Fig. 11 measured — the strain is right, it localizes into one strut column. Against the source: the confined slope (−1,280 vs our −1,773) is inert at these strains; steel matches the coupon; whether the actuator force contains P·Δ (jacks reacting through floor rods) is worth ≤ 4.3% at 68 mm and is unresolved; and the record's x-axis is Table 1 col. c, the flexural displacement — so per level C is 0.93 × at 2.0% and 0.90 × at 2.5%, not 0.88 at "68 mm".</span></div>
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
        <tr><td class="hi">RW2</td><td>3.00</td><td class="hi">0.951</td><td class="hi">0.938 push (option B, boundary G<sub>fc</sub>; 0.92 / 0.98 / 1.02 at the 2.5 / 2.0 / 1.5% levels) · 0.900 cyclic (toe fix + iso) · 0.887 push (hoops to edge) · 0.879 push · 0.857 cyclic</td><td class="dim">not reported</td></tr>
      </tbody></table></div>
  </section>

  <footer>Still owed: the D110 smoothed matched-displacement fix in the harness and a rescore (done ad hoc for A vs the cyclic); the master report and advisor page (last built 22 Sep, before the cyclic). Done: D113, the cyclic's run sheet; D117, C scored on smoothed series; D118, the plateau mechanism + the flexural-axis correction + option B redefined (273513f); D119, option B scored. Source: <code>examples/thomsen_wallace_wall/</code>, runs under <code>examples/output/thomsen_wallace_wall/study/</code>.</footer>
</div>
<script>
(function(){{
  var R={json.dumps(REF)}, TEST={TEST};
  var PUSH={json.dumps([{ "c": r["color"], "pts": [[s[1], s[2]] for s in r["samples"]] } for r in (uni, gra, LIN, HARD, TWIN, HOOP, OPTB, GF100, GF300, BSLIP)])};
  var CYCR={json.dumps([{ "c": CYC["color"], "pts": [[s[1], s[2]] for s in CYC["samples"]] }, { "c": TWIN["color"], "pts": [[s[1], s[2]] for s in TWIN["samples"]] }, { "c": HOOP["color"], "pts": [[s[1], s[2]] for s in HOOP["samples"]] }, { "c": CYC2["color"], "pts": [[s[1], s[2]] for s in CYC2["samples"]] }, { "c": CYCB["color"], "pts": [[s[1], s[2]] for s in CYCB["samples"]], "live": CYCB["alive"] and not CYCB["done"] }])};
  var LIVE={json.dumps([{ "c": CYC2["color"], "pts": [[s[1], s[2]] for s in CYC2["samples"]], "a": 0.32 }, { "c": CYCB["color"], "pts": [[s[1], s[2]] for s in CYCB["samples"]], "live": CYCB["alive"] and not CYCB["done"] }])};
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
    if(o.refs){{ poly(R.env.filter(function(p){{return p[0]>0}}),test,1.6,[5,4]); poly(R.env.filter(function(p){{return p[0]<0}}),test,1.6,[5,4]); if(!o.noAydin) poly(R.aydin,ayd,1.4,[2,3]);
      g.strokeStyle=test; g.lineWidth=1.2; g.setLineDash([1,3]); g.beginPath(); g.moveTo(L,Y(TEST)); g.lineTo(W-Rr,Y(TEST)); g.stroke(); g.setLineDash([]);
      if(ylim[0]<0){{ g.strokeStyle=test; g.setLineDash([1,3]); g.beginPath(); g.moveTo(L,Y(-TEST)); g.lineTo(W-Rr,Y(-TEST)); g.stroke(); g.setLineDash([]); }}
      g.fillStyle=test; g.font='10px IBM Plex Mono, monospace'; g.fillText('measured 163.3 kN',W-Rr-104,Y(TEST)-4); }}
    if(o.axes0){{ g.strokeStyle=line; g.lineWidth=1.4; g.beginPath(); g.moveTo(X(0),T); g.lineTo(X(0),Hh-B); g.moveTo(L,Y(0)); g.lineTo(W-Rr,Y(0)); g.stroke(); }}
    runs.forEach(function(r){{ var col=css(r.c); g.globalAlpha=r.a||1; poly(r.pts,col,r.w||o.lw||2.2); g.fillStyle=col; var rad=r.d||o.dot||3.2; r.pts.forEach(function(p){{ if(p[0]>=xlim[0]&&p[0]<=xlim[1]){{ g.beginPath(); g.arc(X(p[0]),Y(Math.max(ylim[0],Math.min(ylim[1],p[1]))),rad,0,6.3); g.fill(); }} }}); g.globalAlpha=1;
      if(r.live&&r.pts.length){{ var q=r.pts[r.pts.length-1]; g.strokeStyle=col; g.lineWidth=2.4; g.beginPath(); g.arc(X(q[0]),Y(q[1]),7,0,6.3); g.stroke(); }} }});
    g.fillStyle=ink; g.font='11px IBM Plex Sans, sans-serif'; g.fillText('base shear (kN)  vs  drift (%) = top displacement / 3660 mm', L+6, T+12);
  }}
  var RUNP={json.dumps([{"c": r["color"], "pts": [[0.0, 0.0]] + [[x[1], x[2]] for x in r["samples"]], "live": True, "w": 2.8, "d": 2.6} for r in RUNNING if r["kind"] == "pushover"])};
  var RUNC={json.dumps([{"c": r["color"], "pts": [[0.0, 0.0]] + [[x[1], x[2]] for x in r["samples"]], "live": True, "w": 2.2, "d": 2.2} for r in RUNNING if r["kind"] == "cyclic"])};
  function all(){{ draw('cPush',[0,2.1],[0,180],PUSH,{{refs:true,ys:30,dot:2.2}}); draw('cCyc',[-2.5,2.5],[-200,200],CYCR,{{axes0:true,lw:1.6,dot:1.8}}); draw('cLive',[-2.5,2.5],[-200,200],LIVE,{{axes0:true,lw:2.2,dot:2.4}}); draw('cRunPush',[0,2.4],[0,180],RUNP,{{refs:true,noAydin:true,ys:30}}); draw('cRunCyc',[-2.5,2.5],[-200,200],RUNC,{{refs:true,noAydin:true,axes0:true}}); }}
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
