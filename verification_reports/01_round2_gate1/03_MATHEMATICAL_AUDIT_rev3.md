# 03 — Mathematical audit, revision 3: Part I (Results A and B)

Prepared 2026-12-29, about 22:20 UTC (3:50 AM IST, 30 Dec). This revision **adds Part I**, now that the Round 1 bundle has arrived. Earlier drafts are preserved unchanged:
- `03_MATHEMATICAL_AUDIT.md` (rev 1): Parts II and III.
- `03_MATHEMATICAL_AUDIT_rev2.md`: replaces II.3, II.5 and Part III of rev 1.
- This file (rev 3): Part I, the attempt log's Routes 1 and 2 (mathematical content only), and an update to the Locality note now that `ed_local.py` has been read.

**Sources (originals, unchanged, in `/round1_originals/`, hashes in `01_COMPLETE_FILE_MANIFEST_rev2.md`):** `P_vs_NP_-_attempt_log__round_1.pdf` (12 pages, dated 30 Dec 2026, called **AL** below), `ed_local.py`, `PvsNP_Round1.lean`, `round1_results.txt`.

**Scope rule.** This is Gate 1, so no Round 1 program or Lean file was run. Running them is Gate 2. Where a proof step relies on a Lean lemma, I read the Lean *statement* and checked that it says what the proof needs. Whether it compiles stays **UNVERIFIED** until Gate 2. AL and `round1_results.txt` report a successful Lean 4.37.1 run, but that is Round 1's report, not my check. I wrote and ran my own small arithmetic checks (`scripts/gate1_independent_checks.py`). These are part of the counterexample search, not a re-run of Round 1 code.

**Source-status words** are as in rev 1: **opened** (read during this audit), **located** (bibliographic record confirmed), **from memory**.

---

# Part I.A — Result A: SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)]

## A.1 Exact statement (AL p. 5, verbatim in substance)

> There is a language A ⊆ {0,1}* such that, with Ã its multilinear extension, SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)]. Concretely, each such language has, for every n ≥ 1, an A-oracle circuit with 4 gates and O(n) wires.

**Corollary (AL p. 5).** For every s(n) = ω(n), the separation "SPACE[O(n)] ⊄ SIZE[s(n)]" neither relativizes nor algebrizes.

**Step 4 (AL p. 6).** SPACE^A[O(n)] ⊆ SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)].

## A.2 Definitions

