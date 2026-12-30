# 02 — Claim register (Gate 1)

Prepared 2026-12-29. Every mathematical or computational claim found in the files that actually exist, plus placeholder entries for Results A and B, whose source files are missing.

## How to read this register

**Status labels** (one primary label; a second label is added only where it means something different):

| Label | Meaning here |
|---|---|
| PROVED | A complete proof has been reconstructed and checked step by step in this audit. |
| FORMALLY VERIFIED | Lean actually compiled and kernel-checked this exact statement in this audit (Lean 4.33.0, `#print axioms` run). Narrow: covers the Lean statement only. |
| EXPERIMENTALLY TESTED | A program was actually re-run in this audit and gave this output. Not a proof. |
| KNOWN RESULT | Found in the literature, with a source opened during this audit (date given). |
| POTENTIALLY NEW | Not found in a documented literature search. None so far. |
| CONJECTURE | Proposed or believed, not proved. |
| UNVERIFIED | Not yet checked in this audit. For literature claims this means "the citation has not been opened yet", **not** "probably false". |
| INCORRECT | Shown false, or the supporting argument is invalid. |
| INCOMPLETE | Argument has a gap that is not yet closed. |

**Common fields.** To keep the table readable:
- *Definitions and conventions* are listed once in §1 and referred to by code (D1, D2, …).
- *Change history* for every claim is: "2026-12-29 registered in Gate 1 (Round 2)" unless a row says otherwise. No claim text was changed; problems are recorded, not repaired.
- *Original source* uses the manifest IDs: **Doc** = Claude Doc rev 16 (section named), **P1** PvNP.lean, **P2** circ.py, **P3** grid.py, **P4** run_bg.py, **P5** sym4.json, **Dir** = your directive text (used only for Results A/B, whose real sources are missing).
- "Earlier R2 work" = `pvnp/round2_audit/`, written in this thread before your directive was revised; **not yet reviewed by you**. Where a status depends on it, the row says so.

## 1. Definitions and conventions used by the claims

| Code | Definition (as used in the source) |
|---|---|
| D1 | Multitape deterministic TMs over {0,1}; P, NP (verifier form), ≤p Karp reductions, NP-hard, NP-complete (Doc, "Formal definitions"). |
| D2 | coNP, PH, P/poly (Doc). |
| D3 | B2 circuit: fan-in-2 gates computing any of the 16 binary Boolean functions, unbounded fan-out; size = number of gates; C(f) = minimum size (Doc, Phase 2 "Setup"). Wires are **not** counted. |
| D4 | T2_n(x) = 1 iff at least two of x_1…x_n are 1. OR_n, XOR_n, MAJ_n standard. |
| D5 | circ.py model: gates normalised so g(0,0) = 0, non-degenerate, output possibly negated; inputs x_i = bit i of the row index t. |
| D6 | P1 circuit model: gates are only AND/OR; `evalGates` evaluates in list order; a reference to a non-existent gate silently evaluates to `false`. |
| D7 | Natural property: constructive (poly(2^n) time on truth tables), large (≥ 2^(−O(n)) fraction), useful against class C (Doc, Barriers). |
| D8 | Relativization; algebrization with oracle A and low-degree extension Ã (Doc, Barriers). |
| D9 | For Results A/B: SPACE^Ã[O(n)], SIZE^A[O(n)], oracle gates, oracle fan-in, columnsort — **definitions not available**; the original source is missing. |

---

## 2. Results A and B (source files MISSING)

All text in this section comes from your directive, which summarises the claims. It is not the original statement. Nothing here may be audited until the attempt log (and likely `PvsNP_Round1.lean`, `ed_local.py`) are supplied.

