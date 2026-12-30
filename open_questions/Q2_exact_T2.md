# Q2 — exact B2 size of T2_5, T2_6 (status file; full statement in verification_reports/03_round2_gate3/08 Q2)

| Date | Status | Evidence |
|---|---|---|
| 2026-12-30 | n = 5: **KNOWN RESULT (reproduction)**. Knuth computed the cost of every 5-input function (L-001, second-hand). | literature/sources.yaml L-001…L-003 |
| 2026-12-30 | n = 5: independent certified reproduction run | experiments/2026-12-30_T2_5_exact/ |
| 2026-12-30 | n = 6: STATUS UNCHECKED (not covered by Knuth's 5-input computation; L-003 lists 13 as unproven upper bound) | — |
| 2026-12-30 | n = 5: 9 ≤ C(T2_5) ≤ 10 certified here (s = 7, 8 UNSAT with DRAT; 10-gate circuit Lean-checked). s = 9 interrupted. | claims LAB-Q2-00/01 |
| 2026-12-30 | n = 6: s = 10 probe interrupted after 46 min, no answer | experiments/2026-12-30_T2_6_probe/ |
| 2026-12-30 07:58 | n = 5: **C(T2_5) = 10 certified** (s = 9 by cube-and-conquer, 16/16 DRAT VERIFIED). Reproduction of a known value. | experiments/2026-12-30_T2_5_cubes/ |
| 2026-12-30 08:33 | n = 6: literature still shows no certified value (L-003 lists 13 unproven; L-006 not read). Timing probe for s = 10: ~14 h on 4 cores just to confirm >= 11. s = 12 likely days or more. | experiments/2026-12-30_T2_6_cube_probe/ |
| 2026-12-30 09:00 | n = 6: 13-gate circuit found and Lean-checked. Lower-bound runs at s = 11, 12 judged infeasible here (probe). C(T2_6) = 13 stays a CONJECTURE. | claims LAB-Q2-02 |
