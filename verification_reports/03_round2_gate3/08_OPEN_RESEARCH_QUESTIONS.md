# 08 — Open research questions (Gate 3)

Prepared 2026-12-30 UTC.

**How to read "open" here.** A question is marked **OPEN (as far as this audit found)** only after the searches listed for it. That is weaker than "known to be open". Before spending real time on any of them, do the literature step listed first. Questions whose status I could not check are marked **STATUS UNCHECKED**.

---

## Q1 (priority). Element Distinctness with polylogarithmic oracle fan-in

**Precise statement.**
- Inputs: m = 2^w keys of ℓ = 2w bits, so n = mℓ input bits. ED(x) = 1 iff the keys are pairwise distinct.
- Model: circuits made of gates that each compute an **arbitrary** Boolean function of at most k(n) inputs ("oracle gates" in the sense of Chen et al. 2020). Size = number of gates. Fan-out is unrestricted.
- Question: for k(n) = (log n)^c, is ED computable with O(n) gates? With n·(log log n)^{O(1)} gates? Or is there a lower bound of n·(log n)^δ for some δ > 0 in this model?

**Known background.**
- **Fan-in 2 (ordinary circuits). Upper:** sorting networks give O(n log n)-type bounds. S5's Prop. 2.3 (opened) uses O(2^w w²) comparisons. Asharov–Lin–Shi, arXiv:2010.09884 (abstract opened), sort k-bit keys with (k + w)·O(nk)·poly(log* n) gates (n keys); with k = 2 log m this is still about n log n for ED.
- **Fan-in 2. Lower:** the OpenAI preprint (S5, Thm 2.2; unrefereed) claims Ω(n(log n)^σ). The best *established* general lower bound is about 5n − o(n) (Iwama–Morizumi, as stated by Gál–Robere, ITCS 2020, opened).
- **Comparator circuits:** ED needs Ω((n/log n)^{3/2}) (Gál–Robere, ITCS 2020, Thm 1, opened). This is a different and weaker model.
- **Fan-in n^ε (Round 1, Result B):** O_ε(n), conditional on Leighton's columnsort theorem.
- **Fan-in n^{1/2+δ}:** reportedly the missing report's "Proposition 2" (grouping into pairs of groups). The source is MISSING, so this is UNVERIFIED.

**What columnsort cannot achieve.**
- Columnsort shrinks the problem size from N to about N^{2/3} per level, and each level multiplies the work by about 4. Reaching blocks of size polylog takes about log_{3/2}(log n / log log n) levels. The work becomes n·(log n)^{3.42…}, and only the base sorters get small.
- More generally, **Prop. B′** (proved, 03 rev 3) says any construction that sorts with t-key sorters, one gate per output bit, needs at least ℓ·log₂(m!)/log₂ t ≈ n log n / (c·log log n) gates when t = (log n)^c.
- **So any O(n) answer must avoid sorting entirely.**

**Potential approaches.**
1. *Hashing/bucketing:* use gates to compute short hashes, route keys into buckets, then test within buckets. The obstacle is that routing is itself a sorting-like task.
2. *Algebraic tests:* ED ⇔ ∏_{i<j}(x_i − x_j) ≠ 0 over a field. That is a single polynomial of huge degree. Can polylog-fan-in gates evaluate a randomised fingerprint of it? Note that circuits are deterministic, so randomness would need fixing (non-uniform advice).
3. *Lower-bound side:* is there a natural restricted model, for example oracle gates whose inputs are whole keys ("key-oblivious" or "comparison-like" gates), where a counting argument like B′ gives n log n / log log n for **every** circuit, not just sorting networks?

**Main obstacles.**
- A lower bound in the full model would be a superlinear lower bound for circuits with polylog-fan-in arbitrary gates. That is at least as hard as superlinear bounds for ordinary circuits, which is one of the central open problems of the field.
- Realistically, only **restricted-model** lower bounds or **new upper bounds** are in reach.

**Meaningful intermediate lemmas.**
- (L-a) A precise version of B′ for comparison-based gates with multiple outputs.
- (L-b) The exact relationship between fan-in k(n) and the size achievable by columnsort, with explicit constants (the arithmetic is already in `PvsNP_Round1.lean`).
- (L-c) Is there an O(n)-size construction for ED when the keys are *short* (ℓ = O(log log n))? There ED is trivial by pigeonhole once m > 2^ℓ, so the interesting range must be stated carefully.

