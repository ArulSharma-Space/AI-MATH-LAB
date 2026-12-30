# 05 — Lean formal verification audit (Gate 2)

Prepared 30 Dec 2026: compiles and draft about 01:10–01:45 UTC; verification pass 05:17–05:19 UTC (10:47–10:49 IST, §2.1). Gate 2, item 2. Covers `PvNP.lean` (T2 project) and `PvsNP_Round1.lean` (attempt log).

**Bottom line.**

- Both files compile with **no errors** and contain no `sorry`, `admit`, `axiom` or `native_decide`. This holds under Lean **v4.37.1** (the version `PvsNP_Round1.lean` names) and under **v4.33.0** (the version Gate 1 used for `PvNP.lean`).
- Every theorem depends only on Lean's three standard axioms. **The exact axiom sets depend on the Lean version**: the documents' "propext only" claim for the T2 circuit theorem holds under v4.33.0 but not v4.37.1.
- Eight mutation tests show the checks have force: each mutant is rejected.
- On faithfulness, the main limits stand:
  - `rr_core` is a fraction inequality, not the natural-proofs barrier.
  - `P_eq_NP_iff` is a logical skeleton with no machines.
  - The columnsort lemmas bound a recurrence. Lean does not prove that the recurrence equals the real network's work, and does not prove that the network sorts.
- Two separate patches add a well-formedness theorem for `t2Circuit9`, turn the five `#guard` tests into kernel-checked theorems, correct the misleading header, and print every theorem's axioms.

## 1. Toolchains, dependencies, commands

| Item | Value |
|---|---|
| Toolchain A | Lean **4.37.1**, x86_64-unknown-linux-gnu, commit `6be762c4573d467cf3159beda61a8e74cc269a36`, Release (elan; installed in this chat for Round 1) |
| Toolchain B | Lean **4.33.0**, commit `d8b18978322de05a8f3dba51ef03cf5461676c17`, Release (official elan build, installed for Gate 2). Gate 1 reported a conda-forge build of 4.33.0 with commit `5da8a13c`. That exact build was not available here, so the official release was used. |
| Dependencies | none: core Lean only, no Mathlib, no `import`, no lake project |
| Command | `lean FILE.lean` (A) or `lean +leanprover/lean4:v4.33.0 FILE.lean` (B), run from `gate2/work/lean/` on byte-identical copies |
| Outputs | `runs/lean_*.out` and `runs/lean_*.meta` |

## 2. Compilation results

| File | Toolchain | Exit | Errors | Wall (s) | Notes |
|---|---|---|---|---|---|
| `PvNP.lean` (original) | 4.37.1 | 0 | 0 | 24.5 | no output (the file prints nothing) |
| `PvNP.lean` + axiom printout (audit copy) | 4.33.0 | 0 | 0 | 14.7 | |
| `PvsNP_Round1.lean` (original) | 4.37.1 | 0 | 0 | 2.6 | prints its own 6 `#print axioms` lines; all 5 `#guard` tests pass |
| `PvsNP_Round1.lean` + axiom printout (audit copy) | 4.33.0 | 0 | 0 | 1.6 | |
| Patched `PvNP_patched.lean` | 4.37.1 and 4.33.0 | 0 / 0 | 0 / 0 | — | §6 |
| Patched `PvsNP_Round1_patched.lean` | 4.37.1 and 4.33.0 | 0 / 0 | 0 / 0 | — | §6 (some "unused simp argument" linter warnings in exploratory copies; none in the patch) |

### 2.1 Verification pass

`verify/lean_reverify.sh` repeated everything from scratch (`verify/lean_reverify.out`, per-file outputs in `verify/lean_v*.out`):

- 6 files × 2 toolchains = 12 compiles: all exit 0, with 0 errors and 0 warnings.
- All 8 mutants still fail under 4.37.1 (exit 1).
- The audit copies are the originals plus appended `#print axioms` lines only (5 lines for `PvNP.lean`, 14 for `PvsNP_Round1.lean`), and the working copies are byte-identical to the mirrors.
- All 9 axiom printouts are identical to the first run's logs.
- The escape-hatch scan below was repeated, with the same result.

