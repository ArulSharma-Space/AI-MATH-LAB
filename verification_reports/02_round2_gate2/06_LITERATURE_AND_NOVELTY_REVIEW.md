# 06 — Literature and novelty review (Gate 2)

Prepared 2026-12-30 UTC. Focus: the actual claims of Results A and B and of the T2 work, not P vs NP in general.

## 0. How sources are graded

| Grade | Meaning |
|---|---|
| **OPENED** | I read the statement in the source itself (full text, or the theorem as quoted on arXiv's HTML page). The date of reading and the route are given. |
| **LOCATED** | Bibliographic record confirmed (title, authors, venue, year, DOI where given) from a catalogue or publisher page. The content was not read. |
| **UNVERIFIED** | Neither, or only secondary mentions (news, blog posts, AI summaries). |

**Tool limitation (disclosed).** arxiv.org is blocked for direct downloads in this environment. arXiv pages were read through a web-fetch tool that converts the page and answers questions about it with a small model. Statements marked "quoted via fetch" are that tool's verbatim quotes. They should be re-read by a human from the PDF before anything is published.

## 1. Source register

| # | Source | Grade | What was confirmed |
|---|---|---|---|
| S1 | C. B. Wilson, "Relativized circuit complexity", *J. Comput. Syst. Sci.* 31(2):169–181, 1985, DOI 10.1016/0022-0000(85)90040-6 | LOCATED (Scilit record, 2026-12-30) | Bibliography. Its content (oracle with P^NP in linear size) is OPENED only second-hand: Aaronson 2005 (S3) and Chen–Hu–Ren (S4) both state it. |
| S2 | S. Aaronson, A. Wigderson, "Algebrization: A New Barrier in Complexity Theory", *ACM TOCT* 1(1), 1–54, Feb 2009, DOI 10.1145/1490270.1490272 | LOCATED (Crossref record) | Definitions of algebrizing inclusions/separations not read in the original. S4's Definition 2.5 (multilinear extension as a family over all m and all finite fields) was OPENED (quoted via fetch). |
| S3 | S. Aaronson, "Oracles Are Subtle But Not Malicious", arXiv:cs/0504048 | OPENED (Gate 1) | "Wilson: NP and P^NP have linear-size circuits relative to oracles"; an oracle where PP has linear-size circuits. |
| S4 | L. Chen, Y. Hu, H. Ren, "New Algebrization Barriers to Circuit Lower Bounds via Communication Complexity of Missing-String", **arXiv:2511.14038v1 (18 Nov 2025), preprint** | **OPENED** (abstract + Thm 1.5 + Def. 2.5, quoted via fetch, 2026-12-30) | Thm 1.5: "There exists an oracle A₂ and its multilinear extension Ã₂ such that BPE^{Ã₂} ⊆ SIZE^{A₂}[O(n)]" (all input lengths). Its definition of circuit size (gates or wires) and oracle-gate fan-in was **not found** in the part read. |
| S5 | OpenAI, "The matrix multiplication exponent is nine fourths", preprint dated 24 Nov 2026, `github.com/openai/math/…/paper.pdf` (111 pp., PDF metadata author "OpenAI"), **not peer-reviewed** | **OPENED** (downloaded; §§1–2 read, 2026-12-30) | Theorem 2.2 ("Volume of list distinctness"), quoted in §3 below. |
| S6 | R. Williams, "A Simpler Superlinear Circuit Lower Bound for Linear Space", note dated 13 Dec 2026, people.csail.mit.edu/rrw/ai-findings/ | OPENED (Gate 1) | U_n ∈ SPACE[O(n)] needs Ω(n(log n)^{1/88}) gates; mentions the OpenAI ED bound. Unrefereed. |
| S7 | L. Chen, S. Hirahara, I. Oliveira, J. Pich, N. Rajgopal, R. Santhanam, "Beyond Natural Proofs: Hardness Magnification and Locality", ITCS 2020, arXiv:1911.08297 | OPENED (Gate 1, abstract) | The locality barrier: magnification-style lower bounds would also hold for circuits with small-fan-in oracle gates. Fan-in scales N^ε and polylog. |
| S8 | T. Leighton, "Tight Bounds on the Complexity of Parallel Sorting", MIT-LCS-TM-272, April 1985 (DSpace hdl 1721.1/149082); journal version *IEEE Trans. Computers* C-34(4):344–354, April 1985 | **LOCATED** (MIT DSpace record; the IEEE citation is as given by S9). Content not read. | — |
| S9 | G. Chaudhry, E. A. Hamon, T. H. Cormen, "Relaxing the Problem-Size Bound for Out-of-Core Columnsort", Dartmouth TR2003-445, 2003 | OPENED (2026-12-30) | Columnsort: N = rs records in an r × s matrix, s ∣ r, r ≥ 2s² (Leighton's original: r ≥ 2(s−1)²); the eight steps, with matching shift-by-r/2 steps. **This is the opened statement of Leighton's theorem that Result B relies on** (secondary source). |
| S10 | A. Kulikov et al., MFCS 2022, arXiv:2102.12579 | OPENED (Gate 1) | Dunne's 2n + o(n) for T2; a 29-gate circuit for T2₁₂. |
| S11 | I. S. Sergeev, *Diskretnaya Matematika* 32(1):81–109, 2020 | OPENED (Gate 1, abstract) | Monotone complexity of T2_n is 2n + Θ(√n). |
| S12 | A. Kojevnikov, A. S. Kulikov, CiE 2010 | OPENED (Gate 1) | Cites Schnorr 1974: 2n − c via gate elimination. |
| S13 | A. Haken, "The intractability of resolution", *TCS* 39:297–308, 1985 | LOCATED | — |
| S14 | P. Beame, H. Kautz, A. Sabharwal, "Towards Understanding and Harnessing the Potential of Clause Learning", *JAIR* 22, 2004 | LOCATED (JAIR page in search results) | — |
| S15 | A. Urquhart, "Hard examples for resolution", *J. ACM* 34, 1987 | LOCATED (JACM bibliography) | — |
| S16 | E. Ben-Sasson, A. Wigderson, "Short proofs are narrow—resolution made simple", *J. ACM* 48, 2001 | LOCATED | — |
| S17 | M. Mézard, F. Ricci-Tersenghi, R. Zecchina, arXiv:cond-mat/0207140 (J. Stat. Phys. 2003) | OPENED (abstract) | The abstract does **not** give 0.818 / 0.918; those numbers remain UNVERIFIED. |
| S18 | M. Ibrahimi, Y. Kanoria, M. Kraning, A. Montanari, "The set of solutions of random XORSAT formulae", *Ann. Appl. Probab.* 25(5), 2015 (arXiv:1107.5377) | LOCATED | The attempt log calls this "2012" (likely the conference version; not checked). |
| S19 | S. Cook, R. Reckhow, "The relative efficiency of propositional proof systems", *J. Symb. Logic* 44, 1979 | LOCATED | — |
| S20 | A. Razborov, S. Rudich, "Natural Proofs", *JCSS* 55(1):24–35, 1997 | LOCATED | — |
| S21 | Baker–Gill–Solovay, *SIAM J. Comput.* 4:431–442, 1975 | LOCATED | — |
| L1 | arXiv:2611.30887, T. Yianni, S. Allahyar, "A (17/7 − o(1))n Circuit Lower Bound for Binary-Encoded 3-SAT", v1 24 Nov 2026, preprint | OPENED (abstract) | **Not relevant to Results A or B**: no element distinctness, oracle gates, locality, linear space or columnsort. Its claims are not checked here. |
| L2 | News and blog items on "OpenAI hid a circuit lower bound" (e.g. github.com/jaredec/todayinai issue #34; New Scientist; posts on X by Or Zamir and Ryan Williams) | UNVERIFIED (secondary) | Used only to find S5. |
| — | **The "earlier review/report"** with Propositions 1–2 and Q1–Q3 | **MISSING** | Not among the 13 files. Claims A-14, B-11, B-15 and the Lean lemma `injective_iff_groupPairs` ("its Proposition 2") cannot be checked. |
| — | Fiorini et al. 2012/2015; Rothvoss 2014/2017; Golovnev–Hirsch–Knop–Kulikov MFCS 2016; Knuth TAOCP 4A §7.1.2; Kojevnikov–Kulikov–Yaroslavtsev 2009; Dunne 1984 thesis; Schnorr 1974 (original) | UNVERIFIED (not searched in Gate 2) | Not load-bearing for A or B. |

## 2. Result A against the literature

**Claim (A-01).** There is an oracle A with SPACE^{Ã}[O(n)] ⊆ SIZE^A[O(n)], with the query tape counted, circuit size counted in wires, and oracle gates of any fan-in.

**What S4 gives (opened).** BPE^{Ã₂} ⊆ SIZE^{A₂}[O(n)] for some A₂.

**The containment chain (my argument, standard).** A deterministic machine using O(n) space *including its query tape* has 2^{O(n)} configurations, so if it halts it runs in time 2^{O(n)}. It can be simulated step by step by an E^{Ã} machine, making the same queries.

So SPACE^{Ã₂}[O(n)] ⊆ E^{Ã₂} ⊆ BPE^{Ã₂} ⊆ SIZE^{A₂}[O(n)].

**Caveats before calling A a corollary.**
- (i) S4's size measure (gates or wires) and oracle-gate fan-in were not found in the part read. If S4 counts gates with unbounded oracle fan-in, then Result A's "O(n) **wires**" statement is formally stronger in that respect.
- (ii) Field conventions: S4's Ã is the AW family over all finite fields (Def. 2.5 opened), consistent with Result A's use.
- (iii) The full S4 paper was not read.

**Classification of Result A: B (known result independently reproduced), conditional on (i).** The linear-space version appears to be a special case of a published-as-preprint theorem (S4, Thm 1.5) for a much larger class. The technique is Wilson-style (S1, S3). Round 1's own wording, "likely folklore", is therefore too weak: there is a stronger *documented* result. Result A is **not POTENTIALLY NEW.** What may be new is only the explicit wire count (λ + 4) with 4 gates. That is a minor presentational point (category C) unless S4's measure turns out to be different.

**The corollary (A-08: "SPACE[O(n)] ⊄ SIZE[s] neither relativizes nor algebrizes for s = ω(n)").** This follows from A-01 plus A-07, under AW's definition of algebrizing separations (S2, located, definition not read). S4 draws the analogous conclusion for BPE ("BPE ⊄ P/poly is not affine relativizing", quoted via fetch). **Classification: B/C.**

## 3. Result B against the literature

**The external claim it reacts to (B-14). Now OPENED.** S5, Theorem 2.2, as printed:

> "There is a constant σ > 0, depending only on k, such that for all sufficiently large w and every integer 1 ≤ t ≤ 2^w, vol_k(D_w^{⊗t}) > t·n_w·w^σ."

Here D_w is the 0-1 tensor that is 1 iff 2^w words of 2w bits are pairwise distinct; n_w = 2^w·2w; vol_k is the minimum volume (vertices + wires) of a trivalent tensor network over a finite field k.

The paper's own proof of Prop. 2.3 shows that a Boolean circuit becomes a trivalent k-network of proportional size (gate tables, equality tables at fan-outs, exactly one consistent internal assignment). So, **if S5 is correct**, with t = 1, Boolean circuits (fan-in 2) for ED on m = 2^w keys of ℓ = 2w ≈ 2 log m bits need Ω(n (log n)^σ) size, where n = mℓ.

- σ is **not given explicitly** in what I read.
- The attempt log's "n(log n)^σ lower bound derived from OpenAI's Theorem 2.2" is therefore **accurately sourced**: label confirmed, B-14 upgraded from UNVERIFIED to OPENED.
- The theorem itself is UNVERIFIED (an unrefereed 111-page AI-written preprint; I did not check the proof, Section 4).
- The news items (L2) also mention Williams and Zamir commenting. S6 (opened) is consistent with this.

**What Result B adds.** With oracle gates computing arbitrary functions of fan-in 2^τ·ℓ ≤ n^ε, ED has O_ε(n)-size circuits (Prop. B, proved conditional on Leighton). Therefore:
- (a) S5's lower bound **cannot extend** to circuits with n^ε-fan-in oracle gates. Its proof is "non-local" in the sense of S7.
- (b) It also cannot extend to fan-in 2^{(log n)^{1−δ}} for suitable δ (Cor. 2).

**Is that known?**
- The *method* is textbook: sort with a sorting network of big comparators, then compare neighbours. S5's own Prop. 2.3 uses "sort, then check adjacent pairs". Columnsort (S8, S9) is a standard way to build sorters from small sorters.
- That "lower bounds proved by such methods must be non-local" is the general thesis of S7.
- **The specific statement "ED ∈ SIZE^{oracle, fan-in n^ε}[O(n)], hence S5's bound is non-local" was not found** in any opened source. Searching was limited: two searches on S5 and its reception, plus S4, S6 and S7. The later search also opened Williams's "AI Findings" index page (6 items, Oct–Dec 2026; none discusses oracle gates or locality for ED) and a Hacker News thread on S5 (no comment raises locality or oracle gates). Specialist venues (ECCC, blogs, workshop talks) were not searched, and they may well contain this observation.

**Classification of Result B: D (potentially new observation), not E.**
- It is an easy consequence of known tools (columnsort plus the definition of locality).
- It concerns a 5-week-old unrefereed claim, so others are likely to have made it.
- Its value depends on S5 being correct.
- Before any write-up, a dedicated search of post-November-2026 discussion of S5 is required.

**Proposition B′ (counting limit for sorting-network builds):** C, a known style of counting argument. It applies to the method only.

## 4. Classification of all main claims (A–G)

| Claim | Class | Basis |
|---|---|---|
| Result A (A-01, A-02) | **B** (known, reproduced), with a possible C for the wire count | S4 Thm 1.5 + standard containment; caveat on S4's size measure |
| A-08 (non-relativizing/algebrizing corollary) | **B/C** | as above |
| A-11 (Wilson; "2n + o(n)" constant) | A (linear size) · **F/UNVERIFIED** for the constant | S3 (opened) states linear size; the constant was not found |
| Result B (B-01…B-05) | **D**, conditional on Leighton (S8/S9) | §3 |
| B-06 (Prop. B′) | C | counting bound for one method |
| B-14 (OpenAI Theorem 2.2 premise) | Located and **opened**; truth UNVERIFIED | S5 |
| B-11, B-15, A-14 (refer to the missing report) | **UNVERIFIED** | source missing |
| T2 results (P2-09…P2-14) | **B** (Dunne 1984 via S10; Schnorr 1974 via S12) | Gate 1 |
| P2-02/03/06 (small exact values) | **B/C**: computed and DRAT-certified in Gate 2 | whether the 3-input histogram and sym4 values appear in Knuth TAOCP 7.1.2 was not checked |
| Route 1 (PHP vs CDCL) | **A** (Haken; BKS) plus a reproduced experiment | S13, S14 located |
| Route 2 (XORSAT geometry ≠ hardness) | **A/B**: a standard observation | S17, S18; thresholds UNVERIFIED |
| `rr_core` as "RR core" | **G** (incorrect description) | 05 §3 |
| Barrier scorecard SC-2, SC-4, SC-6 | **F** (conjecture or opinion) | — |

**No claim is in class E (potentially new theorem).** Nothing in Round 1 is a new lower bound, a new separation, or progress on P vs NP.

## 5. Open literature tasks (not done)

1. Read S4 in full (PDF), for its size measure and its related-work section on linear space and E.
2. Read S2 §§2–4 for the exact definition of algebrizing separations used in A-08.
3. Read S8 (Leighton) for the original columnsort theorem and conditions.
4. Search post-24-Nov-2026 discussion of S5 for the locality observation in Result B.
5. Obtain the missing "earlier review/report", or drop A-14, B-11 and B-15.
