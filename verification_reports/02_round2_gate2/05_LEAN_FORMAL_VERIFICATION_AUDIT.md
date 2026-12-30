# 05 — Lean formal verification audit (Gate 2)

Prepared 2026-12-30 UTC. Originals untouched. Compilation was done on scratch copies; axiom printouts were taken from copies with `#print axioms` lines appended (`results/lean/*_axioms.lean`).

## 1. Toolchains and commands

| Item | Value |
|---|---|
| Lean A | **4.37.1**, commit 6be762c4573d…, official `lean-4.37.1-linux.tar.zst` from github.com/leanprover/lean4 releases (sha256 dd354d8f…; the release has no `.sha256` file to compare against). This is the version both Round 1 headers name. |
| Lean B | 4.33.0 (conda-forge `lean4-4.33.0-h6c1889d_0`), as a cross-check |
| Dependencies | none: both files use **core Lean only** (no `import`, no Mathlib, no Lake project) |
| Command | `lean <file>.lean` (elaborates and sends every declaration to the kernel); exit status recorded |
| Searched for | `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque`, `debug.skipKernelTC`: **none in either file** (the only option set is `maxRecDepth 100000` for one proof) |

## 2. Compilation and axioms (actually run)

| File | Lean 4.37.1 | Lean 4.33.0 |
|---|---|---|
| `PvsNP_Round1.lean` (sha256 b8503461…) | **exit 0**, 1 s | exit 0, 1 s |
| `PvNP.lean` (sha256 d2f8bee3…) | **exit 0**, 11 s | exit 0, 25 s |

`#print axioms`, Lean 4.37.1 (full log: `results/lean/compile_report.txt`):

| Theorem | Axioms (4.37.1) | Axioms (4.33.0) |
|---|---|---|
| `Abstract.P_eq_NP_iff` | none | none |
| `ED.nodup_iff_adjDistinct` | propext | propext |
| `ED.injective_iff_groupPairs` | none | none |
| `Columnsort.shape` | propext, Classical.choice, Quot.sound | same |
| `Columnsort.shrink`, `D_base`, `D_step`, `W_base`, `W_step`, `D_mono` | propext, Classical.choice, Quot.sound | propext, Quot.sound |
| `Columnsort.pred_mul_add` | propext | propext |
| `Columnsort.W_le`, `D_le`, `W_le_of` | propext, Classical.choice, Quot.sound | propext, Quot.sound |
| `grid_lemma` | none | none |
| `t2Circuit9_size` | none | none |
| `t2Circuit9_correct` | propext, **Classical.choice** | propext |
| `rr_core` | propext, Classical.choice, Quot.sound | propext, Quot.sound |
| `rr_core_exact` | propext, Classical.choice, Quot.sound | same |

- These are the three standard axioms of Lean. There are no custom axioms.
- The **6 lines printed by `PvsNP_Round1.lean` under 4.37.1 are identical to the Lean section of `round1_results.txt`.** That Round 1 claim is now reproduced.
- **Version dependence:** `Classical.choice` appears in more proofs under 4.37.1 than under 4.33, because tactics such as `omega` and `simp` changed. The theorems are the same; only the axiom footprint differs. The Round 1 Doc's "axioms used: propext only" for the circuit theorem (LEAN-07) is true under 4.33 and **false under 4.37.1** (propext + Classical.choice). Corrected status: true for some Lean versions; the version was not stated.
- The five `#guard` lines passed (they would have stopped compilation otherwise). They are **tests run with compiled code, not kernel proofs**, as the file itself says.

**Mutation tests (does the checker actually reject wrong statements?)** All under 4.37.1; diffs in `results/lean/`:
- `#guard W 3 5 = 465` → exit 1 (guard fails).
- `shape` with `2 * a e + 2 ≤ e - a e` → exit 1 (`omega` cannot prove it; false at e = 4).
- `D_le` with `<` instead of `≤` → exit 1.
- Pre-directive (round2_audit): `t2Circuit9` with its last OR changed to AND → rejected.

## 3. What each theorem establishes (faithfulness)