| Item | AL's definition | Auditor's notes |
|---|---|---|
| Oracle machine | Deterministic multitape TM with a query tape that **counts toward the space bound**. | Standard, but a convention (see A.9). Input tape read-only and not counted (implicit). |
| Algebraic query | Names m, a finite field F, a point z ∈ F^m; receives Ã_{m,F}(z). | The encoding of (m, F, z) is not fixed. The proof needs only one property of it (A.6, missing lemma L1). |
| Ã_{m,F} | The unique multilinear polynomial over F agreeing with A on {0,1}^m. | See A.5 step 6. |
| SIZE^A[w] | Fan-in-2 Boolean gates plus A-oracle gates of any fan-in, **at most w wires**. Attributed to "Wilson's convention". | The size measure is the wire count. The attribution to Wilson is UNVERIFIED (Wilson's paper not opened). |
| SPACE^Ã[O(n)] | Languages decided by some oracle TM with oracle Ã in space O(n). | Must be read as "halts on every input within the space bound". |

## A.3 Assumptions

1. The query tape counts toward space (stated).
2. Every encoding of an algebraic query with dimension m has length ≥ m (**not stated**; missing lemma L1).
3. n ≥ 1 for the circuit (stated; n = 0 is handled separately in A.7).
4. A fixed enumeration M_1, M_2, … of oracle TMs (stated).

## A.4 What must be checked (from your directive)

Oracle construction · padding · unique decoding · length inequalities · query-length restriction · multilinear extension and field assumptions · space accounting · query-tape conventions · oracle-gate fan-in · Boolean gate conventions · gate vs wire count · uniformity · relativization · algebrization · comparison with Wilson (1985) and Aaronson–Wigderson (2008). Each item is covered below.

## A.5 Step-by-step reconstruction

**Step 1: padding.** π(i, c, x) = 1^i 0 1^c 0 x 0 1^{(c+1)n+1}, with i, c ≥ 1 and n = |x|.
- *Length.* i + 1 + c + 1 + n + 1 + (c+1)n + 1 = (c+2)n + i + c + 4 = λ. ✓
- *Unique decoding (independent proof).* Given y, the first 0 is at position i+1, which determines i ≥ 1. The next 0 determines c ≥ 1. Then n is forced by the length: n = (|y| − i − c − 4)/(c + 2), which must be a nonnegative integer. Then x is the next n bits, followed by one 0 and (c+1)n + 1 ones. Every piece is determined, so π is injective, and membership "y = π(i, c, x) for some (i, c, x)" is decidable. ✓ Note that x may contain 0s; that is harmless because x's length comes from |y|, not from a delimiter.
- *Machine check (auditor's own script, not Round 1 code).* All 3,175 triples with i, c ≤ 5 and n ≤ 6 decode correctly. No two triples share a string, and the length formula holds.

**Step 2: length inequality.** c · max(n, 1) < λ. For n ≥ 1: cn < (c+2)n + i + c + 4. For n = 0: c < i + c + 4. ✓ (also machine-checked above)

**Step 3: query lengths.** Suppose M_i runs with oracle Ã in space c·max(n, 1), counting the query tape. Then every query it writes has length ≤ c·max(n, 1). By missing lemma **L1**, a query naming dimension m has length ≥ m (z ∈ F^m has m coordinates, each needing ≥ 1 symbol). So m ≤ c·max(n, 1) < λ. ✓
*Inference check:* this is exactly where the query-tape convention is used. Without it, a linear-space machine could build a query of length > λ (for example, by writing it on a write-only, uncounted tape). Then A at length λ could depend on itself, and the definition in step 4 would be circular. AL lists this weak point itself (p. 6). ✓

**Step 4: defining A by induction on length.** Assume A is fixed on all lengths < L. Then every Ã_{m,F} with m < L is fixed (step 6). For y of length L: if y = π(i, c, x), put y ∈ A iff M_i^Ã accepts x **without exceeding** space c·max(n, 1). Any other y is not in A. By step 3, M_i only consults Ã at dimensions m < L, which are already fixed. So A is well defined.
*Inference check on "infinite loops are detected by counting configurations" (AL):* this is **not needed** for A to be well defined. "M_i^Ã accepts x within the space bound" is a well-defined predicate whether or not M_i halts, because a non-halting run simply does not accept. The configuration-counting remark would matter only if one wanted A to be decidable. Nothing in the proof needs that. **Harmless, unnecessary step.**

**Step 5: circuits.** Let L ∈ SPACE^Ã[O(n)]. Then some M_i decides L, halting on every input in space ≤ c'n + c''. Choose c ≥ c' + c'' so that the space is ≤ c·max(n, 1) for every n ≥ 0 (**AL skips this constant-adjustment step**; it is routine). Then for every x: x ∈ L ⇔ M_i^Ã accepts x within space c·max(n,1) ⇔ π(i, c, x) ∈ A. For n ≥ 1 the circuit is:
- g1 = ¬x_1; g2 = x_1 ∨ g1 (constant 1); g3 = ¬g2 (constant 0). That is 3 Boolean gates (if only fan-in-2 gates are allowed, write ¬x_1 as NAND(x_1, x_1); the count is the same).
- One A-oracle gate fed the λ-bit string π(i, c, x), wired from g2, g3 and the input bits.
- **Gates:** 4. **Wires:** 1 + 2 + 1 + λ = λ + 4 = (c+2)n + i + c + 8, which is O(n) for fixed L. ✓ This matches AL's "λ + 4".

**Step 6: multilinear extension.** For any field F (finite or not, any characteristic, including GF(2)) and any m ≥ 0:
Ã_{m,F}(z) = Σ_{b ∈ {0,1}^m} A(b) · Π_{k=1}^{m} (z_k b_k + (1 − z_k)(1 − b_k)).
- *Agrees with A on {0,1}^m:* for Boolean z, the product is 1 exactly when b = z. ✓
- *Multilinear:* each variable has degree ≤ 1. ✓
- *Unique:* the 2^m multilinear monomials, restricted to {0,1}^m, are linearly independent over any field. So a multilinear polynomial is determined by its 2^m Boolean values. ✓ (standard; proved by induction on m)
- *m = 0:* Ã is the constant A(empty string). ✓
- *Depends only on A at length m:* immediate from the formula. ✓ This is what step 4 needs.
- *Validity as an Aaronson–Wigderson extension:* AW's definition (from memory; the paper is located but not read) asks for an extension of bounded multidegree that agrees with A on Boolean points. Multidegree 1 qualifies. **UNVERIFIED** against the paper's exact definition, which must be read in Gate 2.

**Step 7: from A to Ã (AL step 4).** "A query to A is a query to Ã at a Boolean point." This is true, with one detail: the Ã-query must also name m and F (for example F = GF(2)). The query is therefore longer by an additive O(log m) plus the length of a field description, and the space stays O(n). AL omits this; it is harmless. ✓

## A.6 Missing lemmas

- **L1 (query length ≥ dimension).** Needed in step 3. True for every reasonable encoding, but it must be stated as an assumption on the query format.
- **L2 (constant adjustment).** For every L ∈ SPACE[O(n)] there is a c with space ≤ c·max(n, 1) on all inputs. Routine.
- **L3 (AW extension definition).** Multilinear extensions satisfy AW's definition of an extension oracle. Needs the paper.

## A.7 Counterexample search

- *Padding:* exhaustive check for small parameters passed (A.5 step 1).
- *n = 0:* the circuit in step 5 uses x_1, which does not exist when n = 0. AL restricts the statement to n ≥ 1, so this is not an error, but SIZE classes are usually stated for all n. For n = 0 a circuit can output the constant [ε ∈ L]. That needs a constant wire or gate with no input, which depends on the model's conventions. **Convention gap only.**
- *Space classes with uncounted query tape:* the inclusion can fail as written (step 3). This is an assumption, not a counterexample.
- *Oracle gates of bounded fan-in:* with fan-in k = O(1), one oracle gate sees O(1) bits and cannot carry the padded string. The proof does not apply. AL says so itself. Not a counterexample, because the statement allows any fan-in.
- *Small n with an ω(n) size bound (corollary):* "SIZE^A[s(n)]" must be read "for all sufficiently large n" (or with s(n) ≥ some minimum), because s(n) = ω(n) can be tiny for small n. Then SIZE^A[O(n)] ⊆ SIZE^A[s(n)]. **Convention gap**, harmless.

No counterexample found.

## A.8 Comparison with the literature

| Source | Status | What it says (only what was checked) | Relation to Result A |
|---|---|---|---|
| C. B. Wilson, *Relativized circuit complexity*, J. Comput. Syst. Sci. 31(2) (1985) 169–181, DOI 10.1016/0022-0000(85)90040-6 | **located** (scilit record; no abstract there) | Through Aaronson 2005 (**opened**): Wilson "gave relativized worlds where NP and P^NP have linear-size circuits". | Same technique family: oracles under which a class has linear-size oracle circuits. AL's specific claim, "P^NP has (2n + o(n))-size circuits", is **UNVERIFIED** (the constant is not checked). |
| S. Aaronson, *Oracles Are Subtle But Not Malicious*, arXiv:cs/0504048 (CCC 2006) | **opened** (abstract and intro) | Oracle relative to which PP has linear-size circuits. | Same pattern, for PP. |
| S. Aaronson, A. Wigderson, *Algebrization*, ACM TOCT 1(1) 2009, DOI 10.1145/1490270.1490272 | **located** | Not read. | The corollary uses AW's definition of an algebrizing separation (C^Ã ⊄ D^A for all A, Ã). AL quotes it the same way as rev 1 of this audit did from memory. Exact wording must be checked. |
| R. Williams, *A Simpler Superlinear Circuit Lower Bound for Linear Space*, 13 Dec 2026, people.csail.mit.edu/rrw/ai-findings/superlinear-circuits-simpler.pdf | **opened** (summary) | U_n computable in space O(n); every fan-in-2 circuit for U_n has size Ω(n(log n)^{1/88}); size counts gates. A variant is in alternating linear time. The note does **not** discuss relativization or algebrization. | This is the "2026 claim" behind the corollary. It is **unrefereed**. AL's description of it matches what the note says. |
| arXiv:2511.14038, "New Algebrization Barriers to Circuit Lower Bounds via Communication Complexity of Missing-String" | **UNVERIFIED LEAD** (title seen in search only) | — | May contain closely related statements. Must be read before any novelty judgement. |

**Novelty.** AL labels Result A "Proved by hand here, likely folklore" and says "I found no write-up of this exact linear-space statement". I agree with "likely folklore". The proof is a direct instance of the standard padding/universal-oracle trick (the same idea as Wilson's and Aaronson's oracles, as far as the opened sources show). Under your rules, "not found" is not evidence of novelty, and one lead is unread. **Classification: KNOWN TECHNIQUE; exact statement not located; POTENTIALLY NEW is not justified.**

## A.9 Exact conclusion justified

Under the conventions (query tape counted, L1, wire-count measure, unbounded oracle fan-in, n ≥ 1):
1. There is an A with SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)], witnessed by circuits with 4 gates (3 Boolean, 1 oracle) and λ + 4 = O(n) wires. **PROVED.**
2. Hence SPACE^A[O(n)] ⊆ SIZE^A[O(n)] (relativized version). **PROVED.**
3. Hence any proof of SPACE[O(n)] ⊄ SIZE[s(n)] with s = ω(n) cannot relativize, and cannot algebrize in AW's sense, assuming AW's definitions are as quoted. **PROVED, conditional on L3 and the exact AW definition.**
4. "Both 2026 claims must be non-relativizing and non-algebrizing" follows from item 3 **if** those claims are correct and imply SPACE[O(n)] ⊄ SIZE[s(n)]. For Williams' U_n this is what the note states. For Element Distinctness, it holds because ED is in logarithmic space (compare all pairs with two counters, **PROVED**, standard), so ED ∈ SPACE[O(n)]. The ATIME[O(n)] variant needs "alternating linear time ⊆ linear space relative to any oracle". That is standard unrelativized (from memory). The oracle version depends on how alternating machines query oracles, so it is **UNVERIFIED** as stated.

