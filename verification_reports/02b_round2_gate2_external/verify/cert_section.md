**(a) One size below the minimum, named functions** (`runs/circ_unsat_certify.out`; all three sound settings):

| Claim checked | Encoding | Symmetry flag | Clauses | Solver | Proof lines | Checker verdict | Check time (s) |
|---|---|---|---|---|---|---|---|
| T2_3 (= MAJ_3) needs > 3 gates | circ_fixed | on | 520 | UNSAT | 90 | accepted | 0.0 |
| T2_3 (= MAJ_3) needs > 3 gates | circ_fixed | off | 519 | UNSAT | 177 | accepted | 0.0 |
| T2_3 (= MAJ_3) needs > 3 gates | circ_norule | off | 501 | UNSAT | 166 | accepted | 0.0 |
| XOR_4 needs > 2 gates | circ_fixed | on | 641 | UNSAT | 72 | accepted | 0.0 |
| XOR_4 needs > 2 gates | circ_fixed | off | 640 | UNSAT | 25 | accepted | 0.0 |
| XOR_4 needs > 2 gates | circ_norule | off | 625 | UNSAT | 25 | accepted | 0.0 |
| T2_4 needs > 6 gates | circ_fixed | on | 7,731 | UNSAT | 65,601 | accepted | 33.8 |
| T2_4 needs > 6 gates | circ_fixed | off | 7,730 | UNSAT | 297,040 | accepted | 516.4 |
| T2_4 needs > 6 gates | circ_norule | off | 6,977 | UNSAT | 454,298 | accepted | 1370.1 |

**(b) One size below the minimum, all 32 symmetric 4-input functions** (`runs/circ_certify_sym4.out`; fixed encoding, symmetry flag on): 30 UNSAT answers, 30 accepted by the checker, 0 rejected; the 2 constant functions need no certificate (size 0). Largest proof 126,578 lines; total check time 1046 s.

**(c) Every smaller size** (`runs/circ_certify_smaller_sizes.out`, added in the verification pass). The encoding asks for *exactly* s gates with no dead gates, so UNSAT at size − 1 alone does not rule out a smaller circuit. Named functions: T2_3 at s = 1…2 under all three sound settings; T2_4 at s = 1…5 under all three sound settings; XOR_4 at s = 1…1 under all three sound settings (24 UNSAT answers). Symmetric functions: 112 UNSAT answers, covering s = 1…size − 2 for all 30 functions of size ≥ 3. All 136 accepted; largest proof 33,473 lines; total check time 50 s.

**(d) Checks on the checker** (`verify/checker_soundness.out`):
- *Cross-solver:* all 175 certified CNFs were rebuilt (identical clause counts) and re-solved by MiniSat 2.2 and Glucose 4. Both said UNSAT on 175; disagreements: 0. This does not use `rup_check.py` at all.
- *Soundness, random formulas:* a proof of an unsatisfiable formula G was replayed on a satisfiable sub-formula F. A sound checker must reject. Accepted on F: 0 of 300 (small instances) and 0 of 150 (non-trivial instances, median 286 lemmas, max 1300).
- *Soundness, real encodings:* clauses were deleted from the T2_3 and T2_4 CNFs until they became satisfiable, and the original proofs replayed: rejected on 16/16 (T2_3 s=3), 4/4 (T2_4 s=4), 14/14 (T2_4 s=5).
