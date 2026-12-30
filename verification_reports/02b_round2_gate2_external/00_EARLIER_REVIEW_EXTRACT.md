# The "missing earlier review": identification and verbatim extract

**Identified.** Gate 1 found that the attempt log and `PvsNP_Round1.lean` cite a document with "Proposition 1", "Proposition 2" and open questions "Q1–Q3", which the supplied literature-review PDF does not contain. That document is the Advanced Research report produced earlier **in this same chat** (its text gives its status date as 30 December 2026):

> **"P versus NP: Literature Review, Known Barriers, and a Research Agenda (2026)"**, Advanced Research task `wf-a6ff7641-3763-8a9b-89d6-a348887ca382`

The full report is in this chat as a research-report card and can be exported from there into the project. Below are only the parts the attempt log depends on, copied verbatim except that the report's numbered source marks ([11], [36] and so on) are left out, followed by Gate 2's audit notes. In the verification pass the report was re-read through the research-report tool, and the extracts were checked against it. The report is AI-generated: it was not peer reviewed, and it cites many secondary sources (news sites, aggregators).

---

## Proposition 1 (verbatim)

> **Proposition 1 (established, folklore): P = NP ⟺ 3-SAT ∈ P**
>
> - **Statement.** P = NP if and only if 3-SAT ∈ P.
> - **Definitions and assumptions.** As in §1. 3-SAT is NP-complete under ≤_p (Cook–Levin plus clause splitting).
> - **Proof.** (⇒) 3-SAT ∈ NP = P. (⇐) Let L ∈ NP. By NP-hardness of 3-SAT there is a polynomial-time f with x ∈ L ⟺ f(x) ∈ 3-SAT, and |f(x)| ≤ q(|x|) for a polynomial q. If 3-SAT is decided in time p(m), then L is decided in time poly(|x|) + p(q(|x|)), which is polynomial. So NP ⊆ P, and P ⊆ NP holds trivially. ∎
> - **Independent verification.** Already machine-checked in Lean 4: the NPComplete library exposes `sat_InP_implies_PeqNP`, and there are threeSAT NP-completeness theorems. Isabelle and Coq developments exist as well.
> - **Counterexamples.** None. The statement is a theorem. It fails under non-standard reductions (e.g., if reductions were allowed exponential time).
> - **Literature.** Cook 1971; Karp 1972; Garey–Johnson 1979.
> - **Advances P vs NP?** No.

## Proposition 2 (verbatim)