## A.10 What Result A does NOT establish

- It does not show any 2026 claim is correct or incorrect.
- It is not a lower bound and not a separation. It is a **necessary condition** on future proofs (they must be non-relativizing and non-algebrizing).
- It says nothing about natural proofs or locality.
- It is not formalised: core Lean and the project's Lean files have no oracle-machine model (AL says so; `PvsNP_Round1.lean` contains nothing about Result A).
- It does not advance P vs NP (AL agrees).

**Status: PROVED** (with the three missing lemmas stated as assumptions). **INCOMPLETE as written in AL** (L1 and L2 are unstated, and the AW definition is unchecked). Classification: B/C, a known technique with a new presentation. Not POTENTIALLY NEW.

---

# Part I.B — Result B: Element Distinctness via columnsort

## B.1 Exact statement (AL p. 7, Proposition B)

> Take m = 2^e keys of ℓ bits, n = mℓ, and integers 4 ≤ τ < e. ED(m,ℓ) is computed by a circuit of oracle gates with fan-in at most 2^τ·ℓ and at most n·4^D + 2m gates. Here D is the least j with 2^j(e−3) ≤ 3^j(τ−3). In particular the size is at most 4n((e−3)/(τ−3))^γ + 2m, where γ = log_{3/2} 4 ≈ 3.419.

