# 02 — Proof audit of Result A and Result B

Audit date: 2026-12-29. Auditor: Claude (Round 2). Every step below was re-derived from scratch, not copied from Round 1.

## Which results these are

Round 1 numbered its results 1 to 4 in the review doc ("Phase 2 results" section). This audit uses:

| Audit name | Round 1 name | Statement |
|---|---|---|
| **Result A** | Result 1 | The pattern C(T2_n) = 3n − 5 fails: C(T2_9) ≤ 21 < 22. |
| **Result B** | Results 2 and 3 | 2n − 3 ≤ C(T2_n) ≤ 2n + 4⌈√n⌉ − 9 (lower bound for n ≥ 2, upper bound for n ≥ 3). |
| Result C (short audit at the end) | Result 4 | The "Razborov–Rudich combinatorial core" lemma in Lean. |

If you meant different results by "A" and "B", tell me and I will redo this file for them.

## Definitions used throughout

- **Boolean function** on n inputs: a rule f that turns every string of n bits into one output bit. There are 2^n input strings.
- **T2_n** ("threshold two"): T2_n(x_1, …, x_n) = 1 exactly when at least two of the x_i are 1.
- **OR_n**: 1 when at least one x_i is 1.
- **Circuit over B2**: a list of gates g_1, …, g_s. Each gate takes two earlier wires (an input variable or an earlier gate) and applies *any* function {0,1}² → {0,1} (AND, OR, XOR, NAND, …, 16 choices). The last gate is the output. Fan-out is unlimited: a wire can feed many gates.
- **C(f)**: the smallest number of gates in a B2 circuit computing f. This is the "size" or "circuit complexity" of f.

These match the definitions in Round 1 and in the literature (Wegener 1987; Jukna 2012; Kulikov et al. 2022 — see 03_LITERATURE_CHECK.md).

---

## Result A — C(T2_9) ≤ 21, so C(T2_n) = 3n − 5 is false at n = 9

### A.1 What exactly is claimed

1. A specific 21-gate circuit computes T2_9.
2. Hence C(T2_9) ≤ 21.
3. Since 3·9 − 5 = 22, the statement "C(T2_n) = 3n − 5 for every n ≥ 2" is false.

Assumptions: the B2 model above; the circuit as written in `PvNP.lean` (`t2Circuit9`).

### A.2 Independent reconstruction

**Step 1 (the grid idea).** Put the 9 inputs in a 3 × 3 grid:

```
x0 x1 x2      row 0
x3 x4 x5      row 1
x6 x7 x8      row 2
```

**Step 2 (grid lemma).** *Claim:* at least two cells contain a 1 ⇔ (at least two *rows* contain a 1) or (at least two *columns* contain a 1).

*Proof.* (⇐) If rows R ≠ R' both contain a 1, those are two different cells, so there are at least two 1s. Same for columns.
(⇒) Take two different cells (r, c) ≠ (r', c') holding 1s. Two different cells differ in their row or in their column (or both). If r ≠ r', two rows contain a 1; otherwise c ≠ c', so two columns contain a 1. ∎

**Step 3 (counting gates).**
- OR of each row: 2 gates per row, 3 rows → 6 gates. Call the results R0, R1, R2.
- OR of each column: 2 gates per column → 6 gates. Call them C0, C1, C2.
- T2 of three bits (a, b, c): T2_3(a,b,c) = (a ∧ b) ∨ ((a ∨ b) ∧ c). That is 4 gates. Do it for (R0,R1,R2) and for (C0,C1,C2) → 8 gates.
- One final OR of the two T2_3 results → 1 gate.

Total 6 + 6 + 8 + 1 = **21**.

**Step 4 (check against the Lean file).** The list `t2Circuit9` has exactly this shape: gates 0–5 are the row ORs, 6–11 the column ORs, 12–15 T2 of the rows, 16–19 T2 of the columns, 20 the final OR. Every gate reads only inputs or earlier gates (checked by `scripts/audit_checks.py`).

**Step 5 (correctness on every input).** Independently re-evaluated in Python on all 2^9 = 512 inputs: correct (see 04). Also compiled in Lean 4.33: `t2Circuit9_correct` is accepted by the kernel (see section 7 of 01 and 04).