| ID | Statement (as paraphrased in Dir) | Assumptions / defs | Original source | Support | Status | Identified problems |
|---|---|---|---|---|---|---|
| A-01 | SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)] for a constructed oracle A with extension Ã. | D9; field, dimension, padding, query-tape conventions unknown | Attempt log PDF — **MISSING** | none available | UNVERIFIED | Exact statement, oracle, and model unknown. |
| A-02 | The circuit construction uses four (oracle) gates and O(n) wires. | D9; gate vs wire counting convention unknown | MISSING | none | UNVERIFIED | — |
| A-03 | A padding function with unique decoding satisfies the needed length inequalities. | unknown | MISSING | none | UNVERIFIED | — |
| A-04 | The multilinear extension used is well defined under the stated field/dimension assumptions. | unknown | MISSING | none | UNVERIFIED | — |
| A-05 | Relation of A-01 to Wilson (1985) and Aaronson–Wigderson (2008); relativization / algebrization consequences. | — | MISSING | none | UNVERIFIED | Wilson (1985) is not cited anywhere in the project's files. |
| B-01 | Element Distinctness has O(n)-size oracle circuits, via columnsort. | D9; oracle fan-in unknown | MISSING (attempt log; probably `ed_local.py`) | none | UNVERIFIED | — |
| B-02 | Statements about columnsort parameters, comparator count, depth, recurrence and base cases. | unknown | MISSING | none | UNVERIFIED | — |
| B-03 | Behaviour when oracle fan-in is restricted to polylog(n). | unknown | MISSING | none | UNVERIFIED | — |
| X-01 | Claims of `e1_pigeonhole.py`, `e2_xorsat.py`, `e2b_extend.py`, `e2b_regular_xorsat.py`, `round1_results.txt`. | unknown | MISSING | none | UNVERIFIED | Contents unknown; no IDs assigned until seen (rule: never merge different claims). |
| X-02 | Every claim in `PvsNP_Round1.lean`. | unknown | MISSING | none | UNVERIFIED | Per your instruction. |

---

## 3. Phase 2 claims (Doc "Phase 2 results", P1–P5)

