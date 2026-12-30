# Gate 3 audit: OpenAI's Theorem 2.2, the element-distinctness circuit bound, and open question Q1

**Document status: ORIGINAL (AI-generated research report, unaudited).** Produced on 30 Dec 2026 by Claude's Advanced Research tool in the claude.ai chat that also produced `02b_round2_gate2_external/`. The request covered Gate 3 items: open OpenAI's manuscript, work out how the Element Distinctness (ED) bound follows from it, and survey open question Q1 (`03_round2_gate3/08`). Copied here at Arul's request. Edits: a few quotations paraphrased, so that no source is quoted more than once. Bracketed numbers refer to the source list at the end. **Nearly every 2026 source here is unrefereed**, and the primary manuscript was **not** opened. Nothing here is about P vs NP.

---

**Bottom line:** The superlinear ED bound is a short corollary of OpenAI's unrefereed Theorem 2.2.[1][2][3] That theorem is a lower bound on the "volume" of trivalent tensor networks.[4][5] The circuit bound follows because every fan-in-2 circuit with s gates on N inputs compiles into a trivalent network of volume O(s+N).[6][7] Fan-in enters only through this compilation: one gate becomes one 3-leg table. Once a gate reads k inputs, the compilation costs up to about 2^k/k per gate. So the argument survives k = O(1), may or may not survive k = Θ(log log n) (that depends on the unknown σ), and says nothing at all at k = (log n)^{O(1)} or k = n^ε. None of this bears on P vs NP. This audit claims nothing about P vs NP, and Q1 remains open.

## TL;DR

- **Theorem 2.2, as reported:** over each finite field there is a non-explicit σ > 0 such that, for all large w and every 1 ≤ t ≤ 2^w, any trivalent network for t copies of D_w has volume greater than t·n_w·w^σ. Here n_w = 2w·2^w. The ED corollary is Ω(N (log N)^σ) gates for fan-in-2 circuits over the full binary basis, at every large input length (padding fills in the lengths between).[8][3] The primary PDF was LOCATED but could not be OPENED: the fetch returned binary data only. Its content is reconstructed from search-index excerpts of the PDF itself, plus secondary restatements that agree with each other. An excerpt from p. 3 states that volume per input bit exceeds w^σ, uniformly for 1 ≤ t ≤ 2^w and all large w; Section 2 says the proof of Theorem 2.2 is in Section 4.
- **Locality, mostly my own inference:** a k-input oracle gate cannot be one trivalent vertex. Compiling an arbitrary k-input function costs Θ(2^k/k) volume in the worst case. A circuit with t oracle gates therefore compiles to volume O(N + s + t·2^k/k). This keeps a superlinear bound only if 2^k/k = o((log N)^σ). No source makes this analysis for ED. One Lean code review states the arity problem directly. No source found says whether the technique relativizes, naturalizes, or is "local" in the Chen–Hirahara–Oliveira–Pich–Rajgopal–Santhanam (CHOPRS) sense.
- **Q1 and the Round 1 observation:** nothing was found, upper or lower, for ED circuits with polylog-fan-in oracle gates. The ED-specific statement "O(n) circuits with n^ε oracle gates, therefore oracle-robust techniques cannot give superlinear bounds" was not found anywhere. That is "not found", not "novel". The closest prior work is CHOPRS's general locality barrier, including its parity example with n^ε-fan-in oracle gates.[9][10]

## (A) Theorem 2.2 and the ED corollary

**Status of the primary text.** The manuscript is OpenAI, "The matrix multiplication exponent is nine fourths", 24 Nov 2026 edition, 111 pages, in the openai/math repository,[11] also listed on alphaXiv (submitted 25 Nov 2026).[12] Both the raw.githubusercontent PDF and the GitHub tree page were tried. The PDF returned binary data with no extractable text,[5] and the tree page is blocked by robots.txt. So the primary text was **not opened**. What follows comes from three kinds of source:
- search-index excerpts of the PDF itself, including a p. 3 summary of Theorem 2.2 and the Section 2 pointer to the proof in Section 4;
- alphaXiv's AI overview, which cites page markers;
- faithful restatements in Zhou (arXiv:2611.38525), Bhattacharjee (preprints.org 202611.0576 v4), and a verification pull request (PR) in the Layr-Labs/circuitbreaker-llm-verifier repository. The PR's submitter says they reproduced obstruction.tex and list.tex.[13]

