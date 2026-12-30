# 12 — Is any new theorem reachable? (skeptical audit)

Prepared 2026-12-30, about 02:00 UTC. Inputs: only the verified Round 2 state (Gates 1–3). Nothing new was run, and no originals were touched.

## 1. Area by area

**Result A (SPACE^{Ã}[O(n)] ⊆ SIZE^A[O(n)]).**
- Chen–Hu–Ren Thm 1.5 gives BPE^{Ã} ⊆ SIZE^A[O(n)]. With the query tape counted, SPACE^{Ã}[O(n)] ⊆ E^{Ã} ⊆ BPE^{Ã}, so A is a corollary.
- The only possible extra is the explicit count (4 gates, λ + 4 wires). Anyone who knows the Wilson technique can read that off: a single oracle gate answers the padded query. Even if CHR count gates rather than wires, "linear wires" is a change of bookkeeping, not a theorem.
- Strengthening A to a bigger class runs straight into CHR's own results, which are stated by people who know the area better.
- **Nothing new is reachable here.**

**Result B (ED with oracle gates).**
- The n^ε case is proved (conditional on Leighton). Its novelty is at most an observation about a 5-week-old unrefereed claim.
- The natural next theorem would be a lower bound at polylog fan-in. Circuits with fan-in-2 gates are a special case of polylog-fan-in oracle circuits. So any lower bound of the form n(log n)^δ in the full polylog-fan-in model would immediately give the same bound for ordinary Boolean circuits. That is stronger than the OpenAI claim and is a central open problem.
- **That route is out of reach.** Only restricted models are possible (§2).

**T2 circuits.**
- Everything proved is known (Dunne, Schnorr, and very likely Knuth's tables for n ≤ 4).
- The q < p completeness proof is a standard lexicographic-normal-form argument; SAT-based exact-synthesis papers use such rules.
- C(T2₅) is a *computation*. It is probably already tabulated (unchecked: Knuth TAOCP 7.1.2), and even if not, it is a data point, not a theorem with consequences.

## 2. The one narrow target, and why it fails as "new"

**Target T (restricted model).** Let keys come from a totally ordered set, with at least m distinct values available. A *t-sorter query* names a set S of at most t positions and returns the weak order (ties included) of the keys in S. Any algorithm, even an adaptive one, that decides ED_m using only such queries makes at least ⌈log₂(m!) / log₂(t!)⌉ queries on some input.

**Proof (self-contained; every step checked).**
1. Consider the query tree, run only on inputs with distinct keys. On such inputs every answer is a strict order of at most t keys, so each node has at most t! children. With d queries there are at most (t!)^d leaves reachable by distinct inputs.
2. **Claim:** two distinct inputs x and y whose relative orders π and σ differ cannot reach the same leaf. Suppose they do.
   - Since π ≠ σ, some pair (i, j) that is *adjacent* in x's sorted order (x_i < x_j, no x_k strictly between) is inverted in y. Otherwise every adjacent relation of π holds in σ, and by transitivity σ = π.
   - x and y receive the same answers, so they ask the same queries. If some query contained both i and j, its answer would order i, j differently for x and y. So no query on this path contains both i and j.
   - Let x′ be x with x_j replaced by x_i. For a query S containing j but not i, each k ∈ S \ {j} satisfies x_k < x_i ⇔ x_k < x_j, because the pair is adjacent and the keys are distinct. So S's answer is unchanged. Queries without j are trivially unchanged.
   - So x′ reaches the same leaf, whose answer is "distinct", but x′ has a repeated key. This contradicts correctness.
3. So leaves reachable by distinct inputs are at least m! (one per order), and therefore d ≥ log₂(m!)/log₂(t!). ∎

**Why this is not a new theorem.**
- **Solved / known:** the t = 2 case is the classical Ω(m log m) comparison lower bound for element distinctness. The adjacent-pair adversary used in step 2 is the standard textbook argument (Dobkin–Lipton 1979 / Ben-Or 1983 for stronger models; named from memory, not re-checked). Going from 2 to t only changes the branching factor in step 1, which is folklore.
- **Trivial in the circuit measure:** charge each t-sorter as one oracle gate. With ℓ ≈ 2 log m and n = mℓ, the bound becomes about m·log m/(t log t) ≈ n/(2t log t). That is **sublinear**, so it says nothing about O(n) circuits. It only becomes n log n / log log n if each sorter costs t·ℓ gates, which is Prop. B′ again: a statement about one *method*, not about ED.
- **The exact missing lemma** that would make T matter is a simulation lemma of the form: "any circuit of arbitrary fan-in-k gates computing ED can be converted, with small loss, into a t-sorter query algorithm." No such lemma exists, and it cannot be true in general: arbitrary gates can hash and do arithmetic, which comparisons cannot. Proving anything close to it for general gates would imply superlinear lower bounds for ordinary circuits. **I stop here rather than paper over that gap.**

## 3. Verdict

**No new theorem viable** from the existing artifacts. The best candidate (T) is correct but known in substance and too weak in the circuit model. Every route to a genuinely new statement needs either a breakthrough-level lemma (§2) or a literature check that may show the item is already done (C(T2₅); see 08 Q2).