**First feasible experiment.** Extend `ed_local.py` (in a new file) to count gates for a *bucketing* construction: hash each key to b bits with fixed gates, sort only bucket indices, and compare. Measure size/n as n grows and see whether it beats the sorting curve. This needs about 1–2 hours of Python.

**Literature step first.** Search ECCC and arXiv for "element distinctness" + "oracle gates" / "locality" / "hardness magnification" (2019–2026), and the Chen et al. 2020 follow-ups.

**Searches done:** 06 §3 (two searches; Williams's AI-findings page; one HN thread). **Status: OPEN as far as this audit found.**

**Beginner suitability:** medium-hard. The upper-bound experiments are beginner-friendly. Lower bounds are not.

---

## Q2. Exact B2 circuit size of T2₅ and T2₆ (computer-assisted, certified)

**Precise statement.** Determine C(T2₅) and C(T2₆) over the full binary basis B2 (size = number of gates). Certify the lower bound with DRAT proofs and give an explicit verified circuit for the upper bound.

**Known background.**
- C(T2₃) = 4 and C(T2₄) = 7 are now certified (Gate 2).
- Upper bounds: 3n − 5 gives 10 and 13; the grid gives 11 and 13. Dunne's construction and Kulikov–Pechenev–Slezkin ("SAT-based Circuit Local Improvement", arXiv:2102.12579, opened) give better circuits for large n.
- Lower bound: 2n − 3 (Schnorr) gives 7 and 9.
- Round 1's attempts (n = 5, 9 gates) timed out (P2-18, unlogged).

**Status: STATUS UNCHECKED.** Knuth's TAOCP 4A §7.1.2 tabulates exact costs for small functions and may already contain C(T2₅). **Check that first.** If it is there, this becomes a *reproduction* exercise, which is still good practice but not research.

**Prerequisites.** SAT encodings, the fixed `circ.py`, DRAT (all in Gate 2).

**Approaches.** Stronger symmetry breaking for symmetric functions (the fixed lexicographic rule is complete; more rules need their own proofs). Incremental SAT. A cube-and-conquer split over the first two gates.

**Obstacles.** Runtime grows very fast (Kulikov et al. report circuits of size 13 taking over a week in their setting). Each new symmetry rule must be proved complete, or the UNSAT means nothing.

**First feasible experiment.** Run the patched `circ.py` with `glucose4` and a timeout on T2₅ for s = 7, 8, 9. Record times and DRAT-check any UNSAT. (≈ 1 hour of setup; long runs can go unattended overnight.)

**Beginner suitability: high.** This is the best first project.

---

## Q3. Is C(T2_n) ≥ 2n + ω(1) over B2?

**Precise statement.** Does C(T2_n) − 2n → ∞ over B2? Compare: monotone complexity is 2n + Θ(√n) (Sergeev 2020, opened abstract), and the B2 upper bound is 2n + o(n) (Dunne via Kulikov et al.).

**Status: STATUS UNCHECKED.** I did not search for B2 lower bounds better than 2n − 3 for T2_n. The gate-elimination literature, e.g. Golovnev–Hirsch–Knop–Kulikov "On the limits of gate elimination" (MFCS 2016, ECCC TR16-022, located), must be checked first. Round 1 labelled the √n version as a CONJECTURE (P2-20). Keep that label.

**Prerequisites.** Gate elimination (03 Part II.5 contains a full worked case analysis), symmetric functions.

**Obstacles.** Gate elimination gives about 2n for this function, and its known limits make large improvements unlikely with it alone.

**First feasible step.** Read 03 rev 2 §II.5. Then try to raise 2n − 3 to 2n − 2 for n ≥ 5 by a finer case analysis, and check it against Q2's exact values.

**Beginner suitability: medium.** Pure pen and paper, and good proof practice.

---

## Q4 (a project, not an open problem). A Lean-verified SAT encoding for small circuit minimality

**Statement.** Formalise in Lean:
- (a) circuits over the normalised B2 basis;
- (b) the normal-form theorem (negation pushing, removal of degenerate and dead gates, the lexicographic order of 04 §7);
- (c) that the CNF produced for (f, s) is unsatisfiable only if C(f) > s.

Combined with a DRAT check, that makes "C(T2₄) = 7" a fully formal theorem.

**Status.** Verified SAT encodings and verified proof checkers (e.g. cake_lpr; named from memory, not checked) exist in general. This specific encoding has not been formalised as far as I know, but that was **not searched**. It is a learning project, not an open research question.

**Beginner suitability:** good after Lean basics (09 Module 13). It is long but very instructive.