Corollaries 1–3 and Proposition B′ (AL pp. 7–8) are audited in B.8.

## B.2 Definitions

- ED(m,ℓ)(x_1, …, x_m) = 1 iff the m ℓ-bit blocks are pairwise distinct. (If 2^ℓ < m, ED ≡ 0.)
- **Oracle gate of fan-in k:** computes **any** Boolean function of at most k inputs, with one output. Size = number of gates. Wires are not counted.
- **Columnsort (Leighton 1985):** sorts an r × s array (column-major) when s | r and r ≥ 2(s−1)², using four rounds of column sorts separated by fixed permutations (transpose, untranspose, shift, unshift).
- **e, τ:** m = 2^e. Sorters on ≤ 2^τ keys are "base" sorters, done by oracle gates.

## B.3 Assumptions

1. **Leighton's theorem** (columnsort sorts under its preconditions). It is used, not proved, in AL and in Lean. **KNOWN RESULT as a citation, UNVERIFIED in this audit**: IEEE Trans. Computers C-34(4), 1985 is not located or opened. AL says Round 1 opened CLRS Problem 8-7 for the conditions.
2. m is a power of two. General m is not covered (see B.7).
3. 4 ≤ τ < e.
4. Oracle gates are arbitrary functions, so the model is much stronger than ordinary circuits.

## B.4 What must be checked (from your directive)

Columnsort preconditions · number of rows and columns · divisibility and rounding · recursion · number of sorting stages · comparator (sorter) count · oracle gate count · wire count · fan-in · depth · work recurrence · base cases · asymptotics · integer rounding · duplicates · correctness of the final test · what changes at polylog fan-in · what columnsort can and cannot do. Each item is covered below.

## B.5 Step-by-step reconstruction

