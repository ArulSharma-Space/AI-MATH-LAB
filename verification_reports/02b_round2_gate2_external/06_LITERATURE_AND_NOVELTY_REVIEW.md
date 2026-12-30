# 06 — Literature and novelty review (Gate 2)

Prepared 30 Dec 2026: draft about 01:05–01:50 UTC; verification pass from 05:15 UTC (10:45 IST), in which the sources marked O below were re-opened and S2, S5, S6 and S14 corrected. Gate 2, item 3. Ends with the Gate 2 completion decision, the research state record and a continuation instruction.

**Bottom line.**

- **Result A is a known result, not folklore-by-default.** Its barrier conclusion follows by padding from Aaronson–Wigderson's Theorem 5.6, which gives NTIME^Ã(2ⁿ) ⊂ SIZE^A(n) (2008/2009, opened). The multilinear-extension version follows from Chen–Hu–Ren's Theorem 5, BPE^Ã ⊆ SIZE^A[O(n)] (ITCS 2026, opened). Round 1's "no write-up found" missed both.
- **Result B's Proposition B is a routine use of known sorting techniques.** Its corollary about the 2026 Element Distinctness claim is at most a minor, conditional observation (category D). The claim's key length was checked: OpenAI's D_w uses 2^w words of 2w bits, which matches Result B's regime.
- **The "missing earlier review" is found.** It is the Advanced Research report produced earlier in this chat (`00_EARLIER_REVIEW_EXTRACT.md`).
- **One Gate 1 verdict is reversed.** LR-73 ("Williams' ACC0 proof escapes natural proofs by dropping largeness") is consistent with Williams' abstract, so Gate 1's INCORRECT flag is withdrawn. Gate 1 read the abstract's "largeness is inherent" as Williams' claim; in the abstract it is part of a heuristic view that the paper argues against. The specific claim that the ACC0 proof is "not large" is not in the abstract and stays G.
- **Wilson's "2n + o(n)" constant is confirmed** by his 1985 abstract.
- **Nothing reviewed is POTENTIALLY NEW as a theorem.**

## 1. Classification scale and evidence grades

**The A–G scale.** The directive's own definitions of A–G were not supplied in this workspace. The scale below is reconstructed from Gate 1's usage ("B/C, a known technique with a new presentation"; "D (potentially new observation)"). If the directive defines it differently, map the letters before use.

| Category | Meaning |
|---|---|
| **A** | Known result: the statement, or a stronger one that implies it directly, is in the literature |
| **B** | Known technique, routine instance: the exact statement was not found, but it is a straightforward application of a published method (folklore level) |
| **C** | Re-derivation, formalisation or computation of known material (new proof write-up, Lean file, reproduced or computed values) |
| **D** | Potentially new observation: minor, not found after a documented search, interest depends on context |
| **E** | Potentially new result: substantive and not found after a documented search |
| **F** | Incorrect, refuted or overstated as written |
| **G** | Cannot be classified: source missing or unopened, claim contested, or unverifiable as stated |

**Evidence grades.**

| Grade | Meaning |
|---|---|
| **O** | Opened: the paper, its abstract or its official page was read in Gate 1 or Gate 2 |
| **L** | Located: the bibliographic record was confirmed only |
| **S** | Secondary: known only through another author's paper, a repository, news or an aggregator |
| **M** | Memory: from the auditor's knowledge, not opened |

**Rule.** Category A, B or C is final only with grade O. With L, S or M the category is provisional, marked "(prov.)". "Not found" is never evidence of novelty.

## 2. Sources opened or located in Gate 2