### A.3 Gaps, hidden assumptions, possible counterexamples

| # | Issue | Severity | Verdict |
|---|---|---|---|
| A-1 | "C(T2_n) = 3n − 5" was labelled a *conjecture*, but no one in the literature conjectured it. The literature already gives C(T2_n) ≤ 2n + o(n) (Dunne 1984, quoted in Kulikov et al. 2022), which beats 3n − 5 for large n. So this "refutation" knocks down a pattern guessed from n = 2, 3, 4 that was already known to fail. | Presentation | The mathematics is right; calling it a refuted conjecture overstates it. |
| A-2 | The 21-gate circuit uses only AND and OR. So it is also a *monotone* circuit. That is a stronger fact than a B2 circuit, and worth stating. | Missed observation | Not an error. |
| A-3 | The conclusion is only an *upper* bound at n = 9. It does not tell us C(T2_9) exactly; the best lower bound we have is 15 (from Result B). | Scope | Correctly scoped in Round 1. |
| A-4 | Lean's circuit model (`evalGates`) treats a reference to a not-yet-computed gate as `false` instead of rejecting it. If the circuit had a forward reference, Lean would still "check" it under that odd rule. | Model detail | I checked separately that no gate reads a later gate, so this does not affect the result. |
| A-5 | No counterexample possible: the circuit is checked on all 512 inputs by two independent evaluators (Lean kernel, Python). A mutation test (changing the last OR to AND) makes Lean reject it, so the check is not vacuous. | — | Holds. |