**Step 1: shape and preconditions.** For a non-base level with 2^e keys (e ≥ 4): a = ⌊(e−1)/3⌋, s = 2^a columns, r = 2^{e−a} rows.
- a ≥ 1 ⇔ e ≥ 4 ✓. So s ≥ 2.
- s | r ⇔ a ≤ e − a ✓ (since 3a ≤ e − 1).
- r ≥ 2s² ⇔ e − a ≥ 2a + 1 ⇔ 3a ≤ e − 1 ✓. And 2s² ≥ 2(s−1)², so Leighton's condition holds. CLRS's stricter r ≥ 2s² also holds.
- r is even (e − a ≥ 3), so the half-columns of round 4 have r/2 keys exactly. ✓ **No rounding is needed anywhere**, because everything is a power of two.
- Lean `shape` states exactly the exponent inequalities 1 ≤ a, 2a+1 ≤ e−a, a ≤ e−a for e ≥ 4 (**statement read**; compilation UNVERIFIED). The translation from exponents to "s | r, r ≥ 2s²" is outside Lean but immediate for powers of two.
- Auditor's own check: all three conditions, plus r even, hold for every 4 ≤ e < 400.

**Step 2: the network (read from `ed_local.py`, not run).** `sort_network` does: sort columns → transpose (column-major position p goes to row-major position p) → sort columns → inverse transpose → sort columns → shifted round: sort the first half-column (r/2 keys), the s−1 straddling columns (r keys each), and the last half-column (r/2 keys) → unshift (identity on linear order).
I checked the index formulas against the column-major/row-major description: `w[(p % s)*r + p//s] = v[p]` lays the column-major sequence down in row-major order. ✓ Sorting a column padded with −∞/+∞ is the same as sorting its real keys, which is what the code does. ✓ So the code implements columnsort's 8 steps, with **4 rounds of column sorts**.

**Step 3: recursion and base case.** Each column sort is itself sorted recursively: r keys → exponent e − a; half-columns → e − a − 1. Base: e ≤ τ or e ≤ 3, one sorter on 2^e ≤ 2^{max(τ,3)} keys. With τ ≥ 4 the base sorter has ≤ 2^τ keys.

**Step 4: work recurrence.** Let W(e) be the number of keys passing through base sorters.
W(e) = 3s·W(e−a) + (s−1)·W(e−a) + 2·W(e−a−1), and W(e) = 2^e at the base.
This matches the code (`W`) and the Lean definition (statement read). ✓ The auditor's independent recomputation gives W(3,5) = 464, W(3,6) = 3,376, W(4,8) = 14,176, W(6,12) = 244,096, D(3,8) = 4, matching the values AL and the Lean `#guard` lines quote.

**Step 5: work bound W ≤ 2^e · 4^D.** *Proof idea:* at each level, every key passes through exactly 4 column sorts, which multiplies by 4. Half-columns are smaller instances, and depth is monotone (Lean `D_mono`), so their work is bounded the same way. Induction gives W ≤ 2^e · 4^{D(e)}. Lean `W_le` states exactly this (statement read; compilation UNVERIFIED). Auditor's own check: holds for all 5 ≤ e < 200, 4 ≤ τ < e.

**Step 6: depth bound.** `shrink`: 3(e − a − 3) ≤ 2(e − 3). *Independent proof:* write e = 3q + t with t ∈ {0,1,2}. Then a = q − 1 (t = 0) or q (t = 1, 2), and a ≥ (e−3)/3 in every case, so e − a − 3 ≤ (2/3)(e − 3). ✓ So (e − 3) shrinks by a factor ≥ 3/2 per level. Hence if 2^j(e−3) ≤ 3^j(τ−3) then D ≤ j (Lean `D_le`; base case uses truncated subtraction correctly: e − 3 ≤ τ − 3 forces e ≤ 3 or e ≤ τ). ✓
*Note:* D here is the **recursion depth**, not circuit depth. Circuit depth (in oracle gates) is ≤ 4^D for the sorting stage (4 sequential rounds per level; parallel pieces), plus O(log m / log k) for the final AND tree. AL does not state circuit depth. **Not claimed, not needed.**

**Step 7: gate count.** A base sorter on q keys is implemented by q·ℓ oracle gates (one per output bit), each a function of all q·ℓ input bits. So the fan-in is q·ℓ ≤ 2^τ·ℓ. Sorting stage: ℓ·W ≤ ℓ·2^e·4^D = n·4^D gates. ✓
*Code detail:* `ed_circuit_size` uses fan-in max(2^{max(τ,3)}·ℓ, 2ℓ). For τ ≥ 4 this is 2^τ·ℓ, as stated. For τ ≤ 3 it is 8ℓ, so **the "2^τ·ℓ" formula is wrong for τ < 3**. That case is outside Proposition B, but it matters for the large-n table (B.8).

