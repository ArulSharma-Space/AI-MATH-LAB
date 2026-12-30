# 03 — Mathematical audit (Gate 1, partial)

Prepared 2026-12-29. Covers only material whose source exists in the project. Claim IDs refer to `02_CLAIM_REGISTER.md`.

| Part | Content | State |
|---|---|---|
| I | Result A (oracle / linear space) and Result B (Element Distinctness / columnsort) | **BLOCKED**: sources missing |
| II | Phase 2 results on T2_n (P2-09 … P2-14, P2-16) | Done, 10-step format |
| III | Barrier claims (relativization, algebrization, natural proofs, locality, hardness magnification, cryptographic assumptions, resolution, general circuit lower bounds) | Done |

Source-status vocabulary used here: **opened** = I read the paper or its official abstract during this audit; **located** = I confirmed the bibliographic record (authors, title, venue, year, pages or DOI) but did not read the paper; **from memory** = neither. Only "opened" supports the label KNOWN RESULT for the content. "Located" supports the *citation*, and the *statement* is checked against standard textbook knowledge only.

---

# Part I — Results A and B: blocked

The attempt log PDF, `PvsNP_Round1.lean` and `ed_local.py` are not in the project (see `01`). The only description of these results is the summary in your directive. Under rule 13 I do not reconstruct a proof from a summary, because that would mean auditing my guess of the claim rather than your claim.

What will be checked once the files arrive is listed in `GATE1_AUDIT_PLAN_AND_STATUS.md` §1. The checklist from your directive will be followed item by item.

Two facts are useful to record now because they shape the audit. Neither is a claim about your result.
- **Algebrization reference (located):** S. Aaronson, A. Wigderson, *Algebrization: A New Barrier in Complexity Theory*, ACM Transactions on Computation Theory 1(1), 2009, article pages 1–54, DOI 10.1145/1490270.1490272 (conference version STOC 2008, pp. 731–740). Their framework compares a class with oracle Ã (an extension of A) against a class with oracle A. A statement of the form "SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)]" has exactly that shape, so the audit must check whether it already appears there, or follows from their constructions.
- **Wilson (1985):** cited in your directive. I have **not** located it in this audit. It is not cited anywhere in the project. Its bibliographic record must be checked before it is used.

---

# Part II — Phase 2 results on T2_n

Common definitions (from `02` §1):
- **B2 circuit (D3):** a list of gates, each reading two earlier wires (inputs or gates) and applying any of the 16 functions {0,1}² → {0,1}; unlimited fan-out; size = number of gates (wires not counted); C(f) = minimum size.
- **T2_n (D4):** 1 iff at least two of the n inputs are 1. OR_n: 1 iff at least one is 1.

## II.1 P2-09 — the running-sum circuit has 3n − 5 gates

1. **Statement.** For n ≥ 2 there is a B2 circuit for T2_n with exactly 3n − 5 gates (n ≥ 3), and 1 gate for n = 2.
2. **Definitions.** D3, D4.
3. **Assumptions.** n ≥ 2. The Doc writes "3n − 5" without a range; for n = 1 the value −2 is meaningless.
4. **Proof.** Keep two wires: o_k = OR of y_1…y_k, t_k = T2 of y_1…y_k. Start: o_2 = y_1 ∨ y_2, t_2 = y_1 ∧ y_2 (2 gates). Step k → k+1: t_{k+1} = t_k ∨ (o_k ∧ y_{k+1}) (2 gates), o_{k+1} = o_k ∨ y_{k+1} (1 gate). This is correct because "at least two among the first k+1" means either at least two among the first k, or the new bit is 1 and at least one earlier bit is 1. The final o is never used, so it is skipped. Count: 2 + 2(n − 2) + (n − 3) = 3n − 5 for n ≥ 3. For n = 2, a single AND gate.
5. **Inference check.** Each update is the stated identity; the count is arithmetic. ✓
6. **Missing lemmas.** None.
7. **Counterexample search.** `grid.py`'s `t2_chain` implements this; its outputs agree (P3, CODE-09).
8. **Literature.** Kulikov et al., MFCS 2022, arXiv:2102.12579 (**opened**): "this leads to a circuit of size 3n − 5".
9. **Justified conclusion.** C(T2_n) ≤ 3n − 5 for n ≥ 3.
10. **Not established.** Optimality. Nothing says 3n − 5 is the minimum.

