# Next steps — as of 2026-12-08

Written after the 24 Nov advisor meeting items were worked through (D125-D134). The older SW-NC-FF
list from August follows below, unchanged.

## Stopped

- [x] **WSH3 full protocol with P-delta (tendon basis, D129)** — STOPPED 8 Dec at 42% (after the
      1.35% level), see D136. Equals the August 1.02% run within 3%; peak 0.90x the test; strength
      falls every level from 0.68%. Scores: `runs/2026-11-29_cyclic_full_gf2_lean/scores_from_console.json`
      (`src/examples/katrin_wall/score_console.py`). No data.json (the runner saves only at the end).
- [ ] Turn Mac sleep back on: `sudo pmset -a disablesleep 0` (set 8 Dec for this run).
- [ ] Candidate next WSH3 step (not started): RW2's corner/boundary fixes (D115/D119) on a pushover.
- [ ] Runner gap: `cyclic.py` keeps the history in memory and writes it only at the end; a stopped run
      loses it. Periodic or on-signal saving would have kept the LVDT/curvature data here.

## 2 Dec advisor items (meetings.md)

- [x] **SW-NC-FF LVDT strain profile, model vs test (D137).** Paper Fig. 15d digitized
      (`src/examples/wall/digitize_fig15.py` -> `wall/data/swncff_fig15d.npz`) and the 26 Nov 4%
      run's saved gauge sampled at the six LVDT points (`wall/lvdt_profile.py`, no new analysis).
      Figure: `src/examples/output/wall/runs/2026-11-26_cyclic_4pct_lean/wall_lvdt_profile_vs_test.png`.
- [ ] Fig. 15c (compressive strain up the boundary) and Fig. 16 (rotation up the height): need the
      boundary LVDT chain recorded, i.e. a NEW run. Ride along with the next SW-NC-FF run.
- [ ] SW-NC-FF with concrete E, linear compression, no tensile strength, rebar continuous.
- [ ] Shake-table test (recent publication) instead of quasi-static cyclic.
- [ ] Model a local failure mode.

## Facts sheet (https://claude.ai/artifact/PppVEeCEPfGEw1Ka4PeiRK)

- [x] SW-NC-FF P-delta run added (D134/D135): tips 0.88-1.15x the test on smoothed tips, energy 1.75x.
- [x] Bond-slip finding (D133) added, one paragraph under the new "Advisor meeting" section.
- [x] Comparison charts redrawn with the finer test records, 30 Nov (D135). Script:
      `src/examples/doc/facts_sheet_figures.py` -> `src/examples/output/facts_sheet/`.
- [x] "Advisor meeting" section added for 1 Dec (previous meeting 24 Nov, items and actions).
- [x] Sections numbered in a hierarchy, a Contents list with page numbers added (30 Nov). The page
      numbers refer to the A4 PDF export and go stale on any edit: export again, run
      `src/examples/doc/facts_sheet_pages.py <pdf>` and correct the list. Last export:
      `src/examples/doc/out/Lattice_Wall_Results_Facts_Sheet_2026-11-30.pdf`.
- [ ] Add WSH3 from the stopped run (D136): tips to 1.35%, rough energy; peak 0.90x. Fix any "0.95x"
      WSH3 headline in the sheet (a ringing crest, D136).
- [ ] Aldemir has no ordered test trace; needs the figure of the 2017 ACI paper.

## To raise with the advisor

- [ ] SW-NC-FF as the plain-bar limit case: is a cyclically degrading smooth-bar bond law (a fit of
      unmeasured parameters) in scope, or is "strength yes, rocking and energy no" the result?
- [ ] P-delta under displacement control only shifts the actuator force by N u/H (D127), so it can
      be applied after a run. Is that acceptable in place of reruns?
- [ ] WSH3's axial load was tendons through the floor: 11.6% of gravity P-delta (D129). Agreed?
- [ ] SW-NC-FF's axial-load system is not described in the paper — can Kutay hoca say how it was
      applied?
- [ ] RW2 already carries P-delta and its energy is compared (D126); is a rerun wanted at all?
      Its test record is on the flexural-displacement axis (D118), so test energy is a lower bound.
- [ ] The smooth-bar bond coefficient (0.3 sqrt(fc), Model Code 2010 as recalled) needs checking
      against the code text.

## Housekeeping

- [ ] Commit D130-D134 (bond-slip springs for SW-NC-FF, `bond_check.py`, decision log) — on request.
- [ ] Teams recurring meeting setup (from the 24 Nov notes; yours).

---

# Older list (2026-08-16) — RC shear wall (SW-NC-FF) study

Open items as of 2026-08-16. The elastic calibration (D47) and the cyclic machinery are working;
what remains is documentation, tests, and one unresolved question about the specimen itself.

## Blocking a validation claim

- [ ] **Resolve the ρ_b discrepancy.** Table 1 reports ρ_b = 2.37 % for SW-NC-FF, but 4Ø14 over a
      10 % boundary gives 615.75 / (0.10·1000·200) = **3.08 %**. The identical calculation is exact
      for SW-IC-FF (1.539 % vs 1.54 %), so it is not a definitional difference. Working backwards,
      2.37 % implies ~474 mm² (≈3Ø14) or a ~130 mm boundary length. Check Section 2-2 for the bar
      count. This is ±10 % on boundary steel, feeding straight into peak strength — the number the
      whole validation rests on.

## Analyses

- [ ] **Full 4 % cyclic protocol** — running (`/tmp/cyc4.log`, ~2.9 h, 463 534 steps).
- [ ] **`--compression elastic` at 1 %** — prices Aydin's uncalibrated-compression assumption at
      drifts where crushing matters. Earlier runs stopped short of crushing, so the ~1 % cost
      measured then understates it.
