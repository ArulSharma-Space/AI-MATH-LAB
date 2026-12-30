# Changelog

## 2026-12-30
- Repository created (private). Round 1 originals copied byte-identical into `original/` with SHA256SUMS.
- Claim registry (`claims/claims.yaml`) with the Round 1/2 claims plus new LAB-* claims.
- New experiments: exact B2 size of T2₅ (s = 7, 8 UNSAT with checked DRAT proofs; s = 10 SAT); cube-and-conquer rerun of s = 9: all 16 pieces UNSAT with checked proofs, so C(T2₅) = 10 (a reproduction of a known value).
- New Lean file `lean/T2Circuits.lean`: kernel-checked circuits for T2₄ (7 gates) and T2₅ (10 gates).
- Literature register started (Knuth's 5-input computation; aristk/boolean-circuits table).
- Added frozen Round 2 audit documents and the complete external Gate 2 bundle under `verification_reports/`.
- Reorganised into the layout described in README §2.
- T2₆: 13-gate circuit (Lean-checked); exact value not certifiable here (timing probes), recorded as a CONJECTURE. Padding lemma proof added.
- Added ROADMAP_90_DAYS.md (13-week task list to 2027-03-29).
- Added python/cube_resume.py (resumable cube runner; kill-and-resume and SAT-detection tests in experiments/2026-12-30_cube_resume_test/). Started the T2_6 s = 10 run (roadmap weeks 2-4).
- Added `verification_reports/03b_round2_gate3_external/` (the Gate 3 research report from the other chat) and `verification_reports/05_T2_5_independent_check/` (an independent check of C(T2₅) = 10). No claim status changed; proposed registry notes are in 05's REPORT.md §6, including C(T2₆) ≥ 12 from Lemma 1, which would leave only s = 12 open for T2₆.