### `PvNP.lean`

| Theorem | Exact content | What it does not establish |
|---|---|---|
| `grid_lemma` | For any relation M on rows × cols: "two distinct marked cells" ⇔ "two distinct rows each have a marked cell, or two distinct columns do" | The link "inputs = cells; row-OR/col-OR gates compute those existentials" is outside Lean. No circuit appears. FORMALLY VERIFIED, abstract only. |
| `t2Circuit9_size` | The gate list has length 21 | — |
| `t2Circuit9_correct` | For all x < 512: evaluating the list (`evalGates`) and taking the last value (`back!`) gives `2 ≤ popcount x` | (i) `evalGates` semantics: a reference to a not-yet-computed gate silently reads `false` (`back!`/`getD` style), so the theorem alone does not exclude forward references. A separate Python check (Gate 1 / pre-directive) found none, and the 512-input proof would almost surely fail if one existed. (ii) Gates are AND/OR only, so this is a **monotone** circuit. C(T2₉) ≤ 21 in B2 follows because monotone ⊆ B2, outside Lean (03 rev 2, P2-10m). (iii) Proved by `decide +kernel`: the kernel itself evaluates all 512 cases, with no trust in compiled code. |
| `rr_core` | Natural-number inequality: if d·|all| ≤ #Γ(all)·D and #Γ(prf)·D ≤ e·|prf| then #Γ(prf)·|all|·D + d·|all|·|prf| ≤ #Γ(all)·|prf|·D + e·|prf|·|all| | **This is fraction arithmetic** (Pr_all − Pr_prf ≥ (d − e)/D, cleared of denominators). Nothing about truth tables, pseudorandom functions, circuits, constructivity, or distinguishers is defined. It holds for empty lists. |
| `rr_core_exact` | If Γ is false on every element of prf then #Γ(prf) = 0, and the second conclusion restates hypothesis `hLarge` | Same as above, and half of the conclusion is a hypothesis. |

**`rr_core` vs the natural-proofs barrier.** The Razborov–Rudich theorem (JCSS 55(1):24–35, 1997; located, not read) says, roughly: if a property of Boolean functions is *constructive* (decidable in time polynomial in the truth-table length 2^n), *large* (holds for a non-negligible fraction of all functions) and *useful* against P/poly, then it yields a statistical test breaking any pseudorandom function family in P/poly. Hence, if strong PRFs exist (e.g. from factoring/discrete-log hardness assumptions), no such property exists. A complete formalisation would need:
1. A model of Boolean circuits and circuit size (to define P/poly and "useful").
2. Truth tables of length 2^n and a complexity measure for Γ (constructivity).
3. A definition of pseudorandom function families against 2^{O(n)}-time distinguishers, with an advantage threshold.
4. The construction of the distinguisher, including the step that the PRF's truth tables are computable by small circuits, so a useful Γ must reject them.
5. Asymptotics: "for infinitely many n", and negligible vs non-negligible.

`rr_core` supplies only the one-line probability inequality used in step 4. The header claim "gives a distinguisher with advantage ≥ density − error" (LEAN-06) stays **INCORRECT as a description of what is proved**.

### `PvsNP_Round1.lean`