**Status of Result A:** PROVED (by explicit construction) · FORMALLY VERIFIED (the n = 9 instance) · KNOWN RESULT in substance (follows from Dunne's construction; the exact 21-gate instance is a direct case of it). Not novel.

---

## Result B — 2n − 3 ≤ C(T2_n) ≤ 2n + 4⌈√n⌉ − 9

### B.1 Upper bound: C(T2_n) ≤ 2n + 4⌈√n⌉ − 9 for n ≥ 3

**Statement and assumptions.** n ≥ 3; B2 model (actually only AND/OR are used, so it also holds for monotone circuits).

**Independent reconstruction.**

1. Let k = ⌈√n⌉ and r = ⌈n/k⌉. Write the inputs row by row into a grid with k columns; this uses r rows, the last row possibly partly empty.
2. *r ≤ k:* because n ≤ k², we get n/k ≤ k, so r = ⌈n/k⌉ ≤ k.
3. *Every row is nonempty:* by definition of r = ⌈n/k⌉.
4. *Every column is nonempty:* the first row is full as long as n ≥ k. Since k = ⌈√n⌉ ≤ n for n ≥ 1, this holds.
5. *r ≥ 2 and k ≥ 2 (needed in step 7; Round 1 did not state this):* for n ≥ 3, k ≥ 2. And r ≥ n/k > n/(√n + 1) ≥ 3/(√3 + 1) ≈ 1.1, so r ≥ 2. (Checked numerically for n = 3…20 in `audit_checks.py` too.)
6. Row ORs: a row with c cells needs c − 1 OR gates, so all rows together need n − r gates. Columns similarly need n − k gates.
7. T2 of m bits (m ≥ 2) with the "running sum" chain needs 3m − 5 gates. *Check:* keep o = "some 1 so far" and t = "two 1s so far". Start with o = y1 ∨ y2, t = y1 ∧ y2 (2 gates). Each new bit y adds t ← t ∨ (o ∧ y) (2 gates) and o ← o ∨ y (1 gate), except the last bit needs no o-update. Total 2 + 2(m − 2) + (m − 3) = 3m − 5 for m ≥ 3, and 1 gate (= 3·2 − 5) for m = 2. For m = 1 the formula gives −2 and is meaningless, which is why step 5 matters.
8. By the grid lemma (A.2 Step 2, which works for any grid, including a ragged last row — empty cells are just never 1), T2_n = T2(row ORs) ∨ T2(column ORs).
9. Total: (n − r) + (n − k) + (3r − 5) + (3k − 5) + 1 = 2n + 2r + 2k − 9 ≤ 2n + 4k − 9. ∎

**Gaps found.**

| # | Issue | Severity |
|---|---|---|
| B-1 | Round 1 did not state that r ≥ 2 and k ≥ 2 are needed for the 3m − 5 formula. True for n ≥ 3 (step 5 above). | Minor gap, now closed. |
| B-2 | The bound is loose: the construction actually gives 2n + 2r + 2k − 9, which is smaller than 2n + 4⌈√n⌉ − 9 whenever r < k (e.g. n = 5: 11 vs 13). | Not an error. |
| B-3 | `grid.py` prints a comparison column `2n+4sqrt(n)-9` using √n, **not** ⌈√n⌉. With plain √n the inequality is false (n = 5: circuit has 11 gates, 2·5 + 4√5 − 9 ≈ 9.9). The doc states ⌈√n⌉ correctly, but the printed column can mislead a reader. | Presentation; fix the script's label. |
| B-4 | The Lean file proves the grid lemma for abstract grids and checks one instance (n = 9). It does **not** prove the general upper bound for all n: there is no Lean definition of circuit size, no general construction, no gate-count proof. | Scope of formalisation. |
| B-5 | `grid.py` checks the built circuits on all inputs only for n ≤ 20 (I re-checked n ≤ 16). For larger n only the proof covers it. | Expected. |

**Status:** PROVED (the argument above is complete) · EXPERIMENTALLY TESTED (n = 3…20) · grid lemma FORMALLY VERIFIED, general bound not formalised · KNOWN RESULT (Dunne 1984 gives 2n + o(n) with this grid trick; the exact constant −9 form is our own arithmetic, not looked up).

### B.2 Lower bound: C(T2_n) ≥ 2n − 3 for n ≥ 2

**Statement and assumptions.** B2 model, unlimited fan-out, inputs are variables only (no constant inputs).

**Independent reconstruction (gate elimination, induction on n).**

*Base case n = 2.* T2_2 = x1 ∧ x2 depends on both variables, so it needs at least one gate; one AND gate works. C(T2_2) = 1 = 2·2 − 3. ✓

*Inductive step, n ≥ 3.* Assume C(T2_{n−1}) ≥ 2(n−1) − 3. Take a circuit for T2_n with the minimum number of gates.

1. *Clean-up facts about a minimal circuit.* No gate computes a constant or a copy/negation of one of its inputs (we could delete it and, in B2, fold the negation into the gates that read it; if it is the output gate, fold the negation into the gate before it). In particular no gate reads the same variable twice. — *Round 1 used this silently; it should be stated.*
2. Let G be the first gate in the list. Its two inputs must be variables, say x_i and x_j with i ≠ j.
3. *Claim: x_i or x_j feeds at least two gates.* Suppose both feed only G. Then the whole circuit sees (x_i, x_j) only through one bit, G's value. So fixing (x_i, x_j) in the 4 possible ways can give at most 2 different functions of the other n − 2 variables. But T2_n gives:
   - (0,0) → T2_{n−2} of the rest,
   - (0,1) or (1,0) → OR_{n−2} of the rest,
   - (1,1) → the constant 1.
   For n − 2 ≥ 1 these three are different (T2_{n−2} and OR_{n−2} differ on an input with exactly one 1; OR_{n−2} and 1 differ on the all-zero input; for n = 3, T2_1 is the constant 0, OR_1 is x, and 1 — still three different). 3 > 2, contradiction. ✓
4. Say x_i feeds two different gates H1 and H2. Set x_i = 0. Each of H1, H2 now depends on only one wire, so it computes a constant, a copy, or a negation of that wire. Delete both, and fold any negation into the gates that read them (allowed in B2). We get a circuit with at most s − 2 gates.
5. With x_i = 0, T2_n becomes exactly T2_{n−1} of the remaining variables. So C(T2_{n−1}) ≤ C(T2_n) − 2.
6. Hence C(T2_n) ≥ C(T2_{n−1}) + 2 ≥ 2(n−1) − 3 + 2 = 2n − 3. ∎

**Edge cases I checked.**
- *H2 reads H1.* After setting x_i = 0, H1 is a function of its other input; H2 is a function of H1 only. Both still go. ✓
- *H1 or H2 is the output gate.* Then the output becomes (possibly the negation of) another wire. That wire is a gate (not a variable, since T2_{n−1} with n − 1 ≥ 2 is not a single literal), so the negation folds into that gate. ✓
- *Deleting a gate that became constant* can only make further gates simplify; it never increases size. ✓

**Gaps found.**

| # | Issue | Severity |
|---|---|---|
| B-6 | The clean-up facts (step 1) and the "fold the negation" step are used but not stated in Round 1. They are standard and true for B2. The folding step uses the fact that the basis is closed under negating a gate's inputs and output; for other bases (for example circuits with separate, counted NOT gates) it needs re-checking, so the proof as written is basis-specific. | Minor; now stated. |
| B-7 | Round 1 said "A 2019 MPI lecture states 2n − 4 for the same function." I could not find or check that lecture. | UNVERIFIED reference; remove or give a link. |
| B-8 | The lower bound is far from the upper bound: at n = 9 we only know 15 ≤ C(T2_9) ≤ 21. | Scope. |
| B-9 | Nothing about the lower bound is formalised in Lean. | Scope. |

**Status:** PROVED (complete after the clean-up facts are stated) · not formally verified · KNOWN RESULT: this is a special case of Schnorr's 1974 theorem (2n − c lower bound for any function where fixing any two variables leaves at least three different subfunctions — exactly the property in step 3). Reference: C. P. Schnorr, *Zwei lineare untere Schranken für die Komplexität Boolescher Funktionen*, Computing 13 (1974) 155–171, as cited by Kojevnikov–Kulikov. I have not read Schnorr's paper itself, so I cannot confirm the exact constant he states.

### B.3 Experimental cross-check

Exact values (from a SAT solver, see 04): C(T2_2) = 1, C(T2_3) = 4, C(T2_4) = 7. Lower bound gives 1, 3, 5 — consistent. Upper bound (n ≥ 3) gives 5, 7 — consistent. No counterexample.

---

## Result C (Round 1 "Result 4") — the Lean "Razborov–Rudich core"

**What the Lean theorem says, in plain words:** for any two lists of objects and any yes/no test Γ, if Γ is true on at least a d/D fraction of the first list and at most an e/D fraction of the second, then the difference of the two fractions is at least (d − e)/D. Written with multiplication instead of division.

**Audit.**
- The proof is correct and the Lean kernel accepts it (axioms: propext, Quot.sound; `rr_core_exact` also uses Classical.choice via `simp`). No `sorry`.
- But it is **elementary arithmetic** about fractions: "if a ≥ d/D and b ≤ e/D then a − b ≥ (d − e)/D". It contains nothing specific to Razborov–Rudich: no truth tables, no circuits, no pseudorandom functions, no running-time ("constructivity") condition. The lists are arbitrary — the docstring says `all` lists "every truth table once", but the Lean statement does not require that. With empty lists the theorem is vacuously true (checked).
- `rr_core_exact` is even weaker: its conclusion repeats its hypothesis `hLarge` and adds "Γ is false on every element of prf ⇒ count is 0".

**Status:** FORMALLY VERIFIED (as stated) · KNOWN (trivial arithmetic). Calling it the "combinatorial core of Razborov–Rudich" overstates it. The actual Razborov–Rudich theorem is not formalised here.

---

## Summary

| Result | Proof correct? | Gaps | Formal status | Literature |
|---|---|---|---|---|
| A: C(T2_9) ≤ 21 | Yes | "Conjecture" framing overstated | n = 9 instance formally verified | Follows from Dunne (1984) |
| B upper: ≤ 2n + 4⌈√n⌉ − 9 | Yes | r, k ≥ 2 unstated; misleading √n column in grid.py | Only grid lemma + n = 9 | Dunne's construction |
| B lower: ≥ 2n − 3 | Yes | Clean-up facts unstated; unverified "2n − 4" remark | None | Special case of Schnorr (1974) |
| C: RR "core" | Yes | Name overstates content | Verified, but trivial | Not the RR theorem |

None of these results advances P vs NP. T2_n is in AC0 (constant-depth, polynomial-size circuits), far below anything relevant to NP.