**Step 8: final test and duplicates.** After sorting, equal keys are adjacent. Lean `nodup_iff_adjDistinct` states: for a list of naturals sorted by ≤, Nodup ⇔ neighbouring entries differ (statement read). The independent argument: if x_i = x_j with i < j in a sorted list, then every entry between them equals both, so in particular x_i = x_{i+1}. ✓ Duplicates are therefore handled correctly; sorting is stable or not, it does not matter. Then m − 1 "not equal" gates (fan-in 2ℓ ≤ 2^τℓ) and an AND tree with ⌈(m−2)/(k−1)⌉ ≤ m gates. Total extra ≤ 2m. ✓

**Step 9: closed form.** D = ⌈log_{3/2}((e−3)/(τ−3))⌉ ≤ log_{3/2}(R) + 1 with R = (e−3)/(τ−3). So 4^D ≤ 4·R^{log_{3/2}4} = 4R^γ, with γ = ln 4 / ln 1.5 ≈ 3.419. ✓ Size ≤ 4nR^γ + 2m. Auditor's check: W/(2^e·4R^γ) ≤ 0.983 for all 5 ≤ e < 200, 4 ≤ τ < e (so the bound holds but is fairly tight; AL's "largest ratio 0.89" is a different ratio, which includes the +2m term with ℓ = 1).

## B.6 Inference check: summary

All nine steps follow, **given Leighton's theorem**. The Lean lemmas, as stated, match the counting steps the proof uses. The link "Lean's W = the actual construction's work" is made only by Python and `#guard` tests (AL says so too).

## B.7 Missing lemmas, gaps and counterexample search

| # | Issue | Severity |
|---|---|---|
| B-g1 | **Leighton's theorem is assumed.** Correctness of the whole construction rests on it. It is tested by computer (Gate 2 will re-run), not proved. | Main dependency. |
| B-g2 | **m must be a power of two.** For general m, pad with dummy keys that are distinct from each other and from all real keys. For example, add a flag bit (real: 0‖x; dummy: 1‖index). This at most doubles m and adds one bit, so O(n) is kept. AL does not state this. | Gap, easily closed. |
| B-g3 | **If 2^ℓ < m, ED ≡ 0**, and the construction is trivially correct. Relevant to testing: in `round1_results.txt`, the m = 64, ℓ = 4 gate-level test has "0 distinct, 400 with a collision", because 16 < 64 keys makes distinct inputs impossible. AL's "1,600 of 1,600 agree" therefore includes 400 inputs where the correct answer is forced. | Weakens the reported test (Gate 2 detail). |
| B-g4 | **Fan-in formula for τ ≤ 3** is 8ℓ, not 2^τℓ (step 7). | Outside Prop. B; affects table rows. |
| B-g5 | **The large-n table misses its fan-in targets.** In `round1_results.txt` [4], whenever τ is clamped to 3 the actual fan-in exceeds the target. Example: e = 20, target n^{1/4} ≈ 80.5, actual fan-in 320. These rows are also outside Prop. B (τ ≥ 4 required). The doc's headline example (n ≈ 10^14, fan-in n^{1/4}, about 4,000n gates) uses τ = 5 and fan-in 2,560 ≤ n^{1/4} ≈ 3,062, so it is consistent. | Presentation error in the table; headline example OK. |
| B-g6 | **Wire count is superlinear**: each gate has up to 2^τ·ℓ inputs. AL states this. | Scope, honestly stated. |
| B-g7 | **Constants are enormous** (4(1/ε)^{3.42}). AL states this. | Scope. |

Auditor's own arithmetic checks (shape, shrink, W and D recurrences, work and closed-form bounds) found no counterexample for 4 ≤ e < 400 (shape) and 5 ≤ e < 200 (bounds).

## B.8 Corollaries and Proposition B′