- [ ] Re-run the 1 % case if full-resolution loops are wanted; the existing data is log-sampled
      (434 of 86 913 points), from before the persistence fix.

## Documentation (DECISIONS.md)

- [ ] **D48 — `run_cyclic` + `cyclic_protocol`.** Reversed-cyclic displacement control; stalls near
      0.3 % drift on a cracking lattice, which is why D49 exists.
- [ ] **D49 — `run_cyclic_dynamic` and two solver bugs.** The most transferable lesson of the day:
      - `ops.wipeAnalysis()` is REQUIRED before setting a transient integrator after a gravity
        stage. Without it OpenSees refuses the integrator and silently falls back to a default —
        no error, just a different analysis than the one written.
      - Rayleigh damping must use `betaKinit` (3rd arg), never `betaK` (2nd). The `betaK` term
        rides the committed tangent, so when struts crack the damping force explodes; symptom is
        `Norm deltaR ~1e7` appearing exactly as cracking spreads.
      - D33's answer for the seismic runner (modal damping) does NOT transfer here: dynamic
        relaxation needs near-critical damping, and `modalDamping(0.8)` fails to converge from the
        first step. Tried and rejected — record it so it is not retried.
      - Same two bugs were also present in `run_pushover_dynamic` and are now fixed there.
      - Parameterize the drive by `rate`, not `periods_to_*`: the latter scales speed with
        amplitude, so the same setting drives a larger protocol proportionally faster and
        contaminates the recorded base shear (reactions include inertial and C·v terms).
        7.6 mm/s reproduces the static solver within 1 % for this wall.
- [ ] **D50 — specimen corrections read off the paper figures.** Each changed the model:
      - SW-NC-FF has **no boundary confinement** (Table 1, ρ_con = "NC"). The Ø8@200 hoops
        initially added belong to SW-IC-FF; including them models the wrong wall and improves
        exactly the behaviour the test was designed to expose.
      - Table 1's "closed hoop / 90° hook" columns describe the HORIZONTAL WEB reinforcement's
        anchorage, not the boundary.
      - Longitudinal bars are **hooked into the pedestal** (Fig. 3a/b), not stopped at the interface.
      - Steel hardening b is **measurable** from Table 2 (ε_h, f_max, ε_max): 0.0019–0.0038, not
        the assumed 0.01, which overstated post-yield strength ~4×.
      - Ø16@100 loading head over the top 500 mm (Fig. 3c).
- [ ] **D51 — digitizing the measured hysteresis** (`digitize.py`): frame-based axis calibration,
      colour separation of the test curve, self-check against the reported peaks (±1 %). Note the
      limits: a point cloud, not an ordered path, so no per-cycle energy; accuracy capped at line
      thickness (~3 kN).
- [ ] **D52 — overlaying the model on the digitized loops** (`compare.py`, builds on D51). Both
      series share the 2200 mm shear span, so (drift %, kN) overlays with no rescaling. The test
      BACKBONE is recovered from the unordered cloud as a **loop-tip envelope**: at each protocol
      drift level, the extreme load over the slice [(1−0.10)·d, (1+0.05)·d]. The slice must reach
      slightly INSIDE the extreme because a degrading wall peaks just before its peak displacement;
      0.10 is the widest slice that still excludes LARGER loops' reloading branches (at 0.15 the
      3.0 % level jumps 152 → 174 kN, which is the 4 % loop). Recovers +209.9/−211.8 kN against the
      reported +212.6/−209.4. Result: model/test peak = **1.08 push, 1.05 pull**, but the model
      holds ~190 kN at 4 % drift where the test has degraded to ~142 kN — post-peak degradation is
      the visible gap, and it is downstream of the omitted debonding, so it is not a tuning target.
- [ ] Also record the earlier wrong turns so they are not repeated: horizon 3.01 made convergence
      WORSE (0.160 % vs 0.375 %) because length regularization makes longer struts more brittle;
      boundary ties at 200 mm did not help because they brace only every 4th node row at a 50 mm mesh.

## Tests

- [ ] `run_cyclic` — protocol expansion, reversal handling, partial-result reporting on failure.
- [ ] `run_cyclic_dynamic` — that the integrator is actually honoured (i.e. `wipeAnalysis` is
      present), and that a small-amplitude dynamic cycle reproduces the static one within a few
      percent. That equivalence is the whole basis for trusting the dynamic result.
- [ ] `transformed_inertia` with hooked bar paths — this regressed silently once (hooked paths made
      every longitudinal bar look horizontal, so I_tr collapsed to I_gross).

## Docs

- [ ] `CLAUDE.md` — status section, the new `examples/wall/` files (`pushover.py`, `cyclic.py`,
      `draw.py`, `digitize.py`, `replot.py`, `data/`), and the two new runners in `opensees.py`.

## Deferred / considered and not done

- **Aydin's own tension calibration (his §2.4).** His multilinear law needs a₁,a₂,a₃ fitted for OUR
  concrete via a direct-tension coupon; his Table 1 values are per-specimen. `HystereticSM` is the
  only available material that carries his exact 4-point envelope, and is the right vehicle for a
  MONOTONIC run (his SLA is monotonic anyway). Not for cyclic: it puts up to 50×F_cr of spurious
  compression into a cracked strut at closure; `-beta 2` cuts that by two orders of magnitude but
  still leaves ~40 % F_cr, where Concrete02 is exactly zero.
- **Bond-slip / rocking.** The specimen's dominant mechanism (74 % of displacement at 2 % drift) is
  rocking from plain-bar debonding. A perfect-bond lattice cannot represent it, so drift capacity,
  pinching, self-centering and energy dissipation are permanently out of reach without a bond
  interface. Strength and stiffness are not.