> **Proposition 2 (new, elementary): superlinear Element Distinctness lower bounds cannot survive n^{1/2+δ}-fan-in oracle gates**
>
> - **Motivation.** The locality barrier says magnification-scale lower bounds need techniques that do *not* extend to circuits with small-fan-in oracle gates. It is natural to ask whether the 2026 Element Distinctness technique is local. The proposition answers this partially, at large fan-in.
> - **Definitions.**
>   - Let m ≥ 2 and ℓ = ⌈2 log₂ m⌉, and set n = mℓ.
>   - ED_n: {0,1}^n → {0,1} outputs 1 if and only if the m ℓ-bit blocks are pairwise distinct.
>   - A k-oracle circuit is a DAG whose gates are either fan-in-2 Boolean gates or "oracle gates" computing arbitrary Boolean functions of at most k inputs. Size is the number of gates; inputs are free.
> - **Statement.** For every ε ∈ (1/2, 1) and all sufficiently large n, ED_n has a ⌈n^ε⌉-oracle circuit of size at most 5n^{2−2ε} + 1 = o(n).
> - **Proof.**
>   - Setup. Let k = ⌈n^ε⌉ and b = ⌊k/(2ℓ)⌋ ≥ 1, which holds for large n because ℓ = O(log n). Partition the m blocks into g = ⌈m/b⌉ groups of at most b blocks each.
>   - Pair gates. For each unordered pair {i, j} of groups with i ≤ j, introduce an oracle gate G_{ij}. It reads the at most 2bℓ ≤ k input bits of groups i and j and outputs 1 if and only if two distinct blocks among them are equal.
>   - Correctness. ED_n = 1 if and only if every G_{ij} = 0. Any equal pair of distinct blocks lies in some groups i ≤ j and is detected by G_{ij}. Conversely, every G_{ij} detects only genuine collisions.
>   - Combining. Compute NOR of the P = g(g+1)/2 values with a tree of oracle gates of fan-in k. This uses at most ⌈(P − 1)/(k − 1)⌉ + 1 ≤ P gates for large n.
>   - Size bound. b ≥ k/(2ℓ) − 1 ≥ k/(2.5ℓ) for large n, so g ≤ m/b + 1 ≤ 2.5mℓ/k + 1 = 2.5n/k + 1. Hence P ≤ (g + 1)² /2 ≤ 3.2n²/k² + O(n/k) ≤ 4n^{2−2ε} for large n. Total size ≤ 2P + 1 ≤ 5n^{2−2ε} + 1 (crude constants). This is o(n) because 2 − 2ε < 1. ∎
> - **Corollary (relation to the 2026 bound).** Any proof technique that establishes ED_n ≥ Ω(n(log n)^σ), or even ≥ n, and that remains valid when arbitrary oracle gates of fan-in n^{1/2+δ} are allowed, must be invalid. The 2026 Element Distinctness technique is therefore necessarily non-local at fan-in n^{1/2+δ}.
> - **Independent verification strategy.**
>   - (i) Exhaustive computer check of correctness for m ≤ 8 with explicit gate counts.
>   - (ii) Lean 4 formalization. This is feasible: finite combinatorics over `Fin m → Fin (2^ℓ)` plus a counting lemma. CSLib circuit definitions could serve as the base.
>   - (iii) Ask an expert in hardness magnification to check the corollary's interpretation against the exact oracle-circuit model in CHOPRS.
> - **Potential counterexamples and weaknesses.**
>   - The result is sensitive to the model. If oracle gates must have fan-in n^{o(1)}, which I believe is the regime relevant to known magnification theorems, the proposition says nothing; for ε < 1/2 the construction is superlinear.
>   - If size counts wires rather than gates, the bound changes. Wires total ≤ P·k + P = O(n^{2−ε}), which is superlinear.
>   - The choice of ℓ (block length) matters only up to constants.
> - **Relationship to the literature.** This is a direct companion to the locality barrier (CHOPRS 2020/2022) and to the Element Distinctness bound derived from OpenAI's November 2026 Theorem 2.2. The block-pair construction is elementary and likely folklore in spirit. I found no prior statement of the corollary, but the search was limited.
> - **Advances P vs NP?** No. At most, it sharpens one diagnostic question for gap 1 in §6: does the ED technique already fail for n^{o(1)}-fan-in oracle gates? If it does, it is a candidate for escaping the locality barrier.

## Open conjectures Q1–Q3 (verbatim)

> - **Q1 (locality at small fan-in).** Is there σ > 0 such that every circuit with fan-in-2 gates and oracle gates of fan-in (log n)^{O(1)} computing ED_n has size Ω(n(log n)^σ)? A "no" (ED has near-linear polylog-fan-in oracle circuits) would show that the technique is non-local in the relevant regime. A sorting-network construction gives such circuits of size O(n log n), so any σ ≥ 1 is false in that model. The interesting range is 0 < σ < 1.
> - **Q2 (relativization of self-replay).** Does Williams's SPACE[O(n)] superlinear lower bound hold relative to every oracle, with the hard function and the circuits both given the oracle? If it relativizes, it cannot be extended to separate classes that coincide under some oracle.
> - **Q3 (algorithm → lower bound).** If #3-SAT is in deterministic time 2^{O(n log log n/√log n)}, does Williams's algorithmic method yield NEXP ⊄ SIZE(n^{1+ε}) for some ε > 0? The current yield is only Ω(n√log n) for E^NP.

---