**Escape-hatch scan** of both originals: no `sorry`, `admit`, `axiom` declaration, `native_decide`, `implemented_by`, `@[extern]`, `unsafe`, `partial def`, `opaque`, `ofReduceBool` or `debug.skipKernelTC`. The only match is the word "sorry" inside a comment in the header of `PvsNP_Round1.lean`. One `set_option maxRecDepth 100000` precedes `t2Circuit9_correct`; it changes no logic.

## 3. Axioms of every theorem

The original `PvsNP_Round1.lean` prints axioms for 6 of its 14 theorems, and `PvNP.lean` prints none. The audit copies append a `#print axioms` line for every theorem.

| Theorem | v4.33.0 | v4.37.1 |
|---|---|---|
| `grid_lemma` | none | none |
| `t2Circuit9_size` | none | none |
| `t2Circuit9_correct` | **propext** | **propext, Classical.choice** |
| `rr_core` | **propext, Quot.sound** | **propext, Classical.choice, Quot.sound** |
| `rr_core_exact` | propext, Classical.choice, Quot.sound | propext, Classical.choice, Quot.sound |
| `PvsNP.Abstract.P_eq_NP_iff` | none | none |
| `PvsNP.ED.nodup_iff_adjDistinct` | propext | propext |
| `PvsNP.ED.injective_iff_groupPairs` | none | none |
| `Columnsort.shape` | propext, Classical.choice, Quot.sound | propext, Classical.choice, Quot.sound |
| `Columnsort.shrink`, `D_base`, `D_step`, `W_base`, `W_step`, `D_mono` | propext, Quot.sound | **propext, Classical.choice, Quot.sound** |
| `Columnsort.pred_mul_add` | propext | propext |
| `Columnsort.W_le`, `D_le`, `W_le_of` | propext, Quot.sound | **propext, Classical.choice, Quot.sound** |

**Reading.**

- All axioms are the three standard ones. There is no `sorryAx` (no gaps) and no `Lean.ofReduceBool` (no trust in compiled code).
- The differences are version drift in how core tactics (`decide`, `omega`, `simp`) build proof terms. They are not a soundness issue.
- **Gate 1's v4.33.0 printout is reproduced exactly** under the official v4.33.0 release.
- Consequences for claims:
  - LEAN-03/07 ("propext only" for the circuit theorem) holds under 4.33.0 only.
  - The T2 doc's sentence "axioms used: propext only" should say "under Lean 4.33".
  - The attempt log's sentence (only standard axioms; "two results use none at all") is **true** for all 14 theorems under both versions: exactly `P_eq_NP_iff` and `injective_iff_groupPairs` use none. But the file itself printed only 6 of 14.

## 4. Mutation tests

Each mutant is a copy with one deliberate change, compiled under 4.37.1 (`runs/lean_mutation_tests.txt`, `work/lean/mut/`).

| ID | Change | Expected | Result |
|---|---|---|---|
| M1 | Last gate of `t2Circuit9`: OR → AND | `t2Circuit9_correct` fails | rejected (`decide` finds a counterexample) |
| M2 | `t2Circuit9.length = 21` → `= 20` | `t2Circuit9_size` fails | rejected |
| M3 | Row gate 1 reads x3 instead of x2 | `t2Circuit9_correct` fails | rejected |
| M4 | `W` definition: coefficient 3 → 4 (definition only) | something fails | rejected at `W_step` and the `#guard`s. `W_le` itself did *not* error, because Lean admits a failed theorem with an error and later proofs use its statement. Hence M4b. |
| M4b | Coefficient 3 → 4 in both `W` and `W_step` (consistent) | `W_le` fails | rejected at `W_le` (line 228) and the `#guard`s |
| M5 | `a e := (e-1)/3` → `(e-1)/2` | `shape` fails (r ≥ 2s² breaks) | rejected (`omega`) |
| M6 | `#guard W 3 5 = 464` → `465` | guard fails | rejected |
| M7 | `nodup_iff_adjDistinct` for descending order (`≥`) | proof fails | rejected. **Caveat:** the mutated statement is also true; the proof fails only because it is specific to `≤`. M7 shows the proof is tied to its statement, not that a false claim is caught. |

## 5. Faithfulness: what each formal statement does and does not establish

### 5.1 `PvNP.lean`