- **Corollary 1 (fan-in n^ε, ℓ = O(log n) ⇒ size O(n)).** Choose τ = ⌊ε log₂ n − log₂ ℓ⌋, so 2^τℓ ≤ n^ε. Then e = log₂(n/ℓ), and R = (e−3)/(τ−3) → 1/ε. Size ≤ 4n(1/ε + o(1))^γ + 2m = O(n). ✓ **PROVED given Prop. B** (needs τ ≥ 4, true for large n).
- **Corollary 2 (fan-in 2^{(log n)^{1−δ}}).** R ≈ (log n)^δ, so size ≤ (4 + o(1))·n·(log n)^{γδ}. ✓ **PROVED given Prop. B**, asymptotically.
- **Corollary 3 ("no localizing proof").** If an argument proved ED ∉ SIZE[n(log n)^σ] and the same argument worked for circuits with arbitrary oracle gates of fan-in n^ε (or 2^{(log n)^{1−δ}} with γδ < σ), it would prove a false statement, by Corollaries 1 and 2. ✓ **PROVED as a conditional.** It concerns only the specific ED lower bound in the ℓ = O(log n) regime. If the claimed bound is for a different ℓ, the comparison must be redone.
- **Proposition B′ (limit of sorting-network constructions).** Claim: any circuit implementing a network of sorters on ≤ t keys, with one gate per output bit, has ≥ ℓ·log₂(m!)/log₂ t gates.
  *Independent proof:* fix m distinct keys (this needs ℓ ≥ log₂ m). The network must route each of the m! input orders to sorted order, so the m! routings it uses are all different. Each sorter on q keys contributes at most q! behaviours, so Π q_i! ≥ m!. Hence Σ log₂(q_i!) ≥ log₂(m!), and log₂(q!) ≤ q log₂ q ≤ q log₂ t. So W = Σ q_i ≥ log₂(m!)/log₂ t, and gates = ℓW. ✓
  *Scope:* this is a lower bound **for this construction method only**, not for ED. AL says so. At polylog fan-in, t ≤ (log n)^{O(1)}, so the bound is about n·log n / log log n. AL's "far above n(log n)^σ" holds **only if σ < 1**. **Condition unstated in AL.**

## B.9 Comparison with the literature

| Source | Status | Relation |
|---|---|---|
| Leighton, *Tight bounds on the complexity of parallel sorting*, IEEE Trans. Computers C-34(4), 1985 (title from memory) | **UNVERIFIED** (not located in this audit) | Source of columnsort. Needed for B-g1. |
| CLRS, Problem 8-7 (columnsort) | **UNVERIFIED** in this audit (AL says Round 1 opened it) | States r ≥ 2s² (stricter); satisfied here. |
| Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam, ITCS 2020, arXiv:1911.08297 | **opened** (rev 1) | Locality barrier: oracle fan-in N^ε (MCSP/Formula-XOR frontier) and poly(n) (MKtP/AC0-XOR frontier). AL says the MKtP frontier uses (log N)^d fan-in. With N = 2^n that is consistent with "poly(n)", so there is no contradiction, just different notation. Result B reaches fan-in n^ε, i.e. small polynomial in the input length of ED. It does **not** reach polylog. AL says this correctly. |
| Williams, 13 Dec 2026 note | **opened** (summary) | States an OpenAI internal model proved ED needs more than O(n(log n)^α) circuit size, citing [Ope26c]. The note does **not** call it "Theorem 2.2". AL's "OpenAI's Theorem 2.2" label is **UNVERIFIED**. |
| News items "Zamir and Williams find OpenAI proof hides 1970s circuit bound" and similar (seen in search) | **UNVERIFIED LEADS** (not opened) | May bear on whether the ED lower bound is new or follows from older work. Must be read before interpreting Corollary 3. |
| Review's "Proposition 2 (fan-in n^{1/2+δ})" and "Q1/Q2/Q3" | **MISSING SOURCE** | AL and `PvsNP_Round1.lean` cite an earlier review/report that has these numbered items. The supplied literature-review PDF has **no** Propositions or Q1–Q3. A different document from the other workspace is missing. See manifest rev 2. |

**Novelty.** AL: "Proved here with computer checks; likely folklore … Only the application to the November 2026 claim is new". Sorting-based ED and columnsort are classical (from memory). Applying them to a 2026 claim may be new as an *observation*, but its interest depends on unverified 2026 claims and unread news leads. **Classification: D (potentially new observation), conditional on those leads.** The mathematical content is known technique. **Not POTENTIALLY NEW as a theorem.**

## B.10 Exact conclusion justified, and what it does NOT establish

**Justified (given Leighton's theorem):** for m = 2^e, 4 ≤ τ < e, ED(m,ℓ) has circuits of arbitrary-function oracle gates with fan-in ≤ 2^τℓ and ≤ n·4^D + 2m ≤ 4n((e−3)/(τ−3))^γ + 2m gates. Hence O(n) gates at fan-in n^ε (ℓ = O(log n)). And sorting-network constructions of this kind need ≳ n log n / log log n gates at polylog fan-in.

**Not established:**
- anything about ordinary (fan-in-2) Boolean circuits for ED;
- anything at polylog fan-in, beyond the B′ limit for one method;
- that the 2026 ED lower bound is correct, or that it localizes or fails to localize at polylog fan-in;
- wire-count bounds (superlinear);
- Leighton's theorem (assumed);
- anything about P vs NP (AL agrees).

**Status:** Proposition B **PROVED, conditional on Leighton's theorem** (KNOWN RESULT, citation unverified). **INCOMPLETE as written** (B-g2 general m; B′'s σ < 1 condition unstated). The counting lemmas are FORMALLY VERIFIED **only if Gate 2 compilation succeeds**; for now their status is **UNVERIFIED (statements read and match the proof)**.

