"""One status tick for the running C cyclic: regenerate the board, print the progress line for the docs.

    uv run python examples/thomsen_wallace_wall/board/tick_c.py [run-dir glob]   # default: C; cyclic B = "2026-11-04_154539_cyclic*"
"""
import datetime
import pathlib
import re
import subprocess
import sys

B = pathlib.Path(__file__).parent
STUDY = B.parents[1] / "output" / "thomsen_wallace_wall" / "study"
RUN = sorted(STUDY.glob(sys.argv[1] if len(sys.argv) > 1 else "2026-10-22_170352_cyclic*"))[-1]
LEVELS = (0.083, 0.202, 0.437, 0.665, 0.900, 1.372, 1.836, 2.322)   # % drift, the test's own
TEST = 163.284
SAMPLE = re.compile(r"step\s+([\d,]+)/([\d,]+)\s+drift\s+([+-][\d.]+)%\s+shear\s+([+-][\d.]+) kN\s+\[\s*(\d+)s\]")

txt = (RUN / "console.log").read_text()
S = [(int(a.replace(",", "")), int(n.replace(",", "")), float(d), float(v), int(t))
     for a, n, d, v, t in SAMPLE.findall(txt)]
subprocess.run([sys.executable, str(B / "make_rw2_board.py")], check=True, capture_output=True)
t0 = datetime.datetime.strptime(RUN.name[:17], "%Y-%m-%d_%H%M%S")
done = (RUN / "report.md").exists()
if not S:
    print("**Progress:** built; no 50k-step sample yet.")
    sys.exit()
i, n, d, v, t = S[-1]
w = S[-7:]
rate = (w[-1][0] - w[0][0]) / max(1, w[-1][4] - w[0][4]) if len(w) > 1 else i / max(1, t)
eta = t0 + datetime.timedelta(seconds=t + (n - i) / rate)
avg = i / max(1, t)                     # the tangent rate swings 76-86 steps/s; the run average is steadier
eta_avg = t0 + datetime.timedelta(seconds=t + (n - i) / avg)
eta_lo, eta_hi = sorted((eta, eta_avg))
# 1 cycle per level (+ then -): a level is done once BOTH tips are reached; samples are 50k steps
# (~0.046% drift) apart, so a tip is matched within that tolerance
top, bot = max(s[2] for s in S), min(s[2] for s in S)
level = 1 + sum(1 for L in LEVELS if top > L - min(0.05, 0.3 * L) and bot < -L + min(0.05, 0.3 * L))
pos = max(S, key=lambda s: s[3])
neg = min(S, key=lambda s: s[3])
line = (f"**Progress:** {i / n * 100:.1f}% · step {i / 1e6:.2f} M of {n / 1e6:.1f} M · {rate:.0f} steps/s now ({avg:.1f} run average) · "
        f"finish ~{eta_lo:%a %d %b %H:%M}–{eta_hi:%H:%M} · now at {d:+.3f}% drift, {v:+.1f} kN (level {min(level, 8)} of 8) · "
        f"largest loop peaks so far {pos[3]:+.1f} kN ({pos[3] / TEST:.3f}×)"
        + (f" and {neg[3]:+.1f} kN ({abs(neg[3]) / TEST:.3f}×)" if neg[3] < 0 else ", no negative half-cycle yet")
        + ", raw samples.")
print(line)
# running vs best-so-far vs experiment, per protocol level (D118 axis) — the same table the board shows
import importlib.util, json
spec = importlib.util.spec_from_file_location("mk", B / "make_rw2_board.py")
try:
    tick = json.loads((B / "out" / "rw2_vsbest.json").read_text())
    print("VSBEST|" + tick["markdown"])
except Exception as e:  # noqa: BLE001
    print("VSBEST|(unavailable: %s)" % e)
print(f"SHORT|step {i / 1e6:.2f} M of {n / 1e6:.1f} M ({i / n * 100:.1f}%), at {d:+.3f}% drift, finish ~{eta_lo:%a %d %b %H:%M}–{eta_hi:%H:%M}"
      + (" | DONE" if done else ""))