| Lean name | Plain statement | Establishes | Does not establish |
|---|---|---|---|
| `grid_lemma` | Over any row and column types: ≥ 2 marked cells ⇔ ≥ 2 nonempty rows or ≥ 2 nonempty columns | P2-13, exactly | That inputs map one-to-one to cells (true by construction, outside Lean) |
| `t2Circuit9_size` | The list has 21 entries | the gate count | anything about minimality |
| `t2Circuit9_correct` | For all x < 512, the last gate under `evalGates` equals [popcount₉(x) ≥ 2] | C_mon(T2_9) ≤ 21 **in the AND/OR model under `evalGates` semantics** | B2 statements (the inclusion monotone ⊆ B2 is outside Lean). Semantics caveat: `evalGates` silently reads `false` for a bad reference. **Closed by patch L1**: `t2Circuit9_wellFormed` (no axioms) proves every gate reads only x0…x8 or an earlier gate. The step from "well-formed" to "the default is never read" is a one-line fact about `evalGates`, which pushes exactly one value per gate; it is not formalised. |
| `rr_core` | For lists `all`, `prf` and test Γ: two count inequalities imply a combined one; in fractions, Pr_all[Γ] − Pr_prf[Γ] ≥ (d − e)/D | an arithmetic step used inside the Razborov–Rudich distinguisher | **The natural-proofs barrier.** No truth tables, pseudorandom functions, circuits, constructivity or running time. Vacuous for empty lists. The header's description is **INCORRECT** (LEAN-06); patch L1 rewords it. |
| `rr_core_exact` | If Γ is false on all of `prf`, then `prf.countP Γ = 0` and the largeness hypothesis holds | nothing beyond its hypotheses | Its second conclusion restates a hypothesis |

### 5.2 `PvsNP_Round1.lean`

| Lean name | Plain statement | Establishes | Does not establish |
|---|---|---|---|
| `Abstract.P_eq_NP_iff` | For arbitrary predicates P, NP and relation Red: if P ⊆ NP and P is closed downward under Red, then for any Red-complete L, (P = NP) ⇔ P(L) | the 4-line textbook argument, abstractly | Anything about machines, time or reductions. P, NP and Red are parameters, so the statement is true under any interpretation. It does not use reflexivity or transitivity of Red. |
| `ED.nodup_iff_adjDistinct` | For a list of naturals sorted by ≤: no duplicates ⇔ neighbours differ | Result B step 4 for sorted lists of keys (B-10) | That the circuit's output encodes a sorted list (needs the network's correctness, §5.3) |
| `ED.injective_iff_groupPairs` | f injective ⇔ injective on every union of two groups (any grouping g) | correctness core of the earlier review's Proposition 2 | It is logically trivial (← takes i = g a, j = g b). Nothing about fan-in or gate count. |
| `Columnsort.shape` | e ≥ 4 ⇒ 1 ≤ a, 2a + 1 ≤ e − a, a ≤ e − a | in exponent form: s ≥ 2, r ≥ 2s², s ∣ r | The translation to (r, s); that r is even (follows from e − a ≥ 1; outside Lean) |
| `shrink`, `D_mono`, `D_*`, `W_*` | the recurrence's shrink factor, monotone depth, unfolding equations | as stated | — |
| `W_le`, `D_le`, `W_le_of` | W ≤ 2^e·4^D; 2^j(e−3) ≤ 3^j(τ−3) ⇒ D ≤ j; hence W ≤ 2^e·4^j | the counting part of Proposition B (B-09) | **That `W` equals the real network's work.** That is matched only by Python (`assert work == W` for 9 settings) and by the 5 tested values. **That the network sorts:** not in Lean. Proved by exhaustive check plus the 0-1 principle for m ≤ 256 (04 §2.4). Above that it rests on the columnsort theorem: CLRS 8-7 states it, but no proof was read (06 §2). Note: `D` is recursion depth, not circuit depth. |
| `#guard` lines (5) | W 3 5 = 464, W 3 6 = 3,376, W 4 8 = 14,176, W 6 12 = 244,096, D 3 8 = 4 | **tests** run by compiled code, not proofs | Patch L2 replaces them with kernel-checked theorems (`simp` with the equation lemmas; standard axioms only) |

### 5.3 Not formalised anywhere