| ID | Exact statement (source wording, shortened only where marked …) | Assumptions / defs | Source | Supporting proof / experiment | Depends on | Literature connection | Status | Identified problems |
|---|---|---|---|---|---|---|---|---|
| P2-01 | C(T2_2) = 1. | D3, D4 | Doc Result 1 "Evidence" | Trivial (needs ≥ 1 gate; AND works); SAT (P2) | — | — | PROVED | — |
| P2-02 | C(T2_3) = 4. | D3, D4 | Doc Result 1 | SAT search via P2; re-run in earlier R2 work | CODE-01…06 | MAJ_3 = T2_3 | EXPERIMENTALLY TESTED | Lower half (no 3-gate circuit) rests on UNSAT from an encoding with a flawed rule (CODE-05); re-run without the rule gave the same answer (earlier R2 work). Not certified. |
| P2-03 | C(T2_4) = 7. | D3, D4 | Doc Result 1 | SAT via P2 | CODE-01…06 | — | EXPERIMENTALLY TESTED | Same as P2-02. |
| P2-04 | C(XOR_n) = n − 1 for n ≤ 4. | D3 | Doc "Validation" | SAT; also a 2-line proof (n − 1 gates needed to read n variables; a chain of XORs uses n − 1) | — | folklore | PROVED | — |
| P2-05 | C(MAJ_3) = 4. | D3 | Doc "Validation" | SAT | as P2-02 | same function as P2-02 | EXPERIMENTALLY TESTED | Duplicate of P2-02 (MAJ_3 = T2_3); kept separate because the doc states it separately. |
| P2-06 | Over all 32 symmetric 4-input functions the maximum C is 7. | D3 | Doc "Validation"; P5 | SAT via P2; P5 values | CODE-01…06, CODE-11 | — | EXPERIMENTALLY TESTED | P5 producer not recorded. |
| P2-07 | Every 4-input function has C ≤ 7 (attributed to Knuth). | D3 | Doc "Validation" | citation only | — | Knuth TAOCP 4A §7.1.2 | UNVERIFIED | Source not opened in this audit. |
| P2-08 | A 29-gate circuit for T2_12 matches the size Kulikov et al. report for Dunne's construction. | D3 | Doc "Validation" | P3 output | CODE-10 | Kulikov et al., MFCS 2022, arXiv:2102.12579 (Fig. 7: 29 gates for THR²₁₂) | KNOWN RESULT (source opened 2026-12-29) · EXPERIMENTALLY TESTED | — |
| P2-09 | The running-sum circuit for T2_n has exactly 3n − 5 gates. | D3 | Doc Result 1 | counting argument | — | Kulikov et al. 2022 (states 3n − 5 for the naive circuit) | PROVED (for n ≥ 2; formula meaningless for n = 1) | Range n ≥ 2 not stated. |
| P2-10 | A 21-gate circuit computes T2_9, so C(T2_9) ≤ 21. | D3, D4, D6 | Doc Result 1; P1; P3 | Exhaustive evaluation (Lean + Python) | LEAN-02, LEAN-03 | Dunne's construction (via Kulikov et al. 2022) | PROVED · FORMALLY VERIFIED (n = 9 instance, via LEAN-02/03) | — |
| P2-11 | "Conjecture C(T2_n) = 3n − 5 for all n ≥ 2: refuted." | D3 | Doc Result 1 | P2-10 | P2-10 | Already contradicted for large n by Dunne's 2n + o(n) (1984 thesis, as cited by Kulikov et al. 2022) | PROVED (the refutation) · KNOWN RESULT (in substance) | The "conjecture" was a pattern from n ≤ 4, not a literature conjecture; calling it refuted overstates. |
| P2-12 | For all n ≥ 3, C(T2_n) ≤ 2n + 4⌈√n⌉ − 9. | D3, D4 | Doc Result 2 | Written proof; P3 checks n ≤ 20 | P2-09, P2-13 | Dunne (via Kulikov et al. 2022): 2n + o(n) | PROVED (reconstruction: 03 Part II.4) · KNOWN RESULT (asymptotically) | Proof silently needs r ≥ 2 and k ≥ 2 (true for n ≥ 3) — INCOMPLETE as written in Doc, closed in reconstruction. General n not formalised. |
| P2-13 | Grid lemma: ≥ 2 marked cells ⇔ ≥ 2 nonempty rows or ≥ 2 nonempty columns. | cells = (row, col) pairs | Doc Result 2; P1 | Proof; Lean | — | — | PROVED · FORMALLY VERIFIED (LEAN-01) | Link "inputs ↔ cells bijection" is outside Lean. |
| P2-14 | For all n ≥ 2, C(T2_n) ≥ 2n − 3. | D3 (B2 specifically) | Doc Result 3 | Gate-elimination proof | P2-01 | Schnorr 1974 (2n − c for functions with ≥ 3 subfunctions on any 2 variables), as cited by Kojevnikov–Kulikov (CiE 2010; PDF opened 2026-12-29) | PROVED (reconstruction: 03 Part II.5) · KNOWN RESULT (method) | Doc proof omits standard clean-up facts (minimal circuits have no degenerate gates; negations fold into successors) — INCOMPLETE as written, closed in reconstruction. Schnorr's own constant not checked. |
| P2-15 | "A 2019 MPI lecture states 2n − 4 for the same function." | — | Doc Result 3 | none | — | none found | UNVERIFIED | No link; not found. |
| P2-16 | "Razborov–Rudich combinatorial core": Pr_all[Γ] − Pr_prf[Γ] ≥ (d − e)/D under the two hypotheses. | arbitrary lists | Doc Result 4; P1 | Lean | LEAN-04 | Razborov–Rudich 1997 (not opened) | FORMALLY VERIFIED (as an arithmetic statement) | Name overstates content: it is fraction arithmetic, with no truth tables, circuits, PRFs or constructivity. |
| P2-17 | The smallest n with C(T2_n) < 3n − 5 lies in 5…9. | D3 | Doc "Open questions" | P2-03 and P2-10 | P2-03, P2-10 | — | EXPERIMENTALLY TESTED (inherits P2-03) | Lower end rests on an uncertified UNSAT. |
| P2-18 | SAT runs (n = 5, 9 gates; n = 6, 12; n = 7, 15) all hit a 28-minute limit with no answer. | — | Doc "SAT runs" | none saved | P4 | — | UNVERIFIED | No logs, seeds, versions or hardware recorded. |
| P2-19 | "At n = 5 even the 8-gate case for MAJ_5 took over 7 minutes." | — | Doc "SAT runs" | none saved | P2 | — | UNVERIFIED | No log. |
| P2-20 | Conjecture: C(T2_n) ≥ 2n + c√n for some c > 0 in B2. | D3 | Doc "Open questions" | none | — | monotone analogue P2-21 | CONJECTURE | Literature search for B2 not done. |
| P2-21 | Monotone complexity of T2_n is 2n + Θ(√n) (Sergeev). | monotone circuits | Doc "Open questions" | citation | — | I. S. Sergeev, Diskretnaya Matematika 32(1) (2020) 81–109 (abstract opened 2026-12-29) | KNOWN RESULT | Doc gave no year/venue. |
| P2-22 | None of Phase 2 advances P vs NP; T2 is in AC0. | — | Doc Results 1–4 | standard | — | — | PROVED (T2_n is a depth-2 OR of pairwise ANDs) | — |
| P2-23 | Gate elimination is stuck near 5n for explicit functions (Golovnev, Hirsch, Knop, Kulikov). | — | Doc Result 3 | citation | — | "On the limits of gate elimination" (MFCS 2016) — not opened | UNVERIFIED | Venue not given in Doc. |
| P2-24 | The grid idea is Dunne's construction, cited by Kulikov, Slezkin et al.; Round 1's refutation is a re-derivation. | — | Doc Result 1 "Literature" | citation | — | Kulikov et al. 2022 (opened 2026-12-29) | KNOWN RESULT | — |

