# AI-MATH-LAB — 90-day research roadmap (Claude's own task list)

Window: 2026-12-30 → 2027-03-29. Written 2026-12-30 by Claude. **New work, not an audit.**
One task per weekly session; each session ends with the claim registry, `research_state.md`, `CHANGELOG.md` updated and a push.
Rules for every task: the nine status labels; originals and frozen reports never edited; no claim about P vs NP;
anything labelled POTENTIALLY NEW needs a dated literature entry first; long runs split into resumable chunks.
The maintainer's involvement is optional throughout.

| Week | Task | Output | Done when |
|---|---|---|---|
| 1 | Read literature L-006 (six-input symmetric functions); search for certified C(T2_6) | `literature/sources.yaml` | the 6-input status is OPENED, not LOCATED |
| 1–2 | Resumable cube runner (skips finished cubes, survives restarts) | `python/cube_resume.py` + test on T2_5 s = 9 | T2_5 s = 9 reproduces 16/16 VERIFIED |
| 2–4 | Independent check of the unrefereed bound C(T2_6) ≥ 11 (literature L-003): T2_6 at s = 10, 610 cubes, ~14 h in chunks | `experiments/…_T2_6_s10/` | all cubes VERIFIED, or a 10-gate circuit found (which would refute L-003) |
| 5–6 | Extra symmetry breaking for symmetric targets (input-relabelling beyond gate 0), each rule with a written completeness proof; re-time T2_6 s = 11 probes | `proofs/symmetry_rules.md`, probe folder | speed-up measured; decide go/no-go on s = 11, 12 |
| 7–8 | Q4 (Lean): formalise negation pushing and dead-gate removal (normal form, part b) for the `Gate` type in `T2Circuits.lean` | `lean/NormalForm.lean` | compiles, no `sorry`, mutation tests fail |
| 9 | Q1 bucketing experiment for Element Distinctness (gate counts vs the sorting curve) | `python/ed_bucketing.py`, experiment folder | table of size/n for growing n, with an honest verdict |
| 10 | Q1 lemma (L-a): Prop. B′ for comparison gates with several outputs — hand proof + exhaustive check for small m | `proofs/`, `claims.yaml` | proof written; labelled honestly (likely KNOWN) |
| 11 | Reconcile this project's Gate 2 with the external Gate 2 (02b): claim by claim | `verification_reports/05_gate2_reconciliation.md` | every disagreement resolved or listed |
| 12 | Review packet for a human reviewer: one-page summary per PROVED claim, with commands to re-run | `verification_reports/06_review_packet/` | ready to hand to a teacher or forum |
| 13 | 90-day report: what was established, what failed, what's next | `verification_reports/07_90_day_report.md` | pushed |

**Stop conditions.** If a task shows a result is already known, record KNOWN RESULT and move on. If a computation is
infeasible, record the timing evidence and move on. Never stretch a weak result into a claim.