**Status:** PROVED · KNOWN RESULT.

## II.2 P2-13 — the grid lemma

1. **Statement.** Let M be a set of marked cells in a grid (cells = pairs (row, column)). At least two cells are marked ⇔ at least two different rows contain a marked cell, or at least two different columns do.
2. **Definitions.** "Two cells" means two different pairs (r, c) ≠ (r′, c′).
3. **Assumptions.** None beyond that. Rows and columns can be any sets (the Lean version uses arbitrary types).
4. **Proof.** (⇐) Two different rows with a marked cell give two marked cells in different rows, so the cells are different. The same holds for columns. (⇒) Take two different marked cells (r, c), (r′, c′). If r ≠ r′, two rows contain marks. Otherwise r = r′, so c ≠ c′ (the cells differ), and two columns contain marks. ∎
5. **Inference check.** ✓ In (⇒), "the cells differ" is used exactly once, which is correct.
6. **Missing lemmas.** To *use* the lemma for T2_n you also need: placing the n inputs in distinct cells is injective, and empty cells count as unmarked. This step is outside Lean and was not stated in the Doc. It is true by construction.
7. **Counterexamples.** None possible. This is a two-case argument.
8. **Literature.** The row/column idea is Dunne's (via Kulikov et al. 2022, **opened**).
9. **Justified conclusion.** As stated.
10. **Not established.** Nothing about circuit size by itself.

**Status:** PROVED · FORMALLY VERIFIED (`grid_lemma`, compiled earlier in this thread, no axioms; full Lean audit is Gate 2).

## II.3 P2-10 and P2-11 — C(T2_9) ≤ 21, so "C(T2_n) = 3n − 5 for all n" is false

1. **Statement.** (P2-10) Some 21-gate B2 circuit computes T2_9. (P2-11) Hence the statement "C(T2_n) = 3n − 5 for all n ≥ 2" is false, since 3·9 − 5 = 22.
2. **Definitions.** D3, D4. Lean model D6 (AND/OR gates only).
3. **Assumptions.** None beyond the model.
4. **Proof.** Put x0…x8 in a 3 × 3 grid. Row ORs: 3 × 2 = 6 gates. Column ORs: 6 gates. T2 of the 3 row-ORs: 4 gates (II.1 with n = 3). T2 of the 3 column-ORs: 4 gates. Final OR: 1 gate. Total 21. Correct by II.2.
5. **Inference check.** The gate list `t2Circuit9` in `PvNP.lean` has exactly this structure: gates 0–5 are rows, 6–11 columns, 12–15 the row T2, 16–19 the column T2, 20 the output. I checked that every gate reads only inputs or earlier gates, which matters because the Lean evaluator would silently read `false` for a forward reference (D6). ✓
6. **Missing lemmas.** None.
7. **Counterexample search.** Exhaustive: all 512 inputs checked by two independent evaluators (Lean kernel; my separate Python parser). A mutation (last OR → AND) is rejected by Lean, so the check has force. (Run details belong to Gate 2.)
8. **Literature.** Dunne's construction gives 2n + o(n) (1984 PhD thesis, Warwick, as cited by Kulikov et al. 2022, **opened**). The pattern 3n − 5 therefore fails for all large n, which has been known since then. Round 1's "conjecture" was a pattern from n ≤ 4, not a conjecture anyone had published.
9. **Justified conclusion.** C(T2_9) ≤ 21. The circuit is also **monotone** (AND/OR only), so the monotone complexity of T2_9 is also ≤ 21. Round 1 did not state this.
10. **Not established.** The value of C(T2_9). The known range is 15 ≤ C(T2_9) ≤ 21, using II.5. It is also not established whether n = 9 is the *first* n where 3n − 5 fails (see P2-17).