## 4. Code-level claims (P2–P5)

| ID | Claim | Source | Support | Status | Identified problems |
|---|---|---|---|---|---|
| CODE-01 | Normalising every gate to g(0,0) = 0, with the output possibly negated, is WLOG for B2 size. | P2 docstring (cites Knuth 7.1.2; Kojevnikov–Kulikov–Yaroslavtsev 2009) | Standard argument: push a gate's negation into its readers | PROVED (short argument; citations not opened) | — |
| CODE-02 | The three non-degeneracy clauses exclude exactly the constant-0 gate and the two projections. | P2 | Reading of the clauses | UNVERIFIED (Gate 2) | — |
| CODE-03 | Each gate selects exactly one input pair (cardinality encoding). | P2 | `CardEnc.equals(..., bound=1)` | UNVERIFIED (Gate 2) | — |
| CODE-04 | "Every gate except the last is used by a later gate" is safe for minimum circuits. | P2 | A dead gate can be deleted | PROVED | — |
| CODE-05 | Topological normal form: if gate i+1 does not read gate i, requiring pair(i) < pair(i+1) (code: forbid when `q <= p`) keeps an optimal circuit. | P2 | — | **INCORRECT** as coded | The strict rule rejects every valid ordering of the 4-gate circuit A = x0∨x1, B = x0∧x1, D = A∧x2, out = B∨D (computes T2_3). Only the non-strict rule has the standard lexicographic-swap justification. Earlier R2 work: all Round 1 numbers unchanged with the rule fixed or removed. Separate corrected copy exists (`round2_audit/scripts/circ_fixed.py`); original untouched. Full treatment in Gate 2. |
| CODE-06 | For symmetric f, the first gate may be assumed to read x0, x1. | P2 | Relabel variables | PROVED | — |
| CODE-07 | Every circuit returned by `size` is correct on all inputs. | P2 (`assert`) | Runtime check | EXPERIMENTALLY TESTED (assert passed on all runs) | — |
| CODE-08 | `find_circuit(..., timeout=None)` supports a time limit. | P2 signature | — | **INCORRECT** | Parameter accepted but never used. Any time limit in Round 1 must have come from outside the script. |
| CODE-09 | `t2_chain` uses 3k − 5 gates when the final OR is unused. | P3 docstring | Counting | PROVED (k ≥ 3); k = 2 handled by `t2_any` | — |
| CODE-10 | Grid circuits are correct on every input for n ≤ 20, with the printed sizes. | P3 | Exhaustive check in script | EXPERIMENTALLY TESTED (re-run, identical output) | — |
| CODE-11 | The 32 values in P5, maximum 7. | P5 | Re-run in earlier R2 work under three encodings, identical | EXPERIMENTALLY TESTED | File is not valid JSON (extra `max 7` line); producer not recorded. |
| CODE-12 | Printed column `2n+4sqrt(n)-9` compares the circuit size against the bound. | P3 | — | INCORRECT as a label | Uses √n, not ⌈√n⌉; with √n the bound fails (n = 5: 11 > 9.9). Doc's statement with ⌈√n⌉ is fine. |

## 5. Lean claims (P1)

Compilation and axiom results below were actually obtained in this thread (Lean 4.33.0, commit 5da8a13c, core only). Full audit is Gate 2.

