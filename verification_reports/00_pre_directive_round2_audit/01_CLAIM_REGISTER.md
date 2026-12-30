# 01 — Claim register

Every mathematical claim made in Round 1, with its assumptions and its verification status after this audit.

**Sources audited:** the review doc "P versus NP: literature review and barriers" (https://claude.ai/artifact/2CP3tdAjfGYRWp7Ad1XWBu, including its "Phase 2 results" section); `PvNP.lean`; `circ.py`; `grid.py`; `run_bg.py`; `sym4.json` (all in `pvnp/`). There is no separate "attempt log" file in the project; the Phase 2 section and the "SAT runs at n = 5 to 7" paragraph of the doc serve as the log.

## Labels

| Label | Meaning in this audit |
|---|---|
| **PROVED** | I have a complete proof written out (in 02) and checked it step by step. |
| **FORMALLY VERIFIED** | Lean 4.33 accepted it with no `sorry`; I re-ran Lean myself and printed the axioms. Applies only to the exact Lean statement, which may be narrower than the English claim. |
| **EXPERIMENTALLY TESTED** | A program I re-ran gave this answer on the stated cases. Evidence, not proof (unless the test is exhaustive and the program itself is trusted). |
| **CONJECTURE** | Stated as believed or proposed, not proved. |
| **KNOWN RESULT** | Already in the literature; I give a source I checked online, or mark "(from memory)" where I did not check it this round. |
| **UNVERIFIED** | Neither proved, tested, nor confirmed by a source in this audit. |

Several labels can apply at once.

---

## Part 1 — Round 1 original work (Phase 2)

| ID | Claim | Assumptions | Status after audit | Notes |
|---|---|---|---|---|
| R1 | The circuit `t2Circuit9` has 21 gates. | Gate = list entry. | FORMALLY VERIFIED · EXPERIMENTALLY TESTED | `t2Circuit9_size`, no axioms. |
| R2 | `t2Circuit9` computes T2_9 on all 512 inputs. | Semantics of `evalGates`. | FORMALLY VERIFIED · EXPERIMENTALLY TESTED · PROVED | Axiom: propext only. Python re-check agrees. Mutation test: Lean rejects a broken circuit. |
| R3 (= **Result A**) | C(T2_n) = 3n − 5 fails at n = 9. | B2 model. | PROVED · KNOWN RESULT in substance | Follows from Dunne's 2n + o(n) construction. The "conjecture" was a pattern from n ≤ 4, not a literature conjecture (02, A-1). |
| R4 | Grid lemma: ≥ 2 marked cells ⇔ ≥ 2 nonempty rows or ≥ 2 nonempty columns. | Cells = pairs (row, column). | PROVED · FORMALLY VERIFIED | `grid_lemma`, no axioms. The link "inputs ↔ cells is a bijection" is outside Lean. |
| R5 (= **Result B, upper**) | C(T2_n) ≤ 2n + 4⌈√n⌉ − 9 for n ≥ 3. | B2 (in fact monotone). Needs r, k ≥ 2 (unstated, true). | PROVED · EXPERIMENTALLY TESTED (n = 3…20) · KNOWN RESULT (Dunne) | General n not formalised. Exact constant is our own arithmetic. |
| R6 (= **Result B, lower**) | C(T2_n) ≥ 2n − 3 for n ≥ 2. | B2; minimal circuit has no degenerate gates (unstated, true). | PROVED · KNOWN RESULT (special case of Schnorr 1974) | Not formalised. |
| R7 | C(T2_2) = 1, C(T2_3) = 4, C(T2_4) = 7. | SAT encoding in `circ.py` is correct and complete. | EXPERIMENTALLY TESTED | Reproduced with Round 1's encoding **and** with a corrected encoding (see R12). Not machine-certified (no UNSAT proof file). |
| R8 | C(XOR_n) = n − 1 for n ≤ 4; C(MAJ_3) = 4. | Same. | EXPERIMENTALLY TESTED · KNOWN RESULT | XOR: n − 1 is trivial (a function of n variables needs ≥ n − 1 gates). MAJ_3 = 4 (from memory: Knuth TAOCP 4A §7.1.2). |
| R9 | Over all 32 symmetric 4-input functions the max of C is 7, "matching Knuth's bound that every 4-input function costs at most 7". | Same. | EXPERIMENTALLY TESTED (all 32 values reproduced exactly) · KNOWN RESULT for "≤ 7" (from memory, Knuth) | Matching an upper bound is a weak validation: it only shows nothing exceeded 7. |
| R10 | The 29-gate circuit for T2_12 matches Kulikov et al.'s size for Dunne's construction. | — | EXPERIMENTALLY TESTED · KNOWN RESULT | Checked: Kulikov et al. (MFCS 2022, arXiv 2102.12579) show a 29-gate Dunne-style circuit for THR²₁₂. |
| R11 | The smallest n with C(T2_n) < 3n − 5 lies in 5…9. | R7 at n = 4, R3 at n = 9. | PROVED given R7 | Depends on C(T2_4) = 7, which is EXPERIMENTALLY TESTED only. See 04 for new runs. |
| R12 | `circ.py`'s symmetry-breaking ("topological normal form: require pair(i) < pair(i+1)") keeps at least one optimal circuit for every function. | — | **INCORRECT as stated** | The strict "<" rejects every ordering of a valid 4-gate T2_3 circuit (02/04). Correct rule is "≤" (non-strict). In all reproduced cases the answers did not change, but any UNSAT ("no circuit with s gates") result from the strict version is not trustworthy on its own. |
| R13 | Gate normalisation (every gate has g(0,0) = 0, output may be negated) loses no generality. | B2. | KNOWN RESULT (Kojevnikov–Kulikov–Yaroslavtsev 2009, from memory) · PROVED (easy: push negations forward) | Fine. |
| R14 | "No dead gates" constraint is safe. | Minimal circuits. | PROVED (a gate nobody reads can be deleted) | Fine. |
| R15 | Symmetric-function rule "first gate reads x0, x1". | f symmetric. | PROVED (relabel variables) | Fine. |
| R16 | SAT runs at n = 5, 6, 7 timed out (28 min). | — | UNVERIFIED (no logs saved) | Re-run with corrected encoding; see 04. |
| R17 | "A 2019 MPI lecture states 2n − 4 for the same function." | — | UNVERIFIED | No link given; I could not find it. |
| R18 | Rr_core: Pr_all[Γ] − Pr_prf[Γ] ≥ (d − e)/D under the two hypotheses. | Arbitrary lists. | FORMALLY VERIFIED · PROVED | Elementary arithmetic; not the Razborov–Rudich theorem (02, Result C). |
| R19 | `rr_core_exact`. | — | FORMALLY VERIFIED | Conclusion restates a hypothesis; near-trivial. |
| R20 | Conjecture: C(T2_n) ≥ 2n + c√n for some c > 0 in B2. | — | CONJECTURE | Monotone analogue (2n + Θ(√n)) is KNOWN: Sergeev 2020. Open in B2 as far as I found. |
| R21 | "None of this advances P vs NP." | — | Agreed | T2_n is in AC0. |
| R22 | "Lean theorems: axioms used: propext only" (for t2Circuit9_correct). | — | FORMALLY VERIFIED (re-printed) | `rr_core` also uses Quot.sound; `rr_core_exact` also Classical.choice. All standard. |

---

## Part 2 — Literature-review claims (doc sections before "Phase 2")

These are claims about other people's theorems. Round 1 labelled them [Theorem], [Conditional], [Belief], [Speculative]. I did not re-prove them; "KNOWN RESULT ✓ checked" means I confirmed the source online this round, "KNOWN RESULT (from memory)" means it matches standard textbook knowledge but I did not re-check the source.

| ID | Claim (shortened) | Status | Notes |
|---|---|---|---|
| L1 | Definitions of P, NP, reductions, NP-completeness; P ⊆ NP ⊆ PSPACE ⊆ EXP; P ≠ EXP. | KNOWN RESULT (from memory) | Standard (Sipser; Arora–Barak). |
| L2 | If one NP-complete problem is in P then P = NP, and conversely. | KNOWN RESULT (from memory) | Standard. |
| L3 | NP ⊄ P/poly ⇒ P ≠ NP; Karp–Lipton. | KNOWN RESULT (from memory) | Standard. |
| L4 | Mathlib has `Turing.TM2ComputableInPolyTime`. | KNOWN (from memory) | Not re-checked; Mathlib not installable here. |
| L5 | Cook–Levin; O(T log T) via oblivious simulation; 3-SAT NP-complete; 2-SAT in P, NL-complete. | KNOWN RESULT (from memory) | Standard. |
| L6 | 3-SAT in ≈ O(1.307^n) (Hansen–Kaplan–Zamir–Zwick 2019). | KNOWN RESULT ✓ checked | STOC 2019, "Faster k-SAT algorithms using biased-PPSZ". |
| L7 | ETH, SETH. | CONJECTURE | Correctly labelled [Belief]. |
| L8 | Random 3-SAT threshold ≈ 4.267; proved for large k (Ding–Sly–Sun). | 4.267: CONJECTURE (physics prediction) · large-k: KNOWN RESULT (from memory) | The doc's wording "almost surely satisfiable below about 4.267" reads as proved for k = 3; it is not. |
| L9 | MAX-3-SAT 7/8 hardness (Håstad 2001). | KNOWN RESULT (from memory) | The doc files it under "PCP theorem"; it is Håstad's theorem, built on PCP. |
| L10 | Cook–Levin mechanised in Isabelle (Balbach 2023). | KNOWN ✓ checked | AFP entry "The Cook-Levin theorem", submitted 2023-01-08. Round 1 missed an earlier Coq mechanisation (Gäher–Kunze, ITP 2021). |
| L11 | Complexitylib (Lean 4) states SAT, 3SAT NP-complete with no sorry, axiom audit in CI. | KNOWN that the library *claims* this ✓ checked; the claim itself UNVERIFIED | Reservoir page confirms the claim; now a "v1" legacy repo, development moved to `cslib-community/complexitylib`. Needs Lean v4.35-rc3 + Mathlib; not built here. |
| L12 | Circuit lower-bound table (AC0 parity, AC0[p], ACC0, monotone, formulas n^{3−o(1)}, 3.1n − o(n) Li–Yang 2022, S2E near-maximum 2024). | KNOWN RESULT (from memory; S2E and Williams 2025 were checked in Round 1) | All match standard references. |
| L13 | Superlinear lower bound for an NP problem is open. | KNOWN (open problem) | Correct as far as I know. |
| L14 | Williams' algorithmic method: faster SAT for class C ⇒ NEXP ⊄ C. | KNOWN RESULT (from memory) | Correct in spirit; precise hypotheses differ by paper. |
| L15 | "Escapes [natural proofs]: drop largeness (Williams' ACC0 proof … is not large)". | **Likely inaccurate** | Williams, "Natural proofs versus derandomization" (STOC 2013, arXiv 1212.1891) shows NEXP ⊄ C is *equivalent* to a constructive property useful against C, and says "largeness is inherent in many proof techniques" while constructivity is what such proofs weaken. So the escape is better described as weakening constructivity, not largeness. |
| L16 | Proof complexity: Cook–Reckhow; resolution, cutting planes, bounded-depth Frege bounds. | KNOWN RESULT (from memory) | Standard. |
| L17 | VP vs VNP, Bürgisser GRH conditional; LST 2021; GCT no-occurrence (BIP). | KNOWN RESULT (from memory) | "Large fields" for LST is loose: the 2021 result is for characteristic 0 / large characteristic. |
| L18 | Meta-complexity: Liu–Pass 2020; Hirahara 2018, 2022; Kabanets–Cai; Murray–Williams 2017. | KNOWN RESULT (from memory) | Fine. |
| L19 | "A natural property useful against P/poly is *equivalent* to an efficient algorithm for MCSP on average". | Imprecise | Known connections exist (e.g. Carmosino–Impagliazzo–Kabanets–Kolokolova 2016, from memory) but "equivalent" overstates it. |
| L20 | Hardness magnification (Oliveira–Santhanam 2018); locality barrier (Chen et al. ITCS 2020). | KNOWN RESULT (Round 1 checked the ITCS paper) | Fine. |
| L21 | Fagin; Immerman–Vardi; Razborov 1995 bounded arithmetic. | KNOWN RESULT (from memory) | Fine. |
| L22 | Williams 2025: time t in O(√(t log t)) space. | KNOWN RESULT (Round 1 checked arXiv 2502.17779) | Fine. |
| L23 | Levin universal search; LP/SDP extension-complexity bounds (Yannakakis, Fiorini et al., Rothvoss, LRS); SoS (Grigoriev, Schoenebeck); Mahaney; Ladner. | KNOWN RESULT (from memory) | Fine. |
| L24 | Woeginger's page lists 100+ claimed proofs, "split roughly evenly". | UNVERIFIED | Not re-checked. |
| L25 | Barriers: BGS, Bennett–Gill, RR, Aaronson–Wigderson, IKK, algebraic natural proofs, GCT no-go, bounded arithmetic, feasible interpolation. | KNOWN RESULT (from memory) | I checked the direction of the Aaronson–Wigderson oracle statements against their definitions; Round 1 has them the right way round. |
| L26 | Barrier/technique table and "strongest obstacles" ranking. | CONJECTURE / opinion | Round 1 correctly labelled these [Speculative]. Some cells ("Unclear") are judgement calls. |
| L27 | Gate elimination is stuck near 5n (Golovnev–Hirsch–Knop–Kulikov). | KNOWN RESULT (from memory) | "On the limits of gate elimination", MFCS 2016 / JCSS 2018. |

## Summary counts (Part 1)

- PROVED: R2–R6, R11 (conditional on R7), R13–R15, R18
- FORMALLY VERIFIED: R1, R2, R4, R18, R19, R22 — all narrow; nothing about general n, lower bounds, or SAT results
- EXPERIMENTALLY TESTED only: R7, R8, R9, R10
- INCORRECT: R12 (SAT symmetry-breaking rule)
- UNVERIFIED: R16, R17
- CONJECTURE: R20
- No claim of a P vs NP resolution was made in Round 1, and none is made here.