---

# Part I.C — Routes 1 and 2 (AL pp. 2–4): mathematical content only

The experiments behind these are Gate 2. Here only the logical claims are audited.

| ID (new) | Claim | Audit | Status |
|---|---|---|---|
| R1-1 | "Every clause a CDCL solver learns is derivable by resolution, so a run with C conflicts yields a resolution refutation of size poly(C, formula)" (Beame–Kautz–Sabharwal 2004). | The easy direction (learned clauses are resolution consequences, and each conflict analysis is a short resolution derivation) is standard. Citation not located. | KNOWN RESULT (from memory), citation UNVERIFIED |
| R1-2 | Haken 1985: resolution refutations of PHP(n) have size 2^{Ω(n)}. | Citation located (TCS 39, 297–308). | KNOWN RESULT (located) |
| R1-3 | Hence every resolution-based (CDCL) solver needs exponential time on PHP. | Follows from R1-1 and R1-2. Applies only to solvers whose runs yield resolution proofs, **not** to all SAT algorithms. AL states this limitation. | PROVED (given R1-1, R1-2) |
| R1-4 | Resolution lower bounds for unsatisfiable Tseitin/XOR systems on expanders (Urquhart 1987; Ben-Sasson–Wigderson 2001). | Standard (from memory). | UNVERIFIED citation |
| R1-5 | "The same solver also blows up on satisfiable systems of XOR equations (observed here)." | Empirical. Note: Urquhart's and Ben-Sasson–Wigderson's theorems are about **unsatisfiable** systems. Blow-up on **satisfiable** planted systems is an observation, not covered by those theorems. AL keeps these separate correctly. | EXPERIMENTALLY TESTED (Round 1's report only; Gate 2 to re-run) |
| R2-1 | Random 3-XORSAT clusters at α ≈ 0.818 and becomes unsatisfiable at ≈ 0.918 (Mézard–Ricci-Tersenghi–Zecchina 2003); clustering proved sharp (Ibrahimi–Kanoria–Kraning–Montanari). | Values match standard knowledge (from memory). Citations not located. | UNVERIFIED citation |
| R2-2 | XORSAT ∈ P by Gaussian elimination over GF(2). | Standard. | PROVED |
| R2-3 | Therefore "clustered solution geometry ⇒ not in P" is false. | Valid **given R2-1**: XORSAT has the geometry and is in P. It refutes the *inference pattern*, not any specific paper line by line. | PROVED (given R2-1) |
| R1-6 | Fiorini et al. (STOC 2012; JACM 2015); Rothvoss (STOC 2014; JACM 2017). | Not located in this audit. | UNVERIFIED citation |

---

# Part III update — Locality note (supersedes rev 2 §4.1)

`ed_local.py` has now been read. **The fan-in model, confirmed from the source:** each sorter gate reads all q·ℓ bits of its q keys, with q ≤ 2^{max(τ,3)}. So the fan-in is ≤ 2^τ·ℓ for τ ≥ 3, and 8ℓ when τ < 3. Neighbour comparisons have fan-in 2ℓ. AND gates have fan-in k = max(2^{max(τ,3)}ℓ, 2ℓ). Gates compute **arbitrary** functions (sorted-rank bit extraction, inequality, AND), which matches the arbitrary-oracle model AL attributes to Chen et al. The comparison with Chen et al.'s regimes is in B.9: Result B reaches fan-in n^ε, not polylog.

Unverified leads (in addition to rev 2 §4.3): arXiv:2511.14038 (algebrization barriers); the news items on the OpenAI ED bound; Leighton 1985. **None is used as evidence.**

---

# Gate 1 boundary (rev 3)

**Gate-completion decision: Gate 1 deliverables are COMPLETE, pending your review.** Files 01 and 02 are complete in their rev 2 forms, and 03 is complete across rev 1, rev 2 and rev 3. Every important mathematical claim in the supplied documents has been reconstructed or explicitly marked. Per your rules, Gate 2 does not start until you have reviewed Gate 1. Full report and research state record: `GATE1_STATUS_rev2.md`.