**Status:** P2-10 PROVED · FORMALLY VERIFIED (instance). P2-11 PROVED, KNOWN RESULT in substance, and overstated as "refuting a conjecture".

## II.4 P2-12 — C(T2_n) ≤ 2n + 4⌈√n⌉ − 9 for n ≥ 3

1. **Statement.** As written.
2. **Definitions.** D3, D4; k = ⌈√n⌉, r = ⌈n/k⌉.
3. **Assumptions.** n ≥ 3.
4. **Proof.**
   (a) Fill a grid with k columns row by row. This uses r rows, and every row is nonempty.
   (b) n ≤ k², so n/k ≤ k, so r ≤ k.
   (c) Every column is nonempty because the first row is full (n ≥ k, since k = ⌈√n⌉ ≤ n).
   (d) **r ≥ 2 and k ≥ 2.** For n ≥ 3: k ≥ 2, and r ≥ n/k > n/(√n + 1) ≥ 3/(√3 + 1) ≈ 1.10, so r ≥ 2. *The Doc omits this, and it is needed: the 3m − 5 formula is wrong for m = 1.*
   (e) Row ORs cost n − r gates in total (a row of c cells needs c − 1 gates). Column ORs cost n − k.
   (f) T2 of the r row-ORs costs 3r − 5 gates, and T2 of the k column-ORs costs 3k − 5 (by II.1, using (d)). The final OR costs 1.
   (g) Correctness: by II.2, with empty cells unmarked.
   (h) Total = 2n + 2r + 2k − 9 ≤ 2n + 4k − 9 by (b). ∎
5. **Inference check.** All steps ✓ once (d) is added.
6. **Missing lemmas.** Step (d). Also the injectivity in II.2 item 6.
7. **Counterexample search.** `grid.py` re-run: for n = 3…20 the built size equals 2n + 2r + 2k − 9 and is ≤ the bound. The printed comparison column uses √n instead of ⌈√n⌉; with √n the bound is false at n = 5 (11 > 9.9). That is an error in the script's output label, not in the theorem (CODE-12).
8. **Literature.** Asymptotically Dunne's 2n + o(n) (via Kulikov et al. 2022, **opened**). The exact additive constant −9 is our own arithmetic; I have not seen Dunne's own constant.
9. **Justified conclusion.** The stated bound, and the sharper 2n + 2r + 2k − 9.
10. **Not established.** Optimality. Anything about lower bounds.

**Status:** PROVED (after adding step (d)). INCOMPLETE as written in the Doc. KNOWN RESULT asymptotically.

## II.5 P2-14 — C(T2_n) ≥ 2n − 3 for n ≥ 2