| ID | Lean statement (plain words) | Status | Axioms | Problems / scope |
|---|---|---|---|---|
| LEAN-01 | `grid_lemma` | FORMALLY VERIFIED | none | Abstract grids only. |
| LEAN-02 | `t2Circuit9_size`: list has length 21. | FORMALLY VERIFIED | none | — |
| LEAN-03 | `t2Circuit9_correct`: last gate = [popcount ≥ 2] for all x < 512. | FORMALLY VERIFIED | propext | Under D6 semantics (silent `false` for bad references); separately checked that no gate reads a later gate. Mutation test (last OR → AND) makes Lean reject it. |
| LEAN-04 | `rr_core`: the fraction inequality. | FORMALLY VERIFIED | propext, Quot.sound | Vacuous for empty lists; no RR content (see P2-16). |
| LEAN-05 | `rr_core_exact`. | FORMALLY VERIFIED | propext, Classical.choice, Quot.sound | Conclusion restates hypothesis `hLarge`. |
| LEAN-06 | File header: "a large property that (almost) never holds on pseudorandom truth tables gives a distinguisher with advantage ≥ density − error". | INCORRECT as a description of what is proved | — | No notion of truth table, PRF, distinguisher or running time appears in the Lean statements. |
| LEAN-07 | Doc: "axioms used: propext only" (for the circuit theorems). | FORMALLY VERIFIED for LEAN-03 | — | True for `t2Circuit9_correct`; `rr_core` uses more (all standard). |

## 6. Literature-review claims (Doc, sections before "Phase 2")

Round 1 labels are shown as R1. "Not opened" = the citation has not been checked in this audit, so the claim stays UNVERIFIED regardless of how standard it is (directive rule 14). Sources marked "opened" were checked online on 2026-12-29.