| Theorem | Exact content | Faithfulness and limits |
|---|---|---|
| `Abstract.P_eq_NP_iff` | For an arbitrary type of "languages", predicates P, NP and a relation Red: if P ⊆ NP and P is closed under Red, and L is NP-complete for Red, then (∀A, P A ↔ NP A) ↔ P L | Purely logical. No machines, time bounds or reductions are modelled. It does **not** formalise P, NP, Cook–Levin, or anything about their relationship. The file's own docstring says so. |
| `ED.nodup_iff_adjDistinct` | For a list of naturals sorted by ≤: no duplicates ⇔ neighbours differ | Faithful core of "sort, then compare neighbours" (B-10). Keys are ℕ, not ℓ-bit strings, but the same argument applies. |
| `ED.injective_iff_groupPairs` | f is injective ⇔ for all groups i, j and all a, b with g a, g b ∈ {i, j}: f a = f b → a = b | **Near-tautological**: take i = g a, j = g b. It does not capture any circuit or the cost of the missing report's "Proposition 2". It is correct but contentless. |
| `Columnsort.shape` | For e ≥ 4, with a = ⌊(e−1)/3⌋: 1 ≤ a, 2a + 1 ≤ e − a, a ≤ e − a | In exponent form: s = 2^a ≥ 2, r = 2^{e−a} ≥ 2s² ≥ 2(s−1)², and s ∣ r. The step from exponents to (r, s) is outside Lean (easy). Leighton's theorem itself is **not** formalised. |
| `shrink` | 3(e − a − 3) ≤ 2(e − 3) | Geometric shrinking of the exponent. |
| `D`, `W` (defs) + `D_base`, `D_step`, `W_base`, `W_step` | The depth and work recurrences, identical to `ed_local.py`'s `D(e,tau)`, `W(e,tau)` (arguments swapped) | Lean proves facts **about the recurrence**. That the recurrence equals the work of the actual network is checked only in Python (test [2], 9 settings) and by reading the code. |
| `D_mono` | D is monotone in e | — |
| `W_le` | W τ e ≤ 2^e · 4^{D τ e} | Matches the counting step of Prop. B. |
| `D_le` | 2^j(e − 3) ≤ 3^j(τ − 3) → D τ e ≤ j | Matches Prop. B's definition of D. For τ ≤ 3 the hypothesis forces e ≤ 3 (base case), so it is harmless. |
| `W_le_of` | Combines the two: W τ e ≤ 2^e · 4^j | The docstring's "ℓ·W ≤ n·4^j oracle gates" is **informal**: gates, fan-in and ED are not modelled. |

**What `PvsNP_Round1.lean` verifies, in one sentence:** the arithmetic of Result B's size bound, and the "sorted list ⇒ compare neighbours" step. Not columnsort's correctness, not the circuit, not Result A, and nothing about P vs NP.

## 4. Status changes

| Claim | Before | After Gate 2 |
|---|---|---|
| LN2-16 "14 theorems, no sorry, only standard axioms" | UNVERIFIED | **FORMALLY VERIFIED (compiled, Lean 4.37.1 and 4.33)**: 14 theorems ✓, no sorry ✓, standard axioms only ✓. The claim "two use none" is ✓ (`P_eq_NP_iff`, `injective_iff_groupPairs`). |
| LN2-01…14 | statements read | **FORMALLY VERIFIED** as stated above, with the faithfulness limits in §3 |
| LEAN-01…05 (`PvNP.lean`) | compiled pre-directive under 4.33 | **FORMALLY VERIFIED under 4.37.1 too** |
| LEAN-06 | INCORRECT | unchanged |
| LEAN-07 "propext only" | FORMALLY VERIFIED | **Version-dependent**: true for 4.33, false for 4.37.1 |
| B-08, B-09, B-10 Lean parts | compile UNVERIFIED | **FORMALLY VERIFIED** |

## 5. Lean patches (separate; not applied)

No patch is needed for correctness: both files compile, and every theorem says what its statement says. Three optional patches improve honesty. They are provided as text here and are **not compiled**, so they are UNVERIFIED until someone runs them.

1. **L-P1 (`PvNP.lean` header):** replace "gives a distinguisher with advantage >= density - error" with "the inequality Pr_all[Γ] − Pr_prf[Γ] ≥ (d − e)/D, without denominators; truth tables, PRFs and circuits are not modelled."
2. **L-P2 (`PvNP.lean`):** add a lemma that every gate reads only earlier nodes, e.g. `theorem t2Circuit9_wellFormed : ∀ g ∈ t2Circuit9.zipIdx, refs g.1 < 9 + g.2 := by decide`. This closes the forward-reference gap in the theorem itself. It is a sketch: the exact `zipIdx`/`enum` name depends on the Lean version.
3. **L-P3 (`PvsNP_Round1.lean`):** add the docstring note "`injective_iff_groupPairs` is immediate (take i = g a, j = g b); it does not model the grouped circuit."