1. **Statement.** As written.
2. **Definitions.** D3 (the full binary basis B2 matters; see step 4b).
3. **Assumptions.** B2; inputs are variables (no constant inputs).
4. **Proof (gate elimination).**
   (a) Base: C(T2_2) = 1 = 2·2 − 3.
   (b) **Clean-up facts (not stated in the Doc).** A minimum circuit has no gate computing a constant, a copy of one input, or the negation of one input. Such a gate could be deleted, with any negation pushed into the gates that read it; B2 is closed under negating a gate's inputs or output. If the deleted gate is the output gate, the negation goes into the gate feeding it. In particular, no gate reads the same variable twice.
   (c) Let n ≥ 3 and take a minimum circuit. Its first gate G reads two different variables x_i, x_j.
   (d) **Claim: x_i or x_j feeds at least two gates.** If both fed only G, the rest of the circuit would see (x_i, x_j) only through G's single bit. The 4 settings of (x_i, x_j) could then produce at most 2 different functions of the other n − 2 variables. But T2_n gives 3 different ones: (0,0) ↦ T2_{n−2}, (0,1) and (1,0) ↦ OR_{n−2}, (1,1) ↦ 1. These differ for every n − 2 ≥ 1: T2 and OR differ on any input with exactly one 1, and OR and the constant 1 differ on the all-zero input. For n = 3 the three functions are 0, x and 1. Contradiction.
   (e) Say x_i feeds two gates H1 ≠ H2. Fix x_i = 0. Each of H1, H2 now depends on one wire only, so it can be deleted (step b). This also works if H2 reads H1, and if either is the output gate (the remaining output wire is a gate, not a variable, because T2_{n−1} with n − 1 ≥ 2 is not a literal).
   (f) T2_n with x_i = 0 is T2_{n−1}. So C(T2_{n−1}) ≤ C(T2_n) − 2.
   (g) Induction: C(T2_n) ≥ 2(n − 1) − 3 + 2 = 2n − 3. ∎
5. **Inference check.** ✓ with step (b) made explicit. Edge cases in (e) checked.
6. **Missing lemmas.** Step (b).
7. **Counterexample search.** Against the exact values: n = 3: 4 ≥ 3; n = 4: 7 ≥ 5 (EXPERIMENTALLY TESTED values P2-02, P2-03). No conflict.
8. **Literature.** This is Schnorr's 1974 method. Schnorr proved 2n − c for every function in which fixing any two variables leaves at least three different subfunctions, which is exactly step (d). Source: C. P. Schnorr, *Zwei lineare untere Schranken für die Komplexität Boolescher Funktionen*, Computing 13 (1974) 155–171, **located** via Kojevnikov–Kulikov (CiE 2010, **opened**). Schnorr's own constant was not checked. The Doc's remark "a 2019 MPI lecture states 2n − 4" (P2-15) remains UNVERIFIED.
9. **Justified conclusion.** C(T2_n) ≥ 2n − 3 in B2.
10. **Not established.** Anything for other bases without re-checking step (b). Anything stronger than 2n − 3. The gap at n = 9 (15 vs 21) stays open.

**Status:** PROVED (after adding step (b)). INCOMPLETE as written in the Doc. KNOWN RESULT (method).

## II.6 P2-16 — the Lean "Razborov–Rudich combinatorial core"

1. **Statement (Lean `rr_core`).** For lists `all`, `prf` and a test Γ: if d·|all| ≤ #Γ(all)·D and #Γ(prf)·D ≤ e·|prf|, then #Γ(prf)·|all|·D + d·|all|·|prf| ≤ #Γ(all)·|prf|·D + e·|prf|·|all|. In fraction form: Pr_all[Γ] − Pr_prf[Γ] ≥ (d − e)/D when both lists are nonempty.
2. **Definitions.** Natural property (D7) in the English text. **None of D7 appears in the Lean statement.**
3. **Assumptions.** None. The lists are arbitrary, so "all lists every truth table" from the docstring is not a hypothesis.
4. **Proof.** Multiply the first hypothesis by |prf| and the second by |all|, then add. ✓
5. **Inference check.** ✓ (the kernel also accepted it).
6. **Missing lemmas for the real theorem.** (i) a definition of truth tables and of a function family computed by small circuits; (ii) a pseudorandom function family and its security definition; (iii) constructivity: Γ decidable in time poly(2^n); (iv) the step "a test with advantage ≥ 1/poly breaks the PRF", which needs a machine model and running-time accounting. None of these is present.
7. **Counterexamples.** With empty lists, the hypotheses and conclusion hold trivially (0 ≤ 0), whatever d, e, D are. So the statement carries no information there.
8. **Literature.** A. Razborov, S. Rudich, *Natural Proofs*, J. Comput. Syst. Sci. 55(1) (1997) 24–35, **located** (Gödel Prize 2007 citation page).
9. **Justified conclusion.** An elementary inequality about two fractions.
10. **Not established.** The natural-proofs barrier, or any part of it involving circuits, randomness or running time.

