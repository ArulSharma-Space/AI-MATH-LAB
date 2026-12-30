# 04 — Experiment reproduction

Everything Round 1 computed, re-run from scratch in a fresh sandbox on 2026-12-29, plus the checks I added. For each experiment: how to run it, what came out, what it **establishes**, and what it **does not**.

## Environment

| Item | Version |
|---|---|
| OS | Linux x86-64, 4 cores |
| Python | 3.13.18 |
| PySAT (`pip install python-sat`) | 1.9.dev28, solver `cadical153` |
| Lean | 4.33.0 (commit 5da8a13c), from the conda-forge package `lean4-4.33.0-h6c1889d_0.conda`, no Mathlib |

SHA-256 of the Round 1 files audited:

```
d2f8bee3835ce66de95928c4c4459182e762ab2cc5fe89ab2c9126b111fb1eff  PvNP.lean
de214b3c31e929c5e3f635f5ae15f42265ef7a38730582dcf20ad5d42f3d13c0  circ.py
3cc811eb7e3cfe4edbbb148198005b3bfac6e561c8bae832522bc55c188da70b  grid.py
e7f700244953b29d53ea21d41c668e7973090166a5a8deaa5672d46067b339d3  run_bg.py
```

New files from this audit (in `pvnp/round2_audit/`):

- `scripts/audit_checks.py` — fast checks, no SAT solver (circuit re-evaluation, grid formula, ordering-rule counterexample).
- `scripts/circ_fixed.py` — Round 1's `circ.py` with one change: the ordering rule is non-strict (`q < p` instead of `q <= p`), and a switch `SB1` to turn it off.
- `scripts/sat_validation.py` — re-runs all Round 1 validation sizes. Argument `sb1` (fixed rule on) or `nosb1` (rule off).
- `scripts/run_t2.py` — one SAT query "is there a circuit for T2_n with s gates?" using the fixed encoding.
- `results/` — raw outputs, and `PvNP_with_axiom_printout.lean`.

## How to reproduce (about 2 minutes, excluding E6)

```bash
pip install python-sat
cd pvnp/round2_audit
python3 scripts/audit_checks.py            # E1, E2, E4
python3 scripts/sat_validation.py sb1      # E3 with fixed rule
python3 scripts/sat_validation.py nosb1    # E3 with no ordering rule
python3 ../grid.py 20                      # E2, Round 1's own grid script
lean results/PvNP_with_axiom_printout.lean # E5 (needs Lean 4.33; ~30 s)
python3 scripts/run_t2.py 5 9              # E6 (long; see below)
```

---

## E1. The 21-gate circuit for T2_9

**Run:** `audit_checks.py` part 1 (independent Python evaluator, parses the gates out of `PvNP.lean`).
**Result:** 21 gates, only AND/OR, every gate reads only earlier wires, correct on all 512 inputs. ✅ reproduced.
**Establishes:** C(T2_9) ≤ 21 (exhaustive check, so this is a proof, given the evaluator is right; Lean confirms independently).
**Does not establish:** C(T2_9) exactly. Only 15 ≤ C(T2_9) ≤ 21 is known to us.

## E2. Grid circuits for n = 2…20 (`grid.py`)

**Result:** identical output to Round 1. Sizes: n = 9 → 21, n = 12 → 29, n = 16 → 39, n = 20 → 49. `audit_checks.py` confirms size = 2n + 2r + 2k − 9 ≤ 2n + 4⌈√n⌉ − 9 for every n = 3…20, that r ≥ 2, and re-checks correctness on all inputs for n ≤ 16.
**Establishes:** the upper-bound formula holds for these n, and the construction is correct on these n.
**Does not establish:** anything for n > 20 (the proof in 02 covers that). Note the printed column `2n+4sqrt(n)-9` in `grid.py` uses √n, not ⌈√n⌉; with √n the inequality is *false* (n = 5: 11 > 9.9). Fix the label.

## E3. SAT validation sizes

Three runs: Round 1's strict rule; the fixed non-strict rule; no ordering rule at all (slowest but certainly sound with respect to this rule).

| Function | Round 1 claim | Strict (Round 1) | Fixed | No rule |
|---|---|---|---|---|
| XOR_2, XOR_3, XOR_4 | 1, 2, 3 | 1, 2, 3 | 1, 2, 3 | 1, 2, 3 |
| MAJ_3 | 4 | 4 | 4 | 4 |
| T2_2, T2_3, T2_4 | 1, 4, 7 | 1, 4, 7 | 1, 4, 7 | 1, 4, 7 |
| All 32 symmetric 4-input functions | `sym4.json`, max 7 | identical | identical | identical |
| All 256 functions of 3 inputs (new) | — | 8 / 30 / 114 / 80 / 24 of size 0 / 1 / 2 / 3 / 4 | same | same |