| ID | Statement (shortened) | R1 | Status | Problems / notes |
|---|---|---|---|---|
| LR-01 | Verifier-NP = ∪_k NTIME(n^k). | Theorem | UNVERIFIED (standard) | — |
| LR-02 | P ⊆ NP ⊆ PSPACE ⊆ EXP. | — | UNVERIFIED (standard) | — |
| LR-03 | P ≠ EXP (time hierarchy). | Theorem | UNVERIFIED (standard) | — |
| LR-04 | Hence at least one of those inclusions is strict. | — | PROVED (from LR-02, LR-03) | — |
| LR-05 | ≤p is reflexive and transitive; P is closed downward under it. | — | UNVERIFIED (standard) | — |
| LR-06 | One NP-complete problem in P ⇒ P = NP; one outside P ⇒ P ≠ NP. | Theorem | UNVERIFIED (standard) | — |
| LR-07 | P ⊆ P/poly, so NP ⊄ P/poly ⇒ P ≠ NP. | Theorem | UNVERIFIED (standard) | — |
| LR-08 | Karp–Lipton: NP ⊆ P/poly ⇒ PH collapses to level 2. | Theorem | UNVERIFIED | — |
| LR-09 | Reasonable models simulate each other with polynomial overhead. | Theorem | UNVERIFIED | "Theorem for each pair" — informal. |
| LR-10 | Mathlib has `Turing.TM2` and `Turing.TM2ComputableInPolyTime`. | — | UNVERIFIED | — |
| LR-11 | Cook–Levin: SAT is NP-complete (Cook 1971, Levin 1973). | Theorem | UNVERIFIED (standard) | — |
| LR-12 | Tableau formula has O(T²) clauses, built in poly time. | — | UNVERIFIED | — |
| LR-13 | Oblivious simulation gives O(T log T). | Theorem | UNVERIFIED | No citation given (Pippenger–Fischer is the usual one). |
| LR-14 | SAT ≤p 3-SAT by clause splitting; 3-SAT NP-complete. | Theorem | UNVERIFIED (standard) | — |
| LR-15 | 2-SAT ∈ P and is NL-complete. | — | UNVERIFIED (standard) | — |
| LR-16 | 3-SAT in ≈ O(1.307ⁿ) randomised (Hansen–Kaplan–Zamir–Zwick 2019). | Theorem | KNOWN RESULT (listing opened) | — |
| LR-17 | No 2^{o(n)} algorithm for 3-SAT is known. | — | UNVERIFIED | — |
| LR-18 | ETH and SETH. | Belief | CONJECTURE | — |
| LR-19 | Random 3-SAT: satisfiable a.s. below ≈ 4.267, unsatisfiable above. | (none) | CONJECTURE for k = 3 | Wording reads as proved; it is a prediction. |
| LR-20 | Threshold proved for large k (Ding–Sly–Sun 2015). | Theorem | UNVERIFIED | — |
| LR-21 | MAX-3-SAT better than 7/8 is NP-hard (Håstad 2001). | Theorem | UNVERIFIED | Filed under "PCP theorem"; it is Håstad's theorem. |
| LR-22 | Cook–Levin mechanised in Isabelle (Balbach 2023, AFP). | — | KNOWN RESULT (AFP entry opened; submitted 2023-01-08) | Omits Coq mechanisation (Gäher–Kunze, ITP 2021; seen in search results, not opened). |
| LR-23 | Mathlib has machine models but not Cook–Levin. | — | UNVERIFIED | — |
| LR-24 | Complexitylib states SAT/3-SAT NP-complete with no sorry, axiom audit in CI. | — | KNOWN that the library claims it (Reservoir page opened); the claim itself UNVERIFIED | Now "v1 legacy"; development moved. |
| LR-25 | Parity needs exp(n^{Ω(1/d)}) size at depth d (FSS 1984, Ajtai 1983, Håstad 1986). | Theorem | UNVERIFIED | — |
| LR-26 | AC0[p] cannot compute Mod-q (Razborov 1987, Smolensky 1987). | Theorem | UNVERIFIED | — |
| LR-27 | NEXP ⊄ ACC0 (Williams 2011). | Theorem | UNVERIFIED | — |
| LR-28 | NQP ⊄ ACC0 (Murray–Williams 2018). | Theorem | UNVERIFIED | — |
| LR-29 | Monotone circuits for Clique need exponential size (Razborov 1985, Alon–Boppana 1987). | Theorem | UNVERIFIED | — |
| LR-30 | De Morgan formulas: n^{3−o(1)} (Håstad 1998, Tal 2014). | Theorem | UNVERIFIED | — |
| LR-31 | General circuits: ≈ 3.1n − o(n) for an explicit function (Li–Yang 2022). | Theorem | UNVERIFIED | — |
| LR-32 | S2E ⊄ i.o.-SIZE[2^n/n] (Chen–Hirahara–Ren 2024; Li 2024). | Theorem | UNVERIFIED in this audit (Round 1 says it checked Li's arXiv) | — |
| LR-33 | Even a superlinear lower bound for an NP problem is open. | Open | UNVERIFIED | — |
| LR-34 | Perfect matching (Razborov 1985) and a monotone function in P (Tardos 1988) need superpolynomial monotone circuits. | — | UNVERIFIED | — |
| LR-35 | A superpolynomially-faster SAT algorithm for class C ⇒ NEXP ⊄ C (Williams). | Theorem | UNVERIFIED | Precise hypotheses vary by paper. |
| LR-36 | Williams' method dodges all three classic barriers. | — | UNVERIFIED | — |
| LR-37 | Cook–Reckhow: NP ≠ coNP ⇔ no polynomially bounded proof system. | Theorem | UNVERIFIED | — |
| LR-38 | NP ≠ coNP ⇒ P ≠ NP. | — | UNVERIFIED (standard) | — |
| LR-39 | Exponential lower bounds for resolution (Haken 1985). | — | UNVERIFIED (citation located: TCS 39 (1985) 297–308, DOI 10.1016/0304-3975(85)90144-6; paper not read) | Actual lower bound for one proof system, not a barrier (03 Part III). History: status note added 2026-12-29 (file 03). |
| LR-40 | … for cutting planes (Pudlák 1997). | — | UNVERIFIED | — |
| LR-41 | … for bounded-depth Frege (Ajtai 1988; PBI, KPW 1993). | — | UNVERIFIED | — |
| LR-42 | Superpolynomial bounds for Frege / Extended Frege are open. | — | UNVERIFIED | — |
| LR-43 | Under GRH, VP = VNP over ℂ ⇒ #P/poly = NC/poly (Bürgisser 2000). | Conditional | UNVERIFIED | — |
| LR-44 | Superpolynomial bounds for constant-depth algebraic circuits over large fields (Limaye–Srinivasan–Tavenas 2021). | Theorem | UNVERIFIED | "Large fields" imprecise (char 0 / large char). |
| LR-45 | Occurrence obstructions cannot separate permanent from determinant (Bürgisser–Ikenmeyer–Panova). | Theorem | UNVERIFIED | — |
| LR-46 | One-way functions exist ⇔ K^t mildly hard on average (Liu–Pass 2020). | Theorem | UNVERIFIED | — |
| LR-47 | Non-black-box worst-to-average reductions (Hirahara 2018). | Theorem | UNVERIFIED | — |
| LR-48 | Partial-function MCSP is NP-hard (Hirahara 2022). | Theorem | UNVERIFIED | — |
| LR-49 | NP-hardness of full MCSP is open; black-box proofs would imply new lower bounds (Kabanets–Cai 2000; Murray–Williams 2017). | — | UNVERIFIED | — |
| LR-50 | A natural property useful against P/poly is *equivalent* to an efficient average-case MCSP algorithm. | — | INCOMPLETE (overstated) | Known links exist; "equivalent" in this form is not justified by any cited source. |
| LR-51 | Hardness magnification (Oliveira–Santhanam 2018). | Theorem | UNVERIFIED | Conclusion "NP ⊄ P/poly" to be checked against OS 2018; Chen et al. 2020 (opened) list mostly NC1-type conclusions. History: problem added 2026-12-29 (file 03). |
| LR-52 | Locality barrier (Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam, ITCS 2020). | Theorem | KNOWN RESULT (arXiv:1911.08297 opened 2026-12-29) | Doc overstates: "all known techniques survive such gates" vs paper's "often extend"; oracle fan-in varies by theorem (N^ε, poly(n)). It is an observation about current techniques, not an impossibility theorem. Relevant to Result B. History: updated 2026-12-29 (file 03). |
| LR-53 | NP = existential SO (Fagin 1974). | Theorem | UNVERIFIED | — |
| LR-54 | On ordered structures P = FO(LFP) (Immerman 1982; Vardi 1982). | Theorem | UNVERIFIED | — |
| LR-55 | Weak bounded-arithmetic theories cannot prove strong circuit lower bounds, assuming strong PRGs (Razborov 1995; Krajíček). | Conditional | UNVERIFIED | — |
| LR-56 | TIME[t] ⊆ SPACE[O(√(t log t))] for multitape TMs (Williams 2025). | Theorem | UNVERIFIED in this audit (Round 1 says it checked arXiv 2502.17779) | — |
| LR-57 | Levin's universal search is optimal up to a constant among certifying algorithms; fast iff P = NP. | Theorem | UNVERIFIED | — |
| LR-58 | No symmetric poly-size LP for TSP (Yannakakis 1991). | Theorem | UNVERIFIED | — |
| LR-59 | TSP polytope has no poly-size extended formulation (Fiorini et al. 2012). | Theorem | UNVERIFIED | — |
| LR-60 | Matching polytope has exponential extension complexity (Rothvoss 2014). | Theorem | UNVERIFIED | — |
| LR-61 | Linear-degree SoS cannot refute random 3-XOR/3-SAT (Grigoriev 2001; Schoenebeck 2008). | Theorem | UNVERIFIED | — |
| LR-62 | SDP extension-complexity lower bounds (Lee–Raghavendra–Steurer 2015). | Theorem | UNVERIFIED | — |
| LR-63 | Algebraic proof systems have exponential lower bounds on explicit instances (Beame et al. 1994; Razborov 1998; Ben-Sasson–Impagliazzo). | Theorem | UNVERIFIED | — |
| LR-64 | Mahaney: a sparse NP-complete set ⇒ P = NP. | Theorem | UNVERIFIED | — |
| LR-65 | Ladner: P ≠ NP ⇒ NP-intermediate problems exist. | Theorem | UNVERIFIED | — |
| LR-66 | P = NP would collapse PH to P and rule out one-way functions. | Belief (for implausibility) | UNVERIFIED (the implications are standard theorems) | Mixes theorem (the implications) with belief (implausibility). |
| LR-67 | Woeginger's page lists 100+ claimed proofs, split roughly evenly. | — | UNVERIFIED | — |
| LR-68 | BGS: oracles A, B with P^A = NP^A, P^B ≠ NP^B. | Theorem | UNVERIFIED (citation located: SIAM J. Comput. 4 (1975) 431–442; paper not read) | History: citation note added 2026-12-29 (file 03). |
| LR-69 | Bennett–Gill: P^A ≠ NP^A for a random oracle with probability 1. | — | UNVERIFIED (citation located: SIAM J. Comput. 10 (1981) 96–113) | History: citation note added 2026-12-29 (file 03). |
| LR-70 | IP = PSPACE, MIP = NEXP, PCP are non-relativizing. | — | UNVERIFIED | — |
| LR-71 | Razborov–Rudich: if PRFs in P/poly with 2^{n^ε} security exist, no natural property is useful against P/poly. | Conditional | UNVERIFIED (citation located: JCSS 55(1) (1997) 24–35) | Conditional necessary condition, not a lower bound. History: citation note added 2026-12-29 (file 03). |
| LR-72 | Almost every known circuit lower bound is natural or naturalisable. | — | UNVERIFIED | — |
| LR-73 | Williams' ACC0 proof escapes natural proofs by dropping **largeness**. | — | INCORRECT (likely) | Williams, *Natural Proofs Versus Derandomization*, arXiv:1212.1891 (abstract opened 2026-12-29): NEXP ⊄ C is equivalent to a *constructive* useful property and "largeness is inherent"; the weakened condition is constructivity. Gate 2 to confirm from the full paper. |
| LR-74 | Aaronson–Wigderson: pairs with NP^Ã ⊆ P^A and pairs with NP^A ⊄ P^Ã; algebrizing techniques cannot settle P vs NP or NEXP vs P/poly. | Theorem | UNVERIFIED (citation located: ACM TOCT 1(1) 2009, DOI 10.1145/1490270.1490272) | Direction consistent with AW's definitions (from memory); paper not read. Directly relevant to Result A. History: citation note added 2026-12-29 (file 03). |
| LR-75 | Impagliazzo–Kabanets–Kolokolova (2009) axiomatic algebrization. | — | UNVERIFIED | — |
| LR-76 | Algebraic natural proofs barrier (Forbes–Shpilka–Volk 2018; Grochow–Kumar–Saks–Saraf 2017). | Conditional | UNVERIFIED | — |
| LR-77 | Feasible interpolation fails for Frege under crypto assumptions (Krajíček–Pudlák 1998; Bonet–Pitassi–Raz 2000). | Conditional | UNVERIFIED | — |
| LR-78 | Computing GCT multiplicities is #P-hard in general. | — | UNVERIFIED | No citation given. |
| LR-79 | Barrier-vs-technique table (13 cells of "Blocked/Escapes/Unclear"). | — | CONJECTURE (expert judgement) | Several cells are opinions; each cell is a separate claim to check in Gate 2. |
| LR-80 | Ranking of obstacles; "only Williams' method is known to escape all three". | Speculative | CONJECTURE | — |
| LR-81 | Gaps table: "what is open" column. | Speculative | UNVERIFIED | Each "open" entry must be checked so no solved problem is presented as open. |
| LR-82 | It is open whether P ≠ NP is provable in ZFC. | — | UNVERIFIED | — |

## 7. Claims from project memory notes

| ID | Claim | Status |
|---|---|---|
| MEM-01 | "Phase 2 done: refuted C(T2_n) = 3n − 5 at n = 9 (21 gates, Lean-checked)". | Same as P2-10/P2-11. |
| MEM-02 | "SAT runs n = 5, 6, 7 timed out at 28 min". | Same as P2-18, UNVERIFIED. |

## 8. Counts

| Status | Count (primary label) |
|---|---|
| PROVED | 14: P2-01, P2-04, P2-09, P2-10, P2-11, P2-12, P2-13, P2-14, P2-22, CODE-01, CODE-04, CODE-06, CODE-09, LR-04 (P2-12 and P2-14 only after the gaps noted were closed in 03 Part II) |
| FORMALLY VERIFIED | LEAN-01 … LEAN-05, LEAN-07 |
| EXPERIMENTALLY TESTED | P2-02, P2-03, P2-05, P2-06, P2-17, CODE-07, CODE-10, CODE-11 |
| KNOWN RESULT (source opened) | P2-08, P2-21, P2-24, LR-16, LR-22 |
| CONJECTURE | P2-20, LR-18, LR-19, LR-79, LR-80 |
| INCORRECT | CODE-05, CODE-08, CODE-12, LEAN-06, LR-73 |
| INCOMPLETE | P2-12 and P2-14 as written in the Doc (closed in reconstruction), LR-50 |
| UNVERIFIED | All of §2 (Results A, B and missing files), P2-07, P2-15, P2-18, P2-19, P2-23, and most LR claims |
| POTENTIALLY NEW | none |


## 9. Change log

- 2026-12-29 (Gate 1, file 03 written): citation notes added to LR-39, LR-68, LR-69, LR-71, LR-74; LR-52 upgraded to KNOWN RESULT (source opened) with wording problems; LR-51 problem added. Statuses of P2-09…P2-14 and P2-16 now rest on the reconstructions in `03_MATHEMATICAL_AUDIT.md` Part II (previously on the earlier, unreviewed R2 work). No original file changed.