- Result A (oracle construction; there is no oracle-machine model).
- Circuits with oracle gates.
- The columnsort network itself and its correctness.
- Proposition B′.
- Any complexity class.

The attempt log's wording ("Lean 4: machine-checked", "the counting steps are also proved in Lean") is accurate only with these limits.

**Minor inconsistencies in the attempt log.**

- AL p. 10 says "Four #guard tests" and lists the four W values. The file has five: those four, plus `D 3 8 = 4` (errata E-6).
- AL's "Lean 4.37.1" matches toolchain A.

## 6. Lean patches (separate files; originals untouched)

Files: `patches/PvNP_patched.lean`, `patches/PvNP.lean.patch`, `patches/PvsNP_Round1_patched.lean`, `patches/PvsNP_Round1.lean.patch`.

| ID | File | (1) Problem | (2) Location | (3) Fix | (4) Evidence and effect | (5) Not changed |
|---|---|---|---|---|---|---|
| L1a | `PvNP.lean` | Header item 3 calls `rr_core` the Razborov–Rudich core (LEAN-06) | header lines 5–6 | Reworded: a fraction inequality used inside the argument, not a formalisation of the barrier | Text only | All theorems |
| L1b | `PvNP.lean` | `evalGates` would hide a bad reference by reading `false` (D6) | after `t2Circuit9_correct` | New `Node.okAt`, `wfAux`, `wellFormed` and theorem `t2Circuit9_wellFormed : wellFormed 9 t2Circuit9 = true` (by `decide`) | Compiles under 4.37.1 and 4.33.0; **no axioms** | `evalGates` semantics unchanged |
| L1c | `PvNP.lean` | No axiom printout | end of file | `#print axioms` for all 6 theorems (5 original, plus `t2Circuit9_wellFormed`) | §3 | — |
| L2a | `PvsNP_Round1.lean` | `#guard` tests are compiled-code checks, not proofs | lines 265–271 | Replaced by theorems `W_3_5`, `W_3_6`, `W_4_8`, `W_6_12`, `D_3_8`, each `by simp (config := { decide := true }) [W, a]` (or `[D, a]`) | Compiles under both versions; standard axioms only; no `native_decide` | Same five values |
| L2b | `PvsNP_Round1.lean` | Axioms printed for 6 of 14 theorems | end of file | `#print axioms` for all 19 theorems (14 original + 5 new) | §3 | — |

## 7. Status changes proposed for the claim register (rev 3)

| Claim | Gate 1 status | Gate 2 status |
|---|---|---|
| LEAN-01…LEAN-05 | FORMALLY VERIFIED (4.33.0) | **FORMALLY VERIFIED under 4.33.0 and 4.37.1**; axiom sets as in §3 |
| LEAN-06 | INCORRECT | INCORRECT; patch L1a |
| LEAN-07 ("propext only") | FORMALLY VERIFIED for LEAN-03 | **Version-dependent**: true under 4.33.0; under 4.37.1 `t2Circuit9_correct` also uses Classical.choice |
| P2-10 / P2-10m | PROVED · FORMALLY VERIFIED (monotone statement) | unchanged; the semantics caveat is closed by L1b |
| LN2-01…LN2-14 | statements read; compilation UNVERIFIED | **FORMALLY VERIFIED** (compiled under both toolchains; axioms in §3); faithfulness limits as in §5.2 |
| LN2-15 (`#guard`) | tests, not proofs | still tests in the original; **FORMALLY VERIFIED** as theorems in patch L2a |
| LN2-16 ("14 theorems, no sorry, standard axioms, two use none") | UNVERIFIED | **FORMALLY VERIFIED**, as a statement about the file: 14 theorems, scan clean, and exactly 2 use no axioms under both toolchains |
| B-08, B-09, B-10 | PROVED · Lean compile UNVERIFIED | PROVED · **FORMALLY VERIFIED** (counting and sorted-list lemmas only) |

## 8. Not established by any Lean file

- Any statement about P, NP, circuits, oracle gates or running time in a concrete model.
- Correctness of the columnsort network (now covered computationally for m ≤ 256; see 04).
- Result A.
- That `rr_core` has any complexity content.
- That the recurrence `W` is the network's real cost: this rests on the Python construction, which 04 audited.