Each run took about 15 seconds in total.
**Establishes:** Round 1's numbers reproduce exactly, and they do not depend on the flawed rule.
**Does not establish:** a *proof* that, e.g., C(T2_4) > 6. An UNSAT answer from a solver is trusted, not certified — no proof file was produced. Also the encoding's other assumptions (gate normalisation, no dead gates, the symmetric-function rule) are argued in writing (01, R13–R15), not machine-checked.

## E4. The ordering-rule flaw (new finding)

`circ.py` requires, for consecutive gates i, i+1 where gate i+1 does not read gate i, that the input pair of gate i is *strictly* smaller than that of gate i+1. The circuit

```
A = x0 OR x1,  B = x0 AND x1,  D = A AND x2,  out = B OR D      (= T2_3, 4 gates)
```

has three valid gate orders (A B D out, A D B out, B A D out) and **all three** violate the strict rule (`audit_checks.py` part 3). So the rule can exclude optimal circuits. The standard argument (take the order whose sequence of input pairs is lexicographically smallest; swapping two adjacent independent gates whose pairs are out of order makes it smaller) only justifies the **non-strict** rule "pair(i) ≤ pair(i+1)".
**Impact:** none on any number Round 1 reported (E3), because T2_3 also has other 4-gate circuits. But any future "UNSAT ⇒ no circuit of size s" claim from the original `circ.py` would be unsound in principle. Use `circ_fixed.py`.

## E5. Lean file

**Run:** `lean results/PvNP_with_axiom_printout.lean` (Round 1 file + `#print axioms` lines + one vacuity test).
**Result:** compiles in about 30 s with no errors, no `sorry`.

| Theorem | Axioms |
|---|---|
| `grid_lemma` | none |
| `t2Circuit9_size` | none |
| `t2Circuit9_correct` | propext |
| `rr_core` | propext, Quot.sound |
| `rr_core_exact` | propext, Classical.choice, Quot.sound |

All are Lean's standard axioms. **Mutation test:** changing the last gate from OR to AND makes Lean report that `decide` proved the statement *false* — so the check is real, not vacuous. **Vacuity test:** `rr_core` with two empty lists is accepted, confirming it says nothing about truth tables.

What Lean has verified, exactly:
1. The abstract grid lemma (any rows/columns, any marking).
2. This one list of 21 AND/OR gates, under Lean's own `evalGates` semantics, outputs T2 on all 512 inputs.
3. A fraction inequality (`rr_core`) and its e = 0 special case.

What remains **outside** Lean: the definition of circuit complexity C(f); the general upper bound for all n; the lower bound 2n − 3; every SAT result; the correctness of the SAT encoding; the link between the grid lemma and the circuit; the real Razborov–Rudich theorem; anything about P or NP.

## E6. Open question: is C(T2_5) ≤ 9? (new runs)

Round 1's runs (n = 5, 9 gates; n = 6, 12; n = 7, 15) timed out at 28 minutes; no logs were saved.

This round, with the fixed encoding: `run_t2.py 5 9` and `run_t2.py 6 12`, 45-minute limit each, running in parallel on 4 cores.

**Result:** none. Both runs were stopped by me after about 20 minutes, without an answer, when the request was revised to Gate 1 only. Nothing about C(T2_5) or C(T2_6) was established.

## E7. Round 1's statement "SAT runs at n = 5 to 7 timed out"

Not reproducible as such (no logs, no seeds, no timing data). Treat as UNVERIFIED. E6 replaces it.

---

## Summary

| Experiment | Reproduced? | Status |
|---|---|---|
| E1 21-gate T2_9 circuit | Yes | Exhaustive check: PROVED + FORMALLY VERIFIED |
| E2 grid sizes n ≤ 20 | Yes, identical | EXPERIMENTALLY TESTED (proof in 02 covers all n) |
| E3 SAT validation | Yes, identical under three encodings | EXPERIMENTALLY TESTED (not certified) |
| E4 ordering rule | New | Flaw found and fixed |
| E5 Lean | Yes | FORMALLY VERIFIED, narrow scope |
| E6 n = 5, 6 | New runs | see above |