**Status:** PROVED · FORMALLY VERIFIED (as arithmetic). The Doc's description and the Lean header (LEAN-06) are INCORRECT as descriptions of what is proved.

---

# Part III — Barrier analysis

**Key distinction (your directive).** A *barrier* is a theorem of the form "no proof of type X can establish statement Y". It gives a **necessary condition** on any future proof (the proof must be non-X). It is **not** a lower bound or a separation, and showing that an argument avoids a barrier does not make the argument correct.

**Answer for Round 1 as present in this project:** Round 1 produced **no new lower bound or separation**. Its barrier content is a literature summary plus the arithmetic lemma of II.6. Whether the missing Results A and B claim more is unknown until the files arrive.

| # | Topic | What the Doc claims (IDs) | Correct statement (to my knowledge) | Source status | Kind | Problems found |
|---|---|---|---|---|---|---|
| 1 | Relativization | LR-68 BGS oracles A, B with P^A = NP^A, P^B ≠ NP^B; LR-69 Bennett–Gill random oracle; LR-70 IP = PSPACE etc. non-relativizing | Same. | BGS: T. Baker, J. Gill, R. Solovay, SIAM J. Comput. 4 (1975) 431–442, **located**. Bennett–Gill, SIAM J. Comput. 10 (1981) 96–113, **located** (same listing). Content from standard knowledge. | Necessary condition: a resolution of P vs NP cannot relativize. | None found. |
| 2 | Algebrization | LR-74 pairs (A, Ã) with NP^Ã ⊆ P^A and with NP^A ⊄ P^Ã; consequences for P vs NP and NEXP vs P/poly; LR-75 IKK | Direction of the two oracle statements is consistent with AW's definitions (an inclusion C ⊆ D algebrizes if C^A ⊆ D^Ã; a separation C ⊄ D algebrizes if C^Ã ⊄ D^A). | AW: TOCT 1(1) 2009, DOI 10.1145/1490270.1490272, **located**. Abstract not read. IKK not located. | Necessary condition. | Doc's barrier-table cell "Williams' method escapes algebrization" is a judgement, not a cited theorem. **Directly relevant to Result A**, which must be compared with AW. |
| 3 | Natural proofs | LR-71 RR under PRFs with 2^{n^ε} security; LR-72 almost all known bounds naturalise; LR-73 Williams escapes via largeness | RR as stated. LR-73: Williams (2013) argues the ACC proof yields a property that is useful and large but constructive only in a weaker sense, so constructivity is what is weakened. | RR: JCSS 55(1) 1997, 24–35, **located**. Williams, *Natural Proofs Versus Derandomization*, arXiv:1212.1891, abstract **opened**. | Conditional necessary condition (holds only if strong PRFs exist). | LR-73 likely INCORRECT. The Doc's "large: at least 2^{−O(n)} fraction" matches the usual definition. The Lean "core" does not formalise RR (II.6). |
| 4 | Locality | LR-52 "known lower-bound techniques also work against circuits with small oracle gates, while magnification needs lower bounds that fail against such circuits"; barrier table | Chen et al.: magnification theorems show the problem Q *has* efficient circuits with small-fan-in oracle gates. Lower-bound techniques for weak models *often* extend to such oracle circuits, so direct adaptations are unlikely to work. The oracle fan-in depends on the theorem: up to N^ε (N = 2^n) for the MCSP/Formula-XOR case, and poly(n) for MKtP/AC0-XOR. | L. Chen, S. Hirahara, I. Oliveira, J. Pich, N. Rajgopal, R. Santhanam, *Beyond Natural Proofs: Hardness Magnification and Locality*, ITCS 2020, LIPIcs 151, paper 70, DOI 10.4230/LIPIcs.ITCS.2020.70; arXiv:1911.08297 **opened** (abstract and body summary). | An observation about current techniques ("barrier" in a weaker sense), not an impossibility theorem for all proofs. | Doc's "all known techniques survive such gates" overstates the paper's "often extend". Doc's "small oracle gates" hides that the fan-in differs by theorem. **Directly relevant to Result B** (oracle fan-in, polylog restriction). The audit must check whether Element Distinctness appears in this paper. I have not checked this. |
| 5 | Hardness magnification | LR-51 Oliveira–Santhanam 2018: slightly superlinear bounds for sparse/gap MCSP imply NP ⊄ P/poly | The magnification phenomenon is confirmed by Chen et al.'s abstract. That abstract lists implications such as NQP ⊄ NC1 and NP ⊄ NC1 from specific weak lower bounds. | OS 2018 not located. Chen et al. **opened**. | Conditional implication ("if bound X then separation Y"). Neither X nor Y is proved. | The Doc's specific conclusion "NP ⊄ P/poly" should be checked against OS 2018. Chen et al.'s list mostly gives NC1-type conclusions. |
| 6 | Cryptographic assumptions | LR-71 RR hypothesis "follows from strong enough one-way functions (e.g. factoring Blum integers, discrete log at that level)"; LR-46 Liu–Pass | RR needs PRFs secure against 2^{n^ε}-size adversaries. These follow from one-way functions of matching subexponential hardness, via standard constructions. | Not located (from memory). | Hypothesis of conditional barriers; not a theorem of the project. | Wording fine but unsourced. |
| 7 | Resolution complexity | LR-39 Haken 1985 exponential resolution lower bound; LR-37 Cook–Reckhow; LR-42 Frege/EF open | Haken: the pigeonhole formulas PHP^{n+1}_n need resolution refutations of size exponential in n. | A. Haken, *The intractability of resolution*, Theor. Comput. Sci. 39 (1985) 297–308, DOI 10.1016/0304-3975(85)90144-6, **located**. | **An actual lower bound** for one proof system. It is not a barrier and does not separate P from NP. NP ≠ coNP would need lower bounds for *every* proof system. | Relevant to the missing `e1_pigeonhole.py`: SAT-solver timings on pigeonhole formulas can illustrate Haken's theorem for resolution-based solvers. They cannot show anything about all algorithms, as your directive says. |
| 8 | General circuit lower bounds | LR-31 3.1n − o(n) (Li–Yang 2022); LR-33 superlinear for NP open; P2-14 our 2n − 3 | As stated. | Li–Yang not located in this audit. A search also surfaced a 2026 arXiv preprint, arXiv:2611.30887, titled "A (17/7 − o(1))n Circuit Lower Bound for Binary-Encoded 3-SAT". **Not opened**; listed only as a lead. 17/7 ≈ 2.43 is still linear, so LR-33 would still hold. | Actual lower bounds (linear). | Round 1's 2n − 3 is a lower bound for an AC0 function, below the known 3.1n for explicit functions. It is not new and not relevant to P vs NP. |

### Summary of Part III

- **Necessary conditions (meta-theorems):** relativization (1), algebrization (2), natural proofs (3, conditional on cryptography, 6), and locality (4, about current techniques, not a theorem about all proofs).
- **Conditional implications:** hardness magnification (5).
- **Actual lower bounds:** resolution for pigeonhole (7) and linear general circuit bounds (8). Both are restricted or weak, and none comes from Round 1.
- **Round 1 contributions in this area:** none beyond the literature summary. Four claims were corrected or flagged: LR-73 (likely incorrect), LR-52 wording (overstated), LR-51 conclusion (to check), and LEAN-06 (overstated).

---

# What this file does NOT do

- It does not audit Results A or B.
- It does not re-run code or Lean. Those results are mentioned only where a proof step needs them, and they are Gate 2 material.
- It does not claim any result is new. Nothing here is POTENTIALLY NEW.