**Definitions (from the PDF excerpts, Section 2.1):**
- A network is *trivalent* if each vertex has arity at most three. Vertices carry tables on at most three bits. Wires identify bit positions, and summing over internal wire assignments gives the function represented on the exterior bits.[12] The network must represent the 0/1 truth table *exactly*.[12][6][5]
- *Size* counts vertices plus exterior bits. *Volume* counts vertices plus all wires, including exterior wires. For trivalent networks the two agree up to absolute constants.[14] Zhou's Definition 7.13 restates this and writes vol_K(T) for the minimum volume over a field K.[6][5]
- *List distinctness:* D_w is the 0/1 tensor that equals 1 exactly when a list of 2^w words, each 2w bits long, has no repeated word. It has n_w = 2w·2^w exterior bits.[4][6][5] D_w^{⊗t} is the product of the answers for t independent lists. The network's wiring may share work across lists.[12][15]

**Theorem 2.2 ("Volume of list distinctness"), in paraphrase.** Fix a finite field k. There is σ > 0 such that, for all sufficiently large w and every 1 ≤ t ≤ 2^w, the minimum trivalent volume of D_w^{⊗t} over k is greater than t·n_w·w^σ.[12][15] alphaXiv's overview puts the statement at page 7.[12] The PDF excerpt places the proof in Section 4.[12][5] One verification PR summary says the proof reduces to tagged-permutation/routing tests plus a "ports dichotomy", with a geometric or counting branch depending on the field.[13][16]

**Explicit constants.** None. No source gives a value for σ. NeoTeo says σ depends only on the field.[4] One verification-PR submission proves a conditional statement: if the field has "no ports", then vol(D_w) > n_w·w^σ for every fixed σ < 1/2.[17] Otherwise σ stays existential. The resulting scored "frontier" bound in that verifier has the form K·N·(log log N)^K with K = 10^256 − 1, and is explicitly pending human review.[17][18] Treat it as an unrefereed bot-pipeline artifact.

**How it is used in the paper (context).** Theorem 2.1 is a compression theorem: if ω_k < 9/4, trivalent networks of size m ≤ n^{1.05} admit tensor powers with smaller per-copy volume.[12] Starting from a sorting-network distinctness network of size O(n_w w^2), a fixed number of compressions gives per-bit cost O(w^η) with η < σ, which contradicts Theorem 2.2.[8][12] ED itself is never stated as a circuit theorem in the OpenAI paper.[2] NeoTeo calls the circuit bound a "reported implication".[4]

**The ED corollary: derivation, model, parameters.**
- *Compilation lemma.* Each fan-in-2 gate becomes one ternary vertex holding the table [c = g(a,b)]. Each signal used u times is fanned out through a tree of three-way equality vertices.[14][17][18] Unused inputs get a unary all-ones table, and the output gets a unary "= 1" pin. On every input exactly one internal assignment has a nonzero product, and that product equals f(x).[19][17][13] The stated volume bounds vary only in constants:
  - O(s + N): Zhou, Lemma 7.15.[6][7]
  - 3N + 10g + 4: Bhattacharjee, Proposition 14.9.[8]
  - 8s + 3q + 5: Layr-Labs PR #942, crediting Gal Arnon.[19]
  - 2n + 8s + 5: a cslib-frontier Lean PR.[20]
  - At most 4(σ+n) tables: Williams's note, for his own function.[21]
- *Conclusion.* Compare volume O(s+N) with Theorem 2.2 at t = 1: s ≥ N_w·w^σ/c − O(N_w). Bhattacharjee states this as more than (N·w^σ − 3N − 4)/10 gates. Since w = Θ(log N), this is Ω(N (log N)^σ).[8][1]
- *Circuit model.* Arbitrary gates of fan-in at most 2 (the full binary basis B2), unrestricted fan-out and depth, size counted in gates.[6][7][14] With fan-in 2, wires are at most 2 × gates, so the bound also holds in wires. Weis's Lean file states the bound over CSLib's full binary basis and its De Morgan basis.[1]
- *Number of keys and key length.* m = 2^w keys of l = 2w = 2 log₂ m bits each, so N = m·l = 2w·2^w.[14][8][6] Key length is Θ(log m), which is exactly Q1's regime.
- *All lengths or infinitely often?* Theorem 2.2 holds for all sufficiently large w. Padding transfers the bound to every large N: take the largest D_w that fits and fix the unused input bits to 0, which cannot increase circuit size.[14][22] Zhou's Theorem 7.17 is stated for every sufficiently large input length.[14] Contrast: OpenAI's earlier E^NP bound, Ω(N √log N), held only at infinitely many lengths.[14][8]
- *Weis's Lean corollary is weaker.* It proves only that the complexity of elementDistinctness(2^w)(2w) exceeds c·N for every constant c.[1] It does not prove the (log N)^σ rate.
- *Is σ explicit anywhere?* Not in any source found.
- *Upper bound for comparison.* O(N log N) fan-in-2 gates suffice: sort, then compare neighbours. Bhattacharjee states this upper bound.[8]