| # | Source | Grade | What was checked |
|---|---|---|---|
| S1 | S. Aaronson, A. Wigderson, *Algebrization: A New Barrier in Complexity Theory*, author PDF ([scottaaronson.com/papers/alg.pdf](https://www.scottaaronson.com/papers/alg.pdf)); ACM TOCT 1(1) 2009, DOI 10.1145/1490270.1490272 | O | Def. 2.2 (an extension must agree with A on Boolean points and have multidegree ≤ c for all m, F); Def. 2.3 (an inclusion C ⊆ D algebrizes if C^A ⊆ D^Ã; a separation C ⊄ D algebrizes if C^Ã ⊄ D^A, for all A, Ã); **Theorem 5.6: there exist A, Ã with NTIME^Ã(2ⁿ) ⊂ SIZE^A(n)**, and by padding NEXP^Ã ⊂ P^A/poly; the PromiseMA versus NP sentence. Not read: the definition of SIZE^A (size measure, fan-in); the query-tape convention for space classes (the paper distinguishes C^A from C^A[poly]). ECCC copy unavailable (503). |
| S2 | L. Chen, Y. Hu, H. Ren, *New Algebrization Barriers to Circuit Lower Bounds via Communication Complexity of Missing-String*, ITCS 2026, LIPIcs 362, paper 37 ([PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/LIPIcs.ITCS.2026.37/LIPIcs.ITCS.2026.37.pdf); [arXiv:2511.14038](https://arxiv.org/abs/2511.14038)) | O (via a reading tool's paraphrase) | **Theorem 5: BPE^Ã₂ ⊆ SIZE^A₂[O(n)], Ã₂ multilinear**, stated with no "infinitely often" qualifier; Theorem 3: PostBPE has linear-size circuits infinitely often; half-exponential for E and Rob-MA_E; same algebrization definition as S1; cites Wilson (P^NP linear-size). Caveats: size measure not displayed; the text was read through a tool that returns a model's summary, not the raw PDF. |
| S3 | C. B. Wilson, *Relativized circuit complexity*, JCSS 31(2) (1985) 169–181, DOI 10.1016/0022-0000(85)90040-6; FOCS 1983 version DOI 10.1109/SFCS.1983.66 ([abstract](https://datalearner.com/academic/journal-papers/0022-0000/volumes-and-issues/107/paper-detail/111939)) | O (abstract) | An oracle B relative to which Δ₂^P (= P^NP) has **2n + o(n)** size circuits; an oracle D relative to which P has 2n + o(n) circuits but R does not have n^k circuits. |
| S4 | S. Aaronson, *Oracles Are Subtle But Not Malicious*, [arXiv:cs/0504048](https://arxiv.org/abs/cs/0504048) | O | Oracle relative to which PP has linear-size circuits; says Wilson gave such worlds for NP and P^NP |
| S5 | F. T. Leighton, *Tight Bounds on the Complexity of Parallel Sorting*, IEEE Trans. Computers C-34(4) (1985) 344–354, DOI 10.1109/TC.1985.5009385; MIT LCS TM-272 ([record](https://scilit.com/publications/8d7de78a209aa8d1fb923d9854dc5980)) | L, abstract O | Bibliographic record and abstract only. **The abstract does not mention columnsort**, so attributing columnsort to this paper rests on memory (M). Its conditions were not read from it. |
| S6 | CLRS Problem 8-7, columnsort ([solution page](https://walkccc.me/CLRS/Chap08/Problems/8-7/)) | O (statement only) | States the conditions (r even, s ∣ r, r ≥ 2s²), the 8 steps and the 0-1 sorting lemma, and asks the reader to prove correctness. The solution is removed on that page, so **no proof of columnsort was read**. |
| S7 | R. Williams, *A Simpler Superlinear Circuit Lower Bound for Linear Space*, 13 Dec 2026 ([PDF](https://people.csail.mit.edu/rrw/ai-findings/superlinear-circuits-simpler.pdf)) | O | Theorem 1: U_n ∈ SPACE[O(n)] needs Ω(n(log n)^{1/88}) gates (fan-in 2); Theorem 4: ATIME[O(n)] variant; cites [Ope26c] for ED with no key length; no discussion of relativization, algebrization or natural proofs; author's disclaimers ("AI artifacts"). Unrefereed. |
| S8 | OpenAI, *The matrix multiplication exponent is nine fourths*, 24 Nov 2026, Theorem 2.2 (tensor-network volume bound for list distinctness) | S | **Not opened.** Located through S9–S11, [news](https://thenewstack.io/openai-matrix-multiplication-exponent/) and S7. Unrefereed. |
| S9 | D. Weis, [list-distinctness-circuits](https://github.com/danielweis/list-distinctness-circuits) (GitHub) | O (repo page) | Corollary Ω(N(log N)^σ) for `elementDistinctness (2^w) (2w)`, N = 2w·2^w; Lean version "exceeds c·N for every c" using CSLib and Complexitylib; OpenAI's Theorem 2.2 formalised in OpenAI's Lean (4.34.1); the circuit-to-tensor-network translation **not** stated as formalised |
| S10 | D. Bhattacharjee, *Superlinear Circuit Lower Bounds for Element Distinctness*, preprints.org 202611.0576 v4 (2 Dec 2026) ([page](https://www.preprints.org/manuscript/202611.0576/v4)) | O (partial; long page, sections 3.4 and 14 partly unread) | Words of **2w bits**, 2^w words; Ω(N(log N)^σ) gates, fan-in 2; cites "[120, Theorem 2.2]"; barrier sections present; no oracle-gate result found in the parts read. Unrefereed, single author. |
| S11 | [Neoteo explainer](https://www.neoteo.com/en/what-openais-element-distinctness-proof-claims) on OpenAI's D_w | S | 2^w words, each 2w bits, n_w = 2w·2^w |
| S12 | [Wikipedia, Element distinctness problem](https://en.wikipedia.org/wiki/Element_distinctness_problem) | S | Superlinear bound "as a corollary" of OpenAI's November 2026 tensor-network theorem; no key length; sources are news and a preprint |
| S13 | Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam, *Beyond Natural Proofs: Hardness Magnification and Locality* ([arXiv:1911.08297](https://arxiv.org/pdf/1911.08297)) | O (first ~65% of the text) | Lower-bound techniques "quite often easily extend" to oracle circuits; Formula-XOR frontier fan-in N^ε; AC0-XOR frontier poly(n); **Element Distinctness not mentioned** in the part read |
| S14 | R. Williams, *Natural Proofs Versus Derandomization*, [arXiv:1212.1891](https://arxiv.org/abs/1212.1891); SIAM J. Comput. 45(2) (2016) 497–529 | O (abstract) | "Constructivity is unavoidable, even for NEXP lower bounds"; NEXP ⊄ C ⇔ a constructive property useful against C. Largeness appears only inside the heuristic argument the paper answers. |
| S15 | T. Yianni, S. Allahyar, *A (17/7 − o(1))n Circuit Lower Bound for Binary-Encoded 3-SAT*, [arXiv:2611.30887](https://arxiv.org/abs/2611.30887), 24 Nov 2026 | O (abstract page) | (17/7)n − O(n log log n/log n) gates, full binary basis, for a binary encoding of 3-SAT; Lean proofs of a finite inequality and the asymptotic bound; no AI disclosure on the page. Unrefereed. |
| S16 | P. Beame, H. Kautz, A. Sabharwal, *Towards Understanding and Harnessing the Potential of Clause Learning*, JAIR 22 (2004) 319–351 ([page](https://jair.org/index.php/jair/article/view/10392)) | O (abstract) | Clause learning as a proof system; with restarts it is as powerful as resolution. The "easy direction" (CDCL runs yield resolution proofs) is not stated in the abstract; standard (M). |
| S17 | M. Ibrahimi, Y. Kanoria, M. Kraning, A. Montanari, *The set of solutions of random XORSAT formulae* ([arXiv:1107.5377](https://arxiv.org/abs/1107.5377)); Ann. Appl. Probab., DOI 10.1214/14-AAP1060 | O (abstract) | Sharp clustering threshold proved; the value is not in the abstract |
| S18 | Mézard, Ricci-Tersenghi, Zecchina ([arXiv:cond-mat/0207140v2](https://arxiv.org/pdf/cond-mat/0207140v2)); lecture notes ([arXiv:0704.2536](https://arxiv.org/pdf/0704.2536)); Dubois–Mandler, C. R. Math. 335 (2002) 963–966 | O / O / L | γ_d = 0.818469 for p = 3; α_c ≈ 0.9179; 3-XORSAT threshold proved |

Gate 1's opened sources still stand: Kulikov et al. (MFCS 2022), Kojevnikov–Kulikov (CiE 2010), the Sergeev 2020 abstract and the Complexitylib Reservoir page.

## 3. Results A and B: detailed novelty analysis

### 3.1 Result A is implied by published theorems (category A)

**Claim A-01.** There exists A, with Ã its multilinear extension, such that SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)]. **Corollary A-08:** "SPACE[O(n)] ⊄ SIZE[s(n)]" for s = ω(n) neither relativizes nor algebrizes.

**Derivation from Aaronson–Wigderson Theorem 5.6 (S1).**

1. Take A, Ã from Theorem 5.6, so that NTIME^Ã(2ⁿ) ⊂ SIZE^A(n).
2. Let L ∈ SPACE^Ã[cn], with the query tape counted. Counting configurations, L ∈ DTIME^Ã(2^{dn}) for some d. This holds relative to any oracle, since each query is answered in one step.
3. Pad: let L′ = {x0^{(d+1)|x|} : x ∈ L}; checking the padding takes linear time. Then L′ ∈ DTIME^Ã(2^{n′}) ⊆ NTIME^Ã(2^{n′}) for large inputs, where n′ = (d+2)|x|.
4. So L′ has A-oracle circuits of size O(n′). Hard-wiring the padding bits gives circuits for L of size O(n).
5. Hence SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)] **for that pair (A, Ã)**.
6. By S1's Definition 2.3, the separation SPACE[O(n)] ⊄ SIZE[s(n)] does not algebrize. It does not relativize either: NTIME^A ⊆ NTIME^Ã, because Ã agrees with A on Boolean points.

**The multilinear version** follows from Chen–Hu–Ren Theorem 5 (S2). There, Ã₂ is the multilinear extension and BPE^Ã₂ ⊆ SIZE^A₂[O(n)]. Relative to any oracle, SPACE[O(n)] ⊆ E ⊆ BPE, and no padding is needed. The earlier draft reported an "all input lengths" versus "infinitely often" inconsistency in S2. On re-opening, Theorem 5 carries no such qualifier; the "infinitely often" belongs to Theorem 3 (PostBPE). Either way the S1 route gives the barrier conclusion on all input lengths.

**Caveats.**

- Neither paper's size measure (gates or wires; oracle fan-in) was displayed in the parts read. Linear size in either measure contradicts a superlinear gate-count lower bound, so the barrier conclusion holds either way.
- Result A's specific construction (4 gates, λ + 4 wires) is a routine, self-contained presentation (category B).

**Classification.**

- A-01 and A-08: **A (O)**.
- A-02…A-07: **B/C** (routine lemmas of the construction; the proofs were reconstructed in Gate 1).
- **A-13 ("likely folklore; no write-up found") is F**: the result is in the literature, in stronger form, from 2008/2009.
- A-14 ("answers Q2") is accurate, but Q2's answer was already known from S1.

**Effect on the attempt log's barrier scorecard.** The rows "Relativization: escaped, necessarily" and "Algebrization: escaped, necessarily" for both 2026 bounds remain correct. Their justification should cite S1 (and S2), not Result A as a new fact.

### 3.2 Result B: a known technique, with one conditional observation

**Proposition B** (O(n) oracle circuits for ED at fan-in 2^τ·ℓ via recursive columnsort) is **category B (O)**.

- Sorting followed by neighbour comparison is the classical ED algorithm.
- Columnsort sorts in a constant number of rounds of sorts on column-sized pieces (S6 states the theorem; its proof was not read).
- Recursing gives O((1/ε)^γ) rounds with n^ε-sized sorters.
- Gate 2 also proved the network correct for m ≤ 256 by exhaustive 0-1 checks (04 §2.4), which is **C**.
- Corollaries 1 and 2 are **B**.

**Proposition B′** (sorter networks need at least ℓ·log₂(m!)/log₂ t gates) is **B (prov., M)**. It is the standard information-theoretic counting argument for sorting networks. The audit's proof is in 03 rev 3, B.8. Its "far above n(log n)^σ" needs σ < 1 (Gate 1).

**Corollary 3** (an ED lower bound proof cannot survive fan-in n^ε oracle gates) is **D (conditional)**. Checks made:

1. **Regime match, which Gate 1 left open.** OpenAI's D_w has 2^w words of 2w bits (S10's own text, S9, S11), so ℓ = 2 log₂ m = Θ(log n). That is exactly Corollary 1's regime and `ed_local.py`'s ℓ = 2e. The Lean corollary in S9 proves only "complexity > c·N for every c" (superlinear, with no explicit σ). Corollary 1 (O(n) at fan-in n^ε) contradicts that too. **So Corollary 3 applies at fan-in n^ε for every fixed ε > 0.** At fan-in 2^((log n)^(1−δ)) it needs the explicit σ, which no source gives (S7 says only "some constant"). That half stays G.
2. **Prior statement searched for.** Not found in S13 (the part read), S10 (the parts read) or S7. "Not found" is not evidence of novelty, and the observation is a one-line consequence of standard sorting facts. So: **D at most**, and its interest depends on the unrefereed 2026 claim (S8; category G until refereed).

Other Result B claims:

- B-11 ("extends the review's Proposition 2 to any n^ε") is **accurate**. Proposition 2 is located (00 extract) and is category B.
- B-15 ("partly answers Q1") is **F (overstated)**. Q1 asks about **polylogarithmic** fan-in, and Result B says nothing there. Proposition B′ only rules out one construction method.

### 3.3 What would make Corollary 3 stronger (Gate 3 candidates; nothing claimed here)

- Polylog fan-in (Q1) needs a non-sorting idea (Proposition B′).
- An explicit σ in the 2026 claim would let Corollary 2 be evaluated.
- A full-text check of S13 and S10 for any oracle-gate statement about ED.

## 4. Per-claim classification

### 4.1 Attempt log (Round 1), claim IDs from `02_CLAIM_REGISTER_rev2.md`

| ID | Short claim | Cat. | Grade | Note |
|---|---|---|---|---|
| A-01 | SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)] | **A** | O | §3.1 (S1 Thm 5.6 via padding; S2 Thm 5) |
| A-02 | 4 gates, λ + 4 wires | B | O (own proof) | routine construction |
| A-03…A-07 | padding, length inequality, well-definedness, multilinear extension, A ⊆ Ã | B/C | O (own proofs) | L3 resolved: S1 Def. 2.2 allows any multidegree-bounded extension; multilinear qualifies |
| A-08 | corollary: neither relativizes nor algebrizes | **A** | O | S1 Def. 2.3 and Thm 5.6 |
| A-09 | U_n ∈ SPACE[O(n)]; ED ∈ L | A (U_n: as stated in S7, unrefereed); A (ED ∈ L) | O / M | |
| A-10 | ATIME[O(n)] ⊆ SPACE[O(n)] relative to any oracle | G | M | depends on the oracle-ATM convention |
| A-11 | Wilson: P^NP has (2n + o(n))-size circuits relative to an oracle | **A** | O (abstract S3) | constant confirmed (Δ₂^P) |
| A-12 | Aaronson: PP linear-size relative to an oracle | A | O | S4 |
| A-13 | "likely folklore; no write-up found" | **F** | O | superseded by S1, S2 |
| A-14 | "answers Q2" | A (already answered by S1) | O | Q2 located (00 extract) |
| B-01 | Proposition B | **B** | O (S6, statement) | correctness proved for m ≤ 256 (04); above that it rests on the columnsort theorem |
| B-02…B-04 | closed form; corollaries 1–2 | B | O | |
| B-05 | Corollary 3 | **D** (conditional) | O/S | §3.2; fan-in n^ε case only |
| B-06 | Proposition B′ | B (prov.) | M | σ < 1 needed for "far above" |
| B-07 | columnsort correctness | A (textbook theorem) | O (S6, statement only); L (S5, abstract silent on columnsort) | plus C: exhaustive check m ≤ 256 |
| B-08…B-10 | shape, work, sorted-list lemmas | C | O | Lean-checked (05) |
| B-11 | extends Proposition 2 | B, accurate | O (00 extract) | |
| B-12 | locality paper's fan-in range | A | O (S13 partial) | N^ε (Formula-XOR) and poly(n) (AC0-XOR) confirmed; MKtP wording not checked |
| B-13 | ≈ 4,000n gates at n ≈ 10¹⁴, fan-in n^(1/4) | C | O (rerun) | inside Proposition B (04 §2.4) |
| B-14 | premise: ED lower bound "from OpenAI's Theorem 2.2" | **G** | S | label confirmed by S9 and S10; primary not opened; unrefereed |
| B-15 | "partly answers Q1" | **F** (overstated) | O | Q1 concerns polylog fan-in |
| R1-1 | CDCL runs yield resolution proofs of size poly(C, formula) | A (prov.) | O (S16 abstract) + M | |
| R1-2 | Haken 1985 | A (prov.) | L | |
| R1-3 | hence exponential time for resolution-based solvers on PHP | A | follows | |
| R1-4 | Urquhart 1987; Ben-Sasson–Wigderson 2001 | A (prov.) | M | |
| R1-5 | blow-up on satisfiable XOR | C + **F** (wording) | O (rerun) | 3-regular only (04 E2-F2) |
| R1-6 | Fiorini et al.; Rothvoss | A (prov.) | M | |
| R1-7 | Cook–Reckhow | A (prov.) | M | |
| R2-1 | 3-XORSAT clustering ≈ 0.818, satisfiability ≈ 0.918; sharp | **A** | O (S17, S18) | |
| R2-2 | XORSAT ∈ P | A | M (textbook) | |
| R2-3 | "geometry ⇒ hardness" refuted by XORSAT | A; Round 1's runs are C | M + O (Aaronson's "Eight Signs", opened in Round 1) | the XOR-SAT test of Deolalikar-type arguments was widely discussed in 2010 |
| SC-1 | both 2026 bounds must escape relativization and algebrization | A | O | via S1 |
| SC-2 | natural proofs "not expected to bind" | G (opinion) | — | |
| SC-3 | ED bound non-local at fan-in n^ε | D (conditional) | O/S | = B-05 |
| SC-4 | Williams' self-simulation does not obviously extend to wide oracle gates | G (conjecture) | — | |
| SC-5 | only known bridge is magnification needing N^{1+ε} MCSP bounds | G (opinion); magnification facts A | O (S13) | |
| SC-6 | Q3 heuristic | G (conjecture) | — | |
| LN2-01…16 | Lean statements | C | O (compiled, 05) | |
| EXP-* | experiment outputs | C | O (reproduced, 04) | illustrate known theorems; prove nothing general |

### 4.2 Earlier review: Propositions 1–2 and Q1–Q3

The verbatim text is in `00_EARLIER_REVIEW_EXTRACT.md`.

| Item | Cat. | Grade | Note |
|---|---|---|---|
| Proposition 1 | A | M (textbook) | |
| Proposition 2 | B; proof **F** in its last arithmetic step; statement true | O (own check) | the "new" label is not justified; the report's own text calls the construction "likely folklore in spirit" |
| Q1 | open (G) | — | side claim (O(n log n) via sorting networks) A (prov., M); its "any σ ≥ 1 is false" should be σ > 1, so the open range is 0 < σ ≤ 1 (**F** at the boundary) |
| Q2 | answered, A | O (S1) | |
| Q3 | open (G) | — | |
| Citation [47] = arXiv:2611.30887 | **F** | O (S15) | the arXiv ID is a different paper |

### 4.3 T2 project (Claude Doc rev 16 = literature-review PDF): Phase 2 claims

| ID | Cat. | Grade | Note |
|---|---|---|---|
| P2-01 | A | trivial | |
| P2-02, P2-03, P2-05 | C; values A (prov.) | O (04: certified at every smaller size) / M | C(MAJ_3) = 4 is standard (M); Knuth's tables of 4-input functions not opened |
| P2-04 | A | trivial | |
| P2-06 | C | O (regenerated and proven minimum, 04 §2.6.1) | `sym4.json` itself not supplied |
| P2-07 | A (prov.) | M | Knuth TAOCP 4A §7.1.2 not opened |
| P2-08, P2-09, P2-24 | A | O (Kulikov et al., Gate 1) | |
| P2-10, P2-10m | C (instance of Dunne's construction) | O | |
| P2-11 | A in substance; "refuted conjecture" framing **F** (overstated) | O | |
| P2-12 | A asymptotically; constant C | O | |
| P2-13 | B/C | O | |
| P2-14 | A (method, Schnorr 1974) | L (via Kojevnikov–Kulikov, O) | |
| P2-15 ("2019 MPI lecture says 2n − 4") | G | not found | |
| P2-16 | C; description **F** | O | 05 §5.1 |
| P2-17 | C | O (04 §2.7) | now PROVED: n = 2, 3, 4 attain 3n − 5 (proven minimum) and C(T2_9) ≤ 21 < 22 |
| P2-18, P2-19 | G | no logs, `run_bg.py` not supplied | |
| P2-20 | G (conjecture) | — | literature search for B2 not done |
| P2-21 | A | O (Sergeev abstract, Gate 1) | |
| P2-22 | A | M | |
| P2-23 | A (prov.) | M | Golovnev–Hirsch–Knop–Kulikov, MFCS 2016 |

### 4.4 T2 project: literature-review claims LR-01…LR-82

Most are textbook statements not opened in either gate, so they are **A (prov., M)** unless listed separately. The **currency gap** column flags statements made stale or contested by events up to 29 Dec 2026, the doc's date, that the review does not mention.

| IDs | Cat. | Grade | Note / currency gap |
|---|---|---|---|
| LR-01–09, 11–15, 25–30, 34–45, 53–55, 57–65, 68–72, 75–77, 82 | A (prov.) | M (L for Haken, BGS, Bennett–Gill, RR via Gate 1) | standard theorems; not individually opened |
| LR-10, LR-23 (Mathlib contents) | G | M | not checked |
| LR-16 (PPSZ 1.307ⁿ) | A | O (Gate 1) | **contested** by unrefereed Oct–Nov 2026 claims of 2^{o(n)} #3-SAT algorithms (OpenAI, Anthropic, Mazor–Pass), as reported in the earlier review (S) |
| LR-17 ("no 2^{o(n)} algorithm known"), LR-18 (ETH as belief) | G (contested) | S | same as LR-16; the doc omits these claims |
| LR-19 (random 3-SAT threshold) | F (wording); A for large k (prov.) | M | for k = 3 the threshold is a prediction (Gate 1) |
| LR-20, LR-21 | A (prov.) | M | LR-21 is Håstad's theorem, misfiled under PCP |
| LR-22 | A | O (Gate 1) | |
| LR-24 (Complexitylib) | G (library's own claim) | O (Gate 1) / S (S9 uses it) | |
| LR-31 (3.1n − o(n) best explicit) | A (prov.) | L | **possibly stale**: unrefereed 2026 claims of 3.5n → 4n (Mishra–Santhanam), > 4.5n (McGuire–Schlesinger–Williams) and superlinear (S7, S9, S10) |
| LR-32 (near-maximum lower bounds for S₂E) | A | O (S2's related work cites [CHR24, Li24]) | |
| LR-33 ("even superlinear for an NP problem is open") | **G (contested)** | O (S7) / S (S8–S10) | ED ∈ P ⊆ NP has a claimed Ω(N(log N)^σ) bound (Nov–Dec 2026, unrefereed). If verified, LR-33 becomes **F**. S15 (17/7·n for 3-SAT encoding) is linear and does not affect it. |
| LR-46–49 (meta-complexity) | A (prov.) | M | |
| LR-50 ("equivalent to an MCSP algorithm") | F (overstated) | — | Gate 1 |
| LR-51 (magnification ⇒ NP ⊄ P/poly) | A (prov.) | M | conclusion depends on the frontier (Gate 1) |
| LR-52 (locality: "all known techniques survive") | A for the barrier; **F (wording)** | O (S13: "quite often easily extend") | |
| LR-56 (TIME[t] ⊆ SPACE[√(t log t)]) | A (prov.) | L | |
| LR-66, LR-67 | A (implications) + belief; LR-67 count S (116 entries per the earlier review) | M/S | |
| LR-73 (Williams' ACC0 proof escapes natural proofs by dropping largeness) | split: **A** for the general point; **G** for the ACC0-specific gloss | **O (S14, abstract)** | **Gate 1's INCORRECT flag withdrawn.** S14 proves constructivity is unavoidable, even for NEXP lower bounds, so a NEXP lower bound that is not natural must give up largeness, as the doc says (A). The phrase "largeness is inherent" that Gate 1 relied on belongs to the heuristic view the abstract argues against. That the ACC0 proof itself yields a property that is not large is not stated in the abstract (G until the full text is read). |
| LR-74 (AW pairs; P vs NP and NEXP vs P/poly need non-algebrizing techniques) | A | O (S1 Def. 2.3, Thm 5.6) | exact theorem numbers for the NP/P pairs not re-read |
| LR-78 (GCT multiplicities #P-hard) | G | — | no citation given |
| LR-79–LR-81 (tables, rankings, gaps) | G (judgement) | — | the "gaps" row on superlinear bounds is affected by LR-33 |

## 5. Unlocated citations and unread leads: status after Gate 2

| Item | Gate 1 status | Gate 2 status |
|---|---|---|
| Missing "earlier review" (Propositions 1–2, Q1–Q3) | MISSING | **Found**: the Advanced Research report in this chat; verbatim extract and audit in `00_EARLIER_REVIEW_EXTRACT.md`. The full report should be exported from the chat into the project. |
| Leighton 1985 | not located | **Located**, abstract opened (S5). The abstract does not mention columnsort; the attribution is from memory. Columnsort's conditions were taken from CLRS 8-7 (S6, statement only; solution removed on the page), and the construction satisfies them. Not needed for m ≤ 256 (04). |
| arXiv:2511.14038 | unread lead | **Opened (S2)**: Chen–Hu–Ren, ITCS 2026. Implies Result A (§3.1). |
| arXiv:2611.30887 | unread lead | **Opened (S15)**: Yianni–Allahyar, (17/7)n for binary-encoded 3-SAT. Linear; no effect on LR-33. The earlier review mis-cites this ID. |
| OpenAI ED notes ("Theorem 2.2") | unsourced label | **Located through S8–S12**; label confirmed by S9 and S10; key length 2w bits; primary manuscript **not opened**; unrefereed (G) |
| News items (Zamir / Williams / "1970s circuit bound") | unread leads | Not reopened in Gate 2. Not used as evidence. |
| Wilson 1985 | located | **Abstract opened (S3)**; 2n + o(n) confirmed |
| AW 2009 definitions (L3) | located | **Opened (S1)**: Def. 2.2, 2.3, Thm 5.6 |
| Beame–Kautz–Sabharwal 2004 | not located | Located; abstract opened (S16) |
| Mézard–Ricci-Tersenghi–Zecchina; Ibrahimi–Kanoria–Kraning–Montanari | from memory | Opened (S17, S18) |
| Urquhart 1987; Ben-Sasson–Wigderson 2001; Fiorini et al.; Rothvoss; Cook–Reckhow; Knuth 7.1.2; Golovnev et al. | from memory | still M (not opened) |
| Oliveira–Santhanam 2018; Impagliazzo–Kabanets–Kolokolova 2009; Gäher–Kunze; Li–Yang | unverified leads | unchanged (not opened in Gate 2) |

## 6. Novelty verdict

| Item | Verdict |
|---|---|
| Result A | **Known (A)**: a special case of Aaronson–Wigderson 2008/2009 Thm 5.6 and of Chen–Hu–Ren 2026 Thm 5 |
| Result B, Proposition B | **Known technique (B)** |
| Result B, Corollary 3 (applied to the 2026 ED claim) | **At most a minor potentially-new observation (D)**, conditional on an unrefereed claim; fan-in n^ε only |
| Proposition B′ | Known technique (B, prov.) |
| Routes 1 and 2 | Known (A); Round 1's experiments are demonstrations (C) |
| T2 results 1–4 | Known (A) or re-derivations (C); `rr_core` described incorrectly (F) |
| Gate 2's own additions (exhaustive columnsort check for m ≤ 256; certified small circuit minima; Lean patches) | C: new verification of known material |
| **POTENTIALLY NEW (E)** | **None** |

No claim in any Round 1 or Gate 2 file advances P versus NP.

---

# Gate 2 report and completion decision

## Completed work

| Item | File(s) | State |
|---|---|---|
| Python code audit, reruns, patches | `04_PYTHON_CODE_AUDIT.md`; `patches/*.patch`, `*_fixed.py`, `round1_results_ERRATA.md`; `runs/`; `scripts/` | Done |
| Lean audit, both toolchains, mutations, patches | `05_LEAN_FORMAL_VERIFICATION_AUDIT.md`; `patches/*.lean`, `*.lean.patch` | Done |
| Literature and novelty | this file; `00_EARLIER_REVIEW_EXTRACT.md` | Done |
| Originals and Gate 1 drafts | read-only mirrors with matching hashes; nothing edited | Preserved |
| Verification pass | `verify/`; 04 §0.5, 05 §2.1 | Done (below) |

## Verification pass

Before delivery, the first run's results were checked again rather than taken on trust. That run was interrupted at about 07:30 IST, just after it started this check.

- **Hashes:** all originals match manifest rev 2; the Gate 1 drafts are byte-identical to the uploads.
- **Reruns:** the comparison with `round1_results.txt` was run twice, with the same result: every printed number reproduces, apart from wall-clock times.
- **Lean:** 12 fresh compiles (6 files × 2 toolchains) exit 0 with no errors or warnings; all 8 mutants still fail; all 9 axiom printouts are unchanged.
- **A certification gap was found and closed.** The first draft called C(T2_4) = 7 a proven minimum with UNSAT certified only one size below. The encoding asks for exactly s gates with no dead gates, so that does not exclude smaller circuits. Every smaller size is now certified: 136 more UNSAT answers, run twice with the same verdicts and proof lengths.
- **Checker:** 0 false acceptances in 484 soundness trials; MiniSat and Glucose agree on all 175 certified instances.
- **Literature:** the sources marked O were re-opened. Four entries were corrected: S2 (where "infinitely often" applies), S5 (the Leighton abstract does not mention columnsort), S6 (no proof shown) and S14 (LR-73 split).

## Unresolved claims and missing evidence

1. **Not supplied:** `run_bg.py` and `sym4.json`. P2-18 and P2-19 stay unverified. CODE-11's 32 values are regenerated and proven minimum, but not compared with the file. P2-17 no longer needs them.
2. **Primary sources not opened:** OpenAI's 24 Nov 2026 manuscript (Theorem 2.2); Leighton's full paper, and any proof of columnsort (CLRS states it, Leighton's abstract does not mention it); AW's SIZE^A definition; the full text of Williams' *Natural Proofs Versus Derandomization* (for LR-73's ACC0 gloss); the remaining "from memory" citations (§5).
3. **2026 claims are unrefereed:** the ED bound, Williams' U_n bound, and the ETH-refutation claims. Category G until refereed.
4. **Checker trust:** certified UNSAT results rely on a checker written here. It passed 484 soundness trials, and two other solvers agree on all 175 instances. `drat-trim` should still re-check the proofs. They are not stored on disk, but rerunning the scripts regenerates them (a rerun of the 136 smaller-size proofs gave the same lengths). Fetching and compiling `drat-trim` was blocked by auto mode in this session.
5. **Full-text searches** for ED in S13 and S10 are incomplete (pages truncated).
6. **The directive's own A–G definitions** were not available. §1 reconstructs them from Gate 1's usage.

## Errors found in Gate 2

- **Round 1 outputs:** errata E-1 to E-9 in `patches/round1_results_ERRATA.md`, with the exact Round 1 commands.
- **Attempt log:**
  - A-13 ("likely folklore"): F.
  - B-15 ("partly answers Q1"): F.
  - R1-5 wording: E-3.
  - "Four #guard tests" (p. 10): there are five (E-6).
- **Earlier review:** Proposition 2's last arithmetic step; citation [47]; Q1's σ boundary ("σ ≥ 1" should be "σ > 1"), found in the verification pass.
- **T2 project:**
  - CODE-12 is wider than reported: 15 of the 18 covered n (3…20), plus n = 2.
  - `grid.py` leaves one unused gate at n = 2.
  - "propext only" holds only under Lean 4.33.
  - LR-31, LR-33 and LR-16/17/18 are stale or contested as of the doc's date.
- **Gate 1:**
  - The LR-73 INCORRECT flag is withdrawn.
  - B-07 and B-01 are upgraded (proved for m ≤ 256).
  - The Lean commit for 4.33.0 differs from the official release.
- **This Gate 2's own first draft** (found in the verification pass): "proven minimum" claimed with certification at one size only; CODE-12 miscounted; the S2 entry put the "infinitely often" qualifier on the wrong theorem, and the S5 and S6 entries did not say that no proof of columnsort was read; 31 instead of 30 non-constant symmetric functions. All corrected above and in 04.

## Corrections made

None to originals or prior drafts. Corrections exist only as separate patched copies, diffs and errata notes.

## Gate-completion decision

**Gate 2 deliverables are COMPLETE, pending your review.** The open items above are evidence gaps that need files or sources from outside this workspace, or a decision from you (the A–G definitions; running `drat-trim`). None blocks the Gate 2 conclusions. **Gate 3 has not started** and will not start until you say so.

## Research state record

| Field | Value |
|---|---|
| Current gate | 2 (finished, awaiting review) |
| Files inspected | 12 files hashed, all matching manifest rev 2: 10 code and data files plus both PDFs (`PvsNP_Round1.lean` through its mirror). `run_bg.py` and `sym4.json` not supplied. The 9 Gate 1 drafts are byte-identical to the uploads. |
| Runs executed | 16 logged runs (`runs/*.meta`): reruns of every supplied Python script, the extra ED and columnsort checks, the circ audit and certifications (the every-smaller-size run twice), and Lean compiles. Plus, in `verify/`: 12 Lean compiles and 8 mutants, the checker soundness and cross-solver tests, and the rerun comparison (twice) |
| Claims re-verified | 04 §4, 05 §7, 06 §4 |
| Claims rejected (F / INCORRECT) | A-13, B-15, R1-5 wording, EXP-B6 labels, CODE-05, CODE-08, CODE-12, LEAN-06, LR-50, LR-52 wording, P2-11 framing, P2-16 description, earlier review Proposition 2 proof step, citation [47] and Q1's σ boundary, the Glucose "not run" line, the attempt log's "four #guard tests" |
| Claims upgraded | P2-02, P2-03, P2-05, P2-06 → PROVED (certified at every smaller size); P2-17 → PROVED (follows from those and P2-10); B-01 and B-07 → PROVED for m ≤ 256; LN2-01…14 and LN2-16 → FORMALLY VERIFIED (LN2-15 only through patch L2a); LR-73 → A for the general point (INCORRECT withdrawn) |
| Novelty | no POTENTIALLY NEW result; one conditional category-D observation (B-05) |
| Required from you | approval of Gate 2; the directive's A–G definitions, if they differ from §1; `run_bg.py` and `sym4.json`, if available; permission to fetch and compile `drat-trim`, if you want independent proof checking; export of the earlier research report into the project |
| Exact next task | on your go-ahead, Gate 3 per the directive. Suggested first items: regenerate the DRAT proofs and re-check them with `drat-trim`; open OpenAI's 24 Nov 2026 manuscript; Q1 (ED at polylog fan-in) |

## Continuation instruction (paste into a new session)

```
Continue the P vs NP Round 2 audit in project "Math unsolved problems reserch". Gate 1 and Gate 2
deliverables are complete, pending my review. Read first: 06_LITERATURE_AND_NOVELTY_REVIEW.md (its
last section is the Gate 2 report), then 04_PYTHON_CODE_AUDIT.md, 05_LEAN_FORMAL_VERIFICATION_AUDIT.md,
00_EARLIER_REVIEW_EXTRACT.md and patches/round1_results_ERRATA.md. Originals are in /round1_originals/
and /pvnp/; Gate 1 drafts in /round2_gate1/; never edit any of them. Gate 2 ran outside the project,
on mirrors with matching SHA-256 hashes; its runs/, scripts/, patches/, verify/ and work/lean/ folders
are in gate2_bundle.zip. Key Gate 2 results: every Round 1 number reproduces exactly (two outputs
were cut short by hand in Round 1; errata E-1 to E-9). Result A is known (Aaronson-Wigderson 2009
Thm 5.6; Chen-Hu-Ren ITCS 2026 Thm 5). Result B is a known technique with one conditional category-D
corollary; its network is proved correct for m <= 256 and rests on the columnsort theorem above that.
circ.py's q<=p rule is unsound but changes no values. C(T2_3)=4, C(T2_4)=7 and all 32 symmetric
4-input sizes are proven minimum: UNSAT certified at every smaller size by DRAT proofs, checked by a
self-written checker (484 soundness trials passed; MiniSat and Glucose agree on all 175 instances;
drat-trim was blocked and should re-check the regenerated proofs). Both Lean files compile under
4.37.1 and 4.33.0 with standard axioms only. LR-73's INCORRECT flag is withdrawn. No claim is
POTENTIALLY NEW. [Either: "I approve Gate 2, start Gate 3 with <task>" / or: list your review
comments.] Use the labels PROVED, FORMALLY VERIFIED, EXPERIMENTALLY TESTED, KNOWN RESULT,
POTENTIALLY NEW, CONJECTURE, UNVERIFIED, INCORRECT, INCOMPLETE, and the A-G scale in 06 §1.
```