## Gate 2 audit notes on these items

| Item | Finding | Status |
|---|---|---|
| Proposition 1 | Textbook. Its abstract form is `P_eq_NP_iff` in `PvsNP_Round1.lean` (05 §5.2). The cited Lean library `sat_InP_implies_PeqNP` (NPComplete) was not opened in Gate 2. | KNOWN (textbook); category A, evidence M |
| Proposition 2: statement | True. Exact gate counts for m = 2^10…2^30 at ε = 0.6, 0.75 and 0.9 all lie below 5n^{2−2ε} + 1 (`runs/prop2_size_check.out`). The construction's true leading constant is P ≈ 2n^{2−2ε}, because b ≈ k/(2ℓ). | PROVED (with the repair below) |
| Proposition 2: proof | **Arithmetic non-sequitur in the last step.** From "P ≤ 4n^{2−2ε}" it concludes "2P + 1 ≤ 5n^{2−2ε} + 1"; that gives only 8n^{2−2ε} + 1. Repair: total gates = P + ⌈(P−1)/(k−1)⌉ ≤ P(1 + 1/(k−1)) + 1, and P ≤ (3.125 + o(1))·n^{2−2ε} from the proof's own bounds. Then the total is ≤ 5n^{2−2ε} + 1 for large n. The intermediate "2P + 1" bound also fails numerically for small n at ε = 0.9 (m = 2^10 and 2^14). | INCOMPLETE as written; statement survives |
| Proposition 2: correctness core | Formalised as the trivial `injective_iff_groupPairs`. | FORMALLY VERIFIED (core only) |
| Proposition 2: "new" label | A routine block-pair construction. Superseded by Result B (any n^ε) and by the classical fact that ED reduces to sorting. The report itself calls the construction "likely folklore in spirit" and its search "limited", so the heading's "new" overstates its own text. | Category B, not new |
| Proposition 2: stated weaknesses | Both are correct. For ε < 1/2 the construction is superlinear (2 − 2ε > 1). Counting wires gives P·k + P = O(n^{2−ε}), also superlinear. Of the report's verification strategy, step (i) was not done as stated: Gate 2 counted gates exactly for m = 2^10…2^30 (`runs/prop2_size_check.out`) but ran no exhaustive correctness check for m ≤ 8. Step (ii) is done only for the correctness core (the Lean lemma `injective_iff_groupPairs`); the counting lemma is not formalised. Step (iii) was not done. | weaknesses correct; strategy (i)–(iii) not carried out |
| Q1 | The side claim "sorting-network construction gives O(n log n)" holds via an O(m log m)-comparator network (AKS, from memory) with 2ℓ fan-in-2ℓ oracle gates per comparator. Q1 itself is still **open**. Proposition B′ shows sorter networks cannot reach n(log n)^{o(1)}. **Erratum (verification pass):** circuits of size O(n log n) refute Ω(n(log n)^σ) only for σ > 1, not at σ = 1. So "any σ ≥ 1 is false" should read "any σ > 1 is false", and the interesting range is 0 < σ ≤ 1, not 0 < σ < 1. | CONJECTURE (open); side claim KNOWN (M); one boundary error, INCORRECT as written |
| Q2 | **Answered, and already known:** a superlinear lower bound for linear space cannot relativize or algebrize. This follows from Aaronson–Wigderson Theorem 5.6 (2008/2009) by padding, and from Chen–Hu–Ren 2026 Theorem 5. Result A re-derives it. See 06 §3. | KNOWN (category A) |
| Q3 | Open. Not attempted in Round 1 or Gate 2. | CONJECTURE |
| Citation error in the report | Source [47] (arXiv:2611.30887) is cited next to the Mishra–Santhanam ECCC report for an AI-disclosure statement. The arXiv page is a different paper: Yianni and Allahyar, "A (17/7 − o(1))n Circuit Lower Bound for Binary-Encoded 3-SAT", 24 Nov 2026, with no AI disclosure on its page. | INCORRECT citation |