## (B) Fan-in dependence and locality

**Where fan-in enters (stated in sources).**
- Zhou's proof of Lemma 7.15 (search excerpt only) counts copies of signals per gate-input incidence, and states: "The number of gate-input incidences is at most 2s."[14] The linear volume therefore depends on fan-in ≤ 2.
- A cslib-frontier Lean PR review (#11342, seen only as a search snippet) states the issue outright: fan-in ≤ 2 is essential for trivalence, because an "arity-k gate adds 2k edges" and an arity-3 gate already has degree 4.[23]
- arXiv:2612.00720, which proves a different bound (multiplication) by a similar construction, states that a fan-in-f gate expands into O(2^f) fan-in-2 gates. Its bounds therefore hold for any constant fan-in, with constants depending on f.[24]
- No source states the corresponding ED statement. No source analyses oracle gates of growing fan-in for ED.

**My analysis. Everything below is inference, not a sourced claim.**
- An oracle gate g: {0,1}^k → {0,1} is one table with k+1 legs, so it is not trivalent. Replacing it requires a trivalent sub-network representing [z = g(y)]. By Lupanov, g has a fan-in-2 circuit of size O(2^k/k), which compiles to volume O(2^k/k).
- This cost is also necessary in the worst case. Trivalent networks of volume v over a fixed finite field can represent at most 2^{O(v log v)} distinct functions, while there are 2^{2^k} functions of k bits. So most g need volume Ω(2^k/k).
- A circuit with s binary gates and t oracle gates of fan-in ≤ k therefore compiles to volume O(N + s + t·2^k/k). Combined with Theorem 2.2, this gives s + t·2^k/k ≥ Ω(N (log N)^σ).
- Caveat: this bounds only what *this proof* can certify. Specific oracles, such as sorters, may have far cheaper networks than the worst case. The method then gives better bounds against circuits built from those particular components, but not against arbitrary oracle gates.

| Oracle fan-in k | Compiled volume per oracle gate (worst case) | Does Theorem 2.2 still give a superlinear gate-count bound? |
|---|---|---|
| O(1) | O(1) (factor 2^k) | **Yes**, with σ unchanged and a constant-factor loss. Analogous to the constant-fan-in remark of arXiv:2612.00720; for ED this is inference. |
| c·log log n | ≈ (log n)^{c}/log log n | **Only if c < σ**, giving roughly N (log N)^{σ−c}. Because σ is non-explicit, no specific c > 0 can be certified. For k = o(log log n) the answer is yes. |
| (log n)^{O(1)} | 2^{polylog n}, superpolynomial | **No.** The compiled volume can exceed any N^{O(1)}, so the lower bound says nothing. This is a failure of the proof, not evidence of small circuits. Q1 remains open. |
| n^ε | 2^{n^ε} | **No.** Consistent with Round 1's O(n)-size ED circuits with n^ε-fan-in sorter gates. No gate-count technique can give a superlinear ED bound there. |

The conclusion is the same if size is measured in wires (a k-input gate costs k), because the 2^k/k compilation cost dominates k.

**Barrier statements (relativize, algebrize, naturalize, local).** After targeted searches, no statement was found from OpenAI, Zamir, Williams, Weis or Zhou on whether the ED technique relativizes, algebrizes, naturalizes or is local in the CHOPRS sense.
- Bhattacharjee has a barriers section (§3, opened). His Remark 3.1 concerns his own E^NP Theorem B, not ED: it names a single language, so it is "not natural". He says §14 discusses Theorem B's relation to the locality barrier.[8] §14 was not reached.
- Williams's note frames his own SPACE[O(n)] proof as diagonalization, and its sanity-check section explains why self-simulation alone cannot prove lower bounds for trivial functions.[21] He makes no barrier claim about the ED proof.
- My reading: on this compilation analysis, the ED technique is **not local** in the CHOPRS sense at polylog fan-in, because it does not extend to circuits with (log n)^{O(1)}-fan-in oracle gates. Whether it would extend to n^{o(1)}-fan-in oracle gates of some *specific* type is not addressed anywhere. Natural proofs (Razborov–Rudich) constrain properties useful against P/poly-strength classes, so they do not bind an n (log n)^σ-type bound.[8] No source checks whether the proof's volume property is "large" or "constructive".

## (C) Verification and refereeing status (as of 30 Dec 2026)

- **Refereed?** No. Every 2026 item here is an unrefereed preprint, repository note or post: OpenAI's paper, Weis, Zhou, Bhattacharjee, Williams, and the AI-pipeline PRs.[8] The openai/math repository describes its manuscripts as raw research material that may contain errors.[8][12]
- **Machine checking.**
  - Weis (README, opened) built OpenAI's Lean development at commit 3344da5 with Lean 4.34.1. He confirmed that square_exponent, manyList and manyList_full "depend only on Lean's standard axioms" (propext, Classical.choice, Quot.sound); ManyList is the formal version of Theorem 2.2. His own CircuitLowerBound.lean uses CSLib and Complexitylib definitions, so his circuit statement does not depend on OpenAI's network definitions. He replayed the full transitive closure with leanchecker. He calls Theorem 2.2 unrefereed.
  - Bhattacharjee says the case of Theorem 2.2 he uses has a machine-checked proof in OpenAI's repository, and his Appendix D re-derives it from the companion manuscripts.[8]
  - Conflict to note: a news item (aiweekly, citing New Scientist) says the circuit bound is not Lean-checked.[25] This is most likely about OpenAI's own release; Weis's corollary checks only the weaker "> c·N for every c" form. No formal proof of the (log N)^σ rate was found.
- **Independent restatements.** Zhou (v1 to v3, latest dated 7 Dec 2026) re-derives the circuit bound from Theorem 2.2 and extends it to SAT and promise-USAT encodings.[6][7][14][26] Bhattacharjee (v4, 4 Dec 2026) does the same with explicit compilation constants.[8] Williams calls [Ope26c] "a major breakthrough" but proves a different statement.[21] None of these re-proves Theorem 2.2 itself.
- **Impagliazzo, Paturi, others.** No verification or comment from Impagliazzo or Paturi was found. Secondary reports describe Matthew Sparkes's New Scientist article of 4 Dec 2026, *OpenAI solved a huge problem in computer science and didn't even notice*. According to them, Zamir called the paper "poorly written, long and obfuscated", and Williams described the area as a research black hole since the early 1970s. Reports date Zamir's first X post to 24 or 25 Nov 2026; in it he judged the corollary bigger than OpenAI's entire list of theorems.
- **Errata or critiques.** No erratum, retraction or substantive error report for Theorem 2.2 was found. The Lean model is division-free, narrower than the manuscript's model,[27] but that matters for the ω claim, not for Theorem 2.2's network statement.[12] Revisions exist for Zhou (v3) and Bhattacharjee (v4); their contents were not compared.

## (D) Q1: known upper and lower bounds and related results

Q1 has **no direct prior result, positive or negative**, in anything found. ED_n here has m keys of Θ(log m) bits and allows oracle gates of fan-in (log n)^{O(1)}.

| Result | Model | Bound | Bearing on Q1 (polylog-fan-in oracle circuits) |
|---|---|---|---|
| OpenAI Thm 2.2 + compilation (Weis/Zhou/Bhattacharjee) | fan-in-2 circuits | Ω(N (log N)^σ), unrefereed[1][8] | None at polylog fan-in, per (B). |
| Sort + compare (AKS-type) | fan-in-2 circuits | O(N log N) upper | Upper bound only. |
| Round 1 (user-supplied) | oracle sorter gates | O(n) at fan-in n^ε; ≈ n log n/log log n at polylog fan-in | Q1's gap is between O(n) and n log n/log log n. Check whether Round 1 counts gates or wires. |
| Asharov–Lin–Shi (SODA'21/SICOMP'22); Lin–Shi | fan-in-2 sorting circuits, k-bit keys | O(n k)-type sorting for short keys, k = o(log n) | Breaks n log n only for o(log n)-bit keys. Q1 keys are Θ(log n). Their optimality claim assumed the Li–Li conjecture.[28][29] |
| Li–Li conjecture refuted (Braverman–He; Zhang–Li–Li, Oct 2026, unrefereed) | network coding | removes basis of conditional Ω(n log n) sorting/multiplication circuit bounds (AFKL19, Farhadi et al.) | No unconditional n log n-type circuit lower bound for sorting remains.[30][31][32] |
| Beigel–Gill; Parker–Parberry | k-sorter networks / k-sorter algorithms | info-theoretic: about n log n/(k log k) k-sorter uses needed; constructions with O(log_k² n) layers | Holds only when every oracle gate is a sorter (comparison model). Says nothing about arbitrary oracle gates.[33][34] |
| Dobrokhotova-Maikova, Kozachinskiy and Podolskii (ITCS'23) | constant-depth k-sorting networks | minimal arity k = n at depths 1–2, ⌈n/2⌉ at depth 3, Θ(n^{2/3}) at depth 4; k = Ω(n^{1/⌈d/2⌉}) at any depth d | Depth-restricted sorter networks only. |
| Ben-Or (1983) | algebraic decision trees | Ω(n log n) for ED | Different model (comparisons and arithmetic on real keys). No implication for Boolean oracle circuits. |
| Borodin et al. (1987); Yao (1994) | comparison branching programs | TS = Ω(n^{3/2}√log n); TS = Ω(n^{2−ε(n)}) | Comparison-based time–space tradeoffs. No implication for circuit size.[35] |
| Ajtai (1999/2005); Beame–Saks–Sun–Vee (2003) | general/multi-way branching programs | e.g. T = Ω(n √(log(n/S))/log log(n/S)) for ED | Time–space only; vacuous for unrestricted space. No circuit implication.[36][37] |
| Beame–Clifford–Machmouchi (FOCS'13); Östlin–Pagh | randomized RAM / branching programs | T = Õ(n^{3/2}/S^{1/2}); expected linear time via hashing | Hashing helps in RAM models. No circuit construction below sorting found.[38] |
| Nechiporuk (via Chen et al., "Constructive Separations") + Hrubeš–Rao | formulas | Ω̃(n²) formula size for ED; Nechiporuk's argument extends to large fan-in formulas[39] | Closest oracle-robust ED lower bound, but for **formulas** (fan-out 1), not circuits.[40][41] |
| ED ∈ uniform AC⁰ | unbounded fan-in, constant depth | polynomial upper bound[1][14] | Rules out bounded-depth lower bounds for ED. |
| Bhattacharjee Thm B (unrefereed) | arbitrary gates of fan-in N^{1−δ} | c(δ)·N(log N)^{1/2} wires for an E^NP language, infinitely often[8] | Shows a superlinear bound can survive large-fan-in oracle gates in the **wire** measure, for a different, non-P function. It relies on OpenAI's unrefereed contraction theorem.[8] |

**Answers to (e) and (f).**
- No construction of ED circuits of size n (log n)^{o(1)} or O(n) with polylog-fan-in oracle gates was found. No sub-sorting construction using hashing, non-uniform perfect-hash families or routing networks was found in this model.
- No lower bound against such oracle circuits was found for ED, sorting, routing, shifting, Boolean convolution or list distinctness.
- The known results that survive arbitrary small oracle gates are formula (Nechiporuk-type) and bounded-depth results. Every sorter-network lower bound assumes sorter gates.

## (E) Has the Round 1 / Result B observation already appeared?

**Not found.** The observation is: "ED has O(n)-size circuits with n^ε-fan-in oracle gates, so any ED lower-bound technique that survives such gates cannot give superlinear bounds." This is a documented negative search result, not a novelty claim. What was searched:
- web searches combining element distinctness with locality barrier, oracle gates, relativize/naturalize, and fan-in;
- the CHOPRS paper (arXiv:1911.08297; JACM 2022);
- Bhattacharjee §§1–11, where §3.4 summarizes the locality barrier for magnification problems only (§14 not reached);[8]
- Zhou §1.7 and §7.3 excerpts;
- Williams's note;
- Weis's README;
- the cslib-frontier and Layr-Labs PRs;
- news coverage.

**Closest prior art.**
- CHOPRS define the general template. In their JACM 2022 abstract (vol. 69, no. 4), magnification problems admit highly efficient circuits "extended with small fan-in oracle gates", while lower-bound techniques for weak models often extend easily to such oracles. Their §1.3 example, credited to Allender–Koucký and to Chen–Tell, computes Parity by depth-O(1/ε) TC⁰ circuits with O(n) wires and at most n^{1−ε} oracle gates of fan-in at most n^ε. That example is structurally the same as the Round 1 ED observation, for a different function.
- Follow-ups (e.g. "Simple general magnification", arXiv:2503.24061) and cslib-frontier Lean PRs formalizing CHOPRS instances (Dec 2026) say nothing about ED.[42][43][44]
- A precision point: Bhattacharjee's Theorem B shows that surviving n^{1−δ}-fan-in oracle gates is compatible with superlinear *wire* bounds for some functions.[8] The Round 1 observation therefore constrains techniques only as applied to ED (or to functions with O(n) oracle circuits), and only in whichever size measure Round 1 used.

## (F) Source grades

Status key: OPENED = primary text read; LOCATED = record or search-index excerpt seen, text not read; SECONDARY = known only via news, blogs, aggregators, wikis or AI summaries.

| Source | Status | Refereed? |
|---|---|---|
| OpenAI, "The matrix multiplication exponent is nine fourths" (24 Nov 2026), openai/math paper.pdf | LOCATED (fetch returned binary; search excerpts of the PDF seen) | Unrefereed |
| openai/math GitHub tree page for the preprint | LOCATED (robots-blocked) | n/a |
| alphaXiv abstract page and AI overview of the same paper | OPENED page; its theorem content is an AI summary (treat as SECONDARY) | Unrefereed |
| D. Weis, danielweis/list-distinctness-circuits (README) | OPENED (README); paper.pdf LOCATED only | Unrefereed |
| H. Zhou, arXiv:2611.38525 v3 (§§1–3 opened; §7.3 via search excerpts of v1–v3) | OPENED (partial); §7.3 LOCATED | Unrefereed |
| D. Bhattacharjee, preprints.org 202611.0576 v4 | OPENED (through §11); §14, Prop 14.9, Thm 14.10 LOCATED via abstract/§1.2 | Unrefereed |
| R. Williams, "A Simpler Superlinear Circuit Lower Bound for Linear Space" (13 Dec 2026) | OPENED | Unrefereed (self-described AI artifacts) |
| O. Zamir, X post (25 Nov 2026) | LOCATED (search snippet) | Unrefereed |
| Gal Arnon / Layr-Labs circuitbreaker PRs #942, #1019, #1020, #1115, #1127 | LOCATED (snippets) | Unrefereed, bot pipeline |
| cslib-frontier PRs #11342, #8578 (Lean compilers, fan-in remark) | LOCATED (snippets) | Unrefereed |
| arXiv:2612.00720 (multiplication bound, constant fan-in remark) | LOCATED (snippet) | Unrefereed |
| X post by LechMazur on padding to all lengths | LOCATED (snippet) | Unrefereed |
| NeoTeo explainer; New Scientist via aiweekly, zerohour, pivotnews, productwatch; pasqualepillitteri.it; FourWeekMBA; dev.to; Substack (akmaier) | SECONDARY | n/a |
| Wikipedia "Element distinctness problem"; Grokipedia "Circuit complexity" | SECONDARY | n/a |
| Chen–Hirahara–Oliveira–Pich–Rajgopal–Santhanam, arXiv:1911.08297 / ITCS 2020 / JACM 2022 | LOCATED (excerpts) | Refereed |
| "Simple general magnification of circuit lower bounds", arXiv:2503.24061 | LOCATED | Not checked |
| Hrubeš–Rao, "Circuits with Medium Fan-In", ECCC TR14-020 | LOCATED | Not checked here |
| Chen et al., "Constructive Separations and Their Consequences" (Nechiporuk ED formula bound) | LOCATED | Refereed version exists (not re-verified) |
| Asharov–Lin–Shi, sorting short keys (SODA 2021; SICOMP); Lin–Shi arXiv:2102.11489 | LOCATED | Refereed (ALS); Lin–Shi not checked |
| Braverman–He arXiv:2610.10108; Zhang–Li–Li arXiv:2610.09367; arXiv:2610.20079 | LOCATED | Unrefereed |
| Parker–Parberry (IPL 1989); Beigel–Gill (k-sorter lower bound) | LOCATED (via citations) | Refereed |
| Dobrokhotova-Maikova et al., Constant-Depth Sorting Networks (ITCS 2023) | LOCATED | Refereed |
| Borodin et al. (SICOMP 1987); Yao (1994); Ajtai (ToC 2005); Beame–Saks–Sun–Vee (JACM 2003); Beame–Clifford–Machmouchi (FOCS 2013) | LOCATED (via citing papers) | Refereed |
| Ben-Or (STOC 1983), algebraic decision tree ED bound | Not located in this audit (background knowledge only) | Refereed |

## Caveats

- The primary manuscript was not opened. Theorem 2.2's exact wording, quantifier order and page number (p. 7 per alphaXiv) should be confirmed against obstruction.tex or the PDF before anything is cited as verbatim.
- The fan-in table in (B) is my own derivation from the compilation lemma plus a standard counting argument. Only the fan-in-≤2 requirement and the constant-fan-in remark (for a different problem) appear in sources.
- σ is non-explicit, so the k = Θ(log log n) row cannot be settled.
- All 2026 results rest on unrefereed, largely AI-generated manuscripts.

## Numbered sources

1. https://github.com/danielweis/list-distinctness-circuits
2. https://en.wikipedia.org/wiki/Element_distinctness_problem
3. https://github.com/SeniorMars/ai-research
4. https://www.neoteo.com/en/what-openais-element-distinctness-proof-claims
5. https://raw.githubusercontent.com/openai/math/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf
6. https://arxiv.org/html/2611.38525v3
7. https://arxiv.org/html/2611.38525v2
8. https://www.preprints.org/manuscript/202611.0576
9. https://arxiv.org/pdf/1911.08297
10. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2020.70
11. https://akmaier.substack.com/p/matrix-multiplication-has-an-exponent
12. https://www.alphaxiv.org/abs/2611.matrix-multiplication-exponent-lower-bound
13. https://github.com/Layr-Labs/circuitbreaker-llm-verifier/pull/1127
14. https://arxiv.org/pdf/2611.38525
15. https://news.lavx.hu/article/openai-paper-proves-square-matrix-multiplication-exponent-is-9-4
16. https://binaryverseai.com/matrix-multiplication-exponent-openai-proof/
17. https://github.com/Layr-Labs/circuitbreaker-llm-verifier/pull/1019
18. https://github.com/Layr-Labs/circuitbreaker-llm-verifier/pull/1020
19. https://github.com/Layr-Labs/circuitbreaker-llm-verifier/pull/942
20. https://github.com/cslib-community/cslib-frontier/pull/8578
21. https://people.csail.mit.edu/rrw/ai-findings/superlinear-circuits-simpler.pdf
22. https://x.com/LechMazur/status/2135513495403692178
23. https://github.com/cslib-community/cslib-frontier/pull/11342
24. https://arxiv.org/pdf/2612.00720
25. https://aiweekly.co/alerts/zamir-and-williams-find-openai-proof-hides-1970s-circuit-bound
26. https://readsearch.ai/paper/arxiv/2611.38525v2
27. https://quantumresearch.center/news/articles/matrix-multiplication-exponent-nine-fourths/index.html
28. https://dl.acm.org/doi/10.5555/3458064.3458198
29. https://arxiv.org/abs/2102.11489
30. https://arxiv.org/pdf/2611.29469
31. https://arxiv.org/html/2612.40124
32. https://arxiv.org/html/2610.09367v2
33. https://drops.dagstuhl.de/storage/00lipics/lipics-vol319-disc2024/LIPIcs.DISC.2024.27/LIPIcs.DISC.2024.27.pdf
34. https://ianparberry.com/research/sortingnetworks/
35. https://arxiv.org/html/2407.06872
36. https://digital.lib.washington.edu/bitstreams/5934d458-efb9-4626-abd3-a4d95ae04d32/download
37. https://dl.acm.org/doi/10.1145/636865.636867
38. https://www.researchgate.net/publication/256606129_Element_Distinctness_Frequency_Moments_and_Sliding_Windows
39. https://eccc.weizmann.ac.il/report/2014/020/download/
40. https://arxiv.org/pdf/2203.14379
41. https://arxiv.org/html/2203.14379v4
42. https://arxiv.org/pdf/2503.24061
43. https://github.com/cslib-community/cslib-frontier/pull/10820
44. https://github.com/cslib-community/cslib-frontier/pull/10907
