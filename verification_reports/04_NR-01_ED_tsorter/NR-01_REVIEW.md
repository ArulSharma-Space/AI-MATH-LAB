# NR-01 — Narrow-lemma review: t-sorter lower bound for Element Distinctness

Prepared 2026-12-30, about 02:15 UTC. **This is a new folder.** The rest of the `AI-MATH-LAB/` layout from file 10 was not created.

The request template's three fields were blank. On "Yes start it", I took the only narrow lemma currently on the table, Lemma T from `round2_gate3/12_NEW_THEOREM_FEASIBILITY.md` §2, as the target.

## Step 1 — Freeze and scope

| Item | Value |
|---|---|
| Frozen target | `round2_gate3/12_NEW_THEOREM_FEASIBILITY.md`, sha256 `b81aad7155cf04b8…532e` (`FROZEN_TARGET.sha256`) |
| Originals | 13 hashes re-checked (`originals_check.sha256`); all equal the Gate 1 manifest values. Nothing in `round1_originals/` or `pvnp/` was touched. |
| New files | only this folder: `NR-01_REVIEW.md`, `experiments/tsorter_game.py`, `experiments/tsorter_game.out` |

**Exact statement (Lemma T).**
- Let m ≥ 1 and t ≥ 2.
- Keys x₁…x_m come from a totally ordered domain with **at least m distinct values**.
- A *t-sorter query* names a set S ⊆ [m] with 2 ≤ |S| ≤ t and returns the weak order (ties shown) of (x_i)_{i∈S}.
- A *deterministic, adaptive* query algorithm decides ED_m(x) = [all x_i distinct].
- **Claim:** its worst-case number of queries is at least ⌈log₂(m!) / log₂(t!)⌉.

**Boundary conditions.**
- t = 1: a query reveals nothing, and the formula divides by log 1 = 0. **Excluded.**
- m = 1: bound 0, correct.
- Domain with fewer than m values: then ED ≡ 0 and 0 queries suffice, so **the hypothesis is necessary.** This is the same trap as the `ed_local.py` m = 64, ℓ = 4 test.
- Randomised algorithms: **not covered.**
- Oblivious sorter networks are a special case of adaptive algorithms, so they are covered.

## Step 2 — Dependencies

The proof is self-contained and uses only:
- (D1) a node with a query of size k has at most k! ≤ t! answers on distinct inputs;
- (D2) two different strict total orders differ on some pair that is adjacent in the first;
- (D3) the replacement x_j ← x_i preserves all queries not containing both i and j.

**No dependency on any Round 1 artifact, Lean file, script or DRAT log.** Nothing outside the Allowed Verified Baseline is used, and no `sorry`, axioms or ordering rules are involved.

## Step 3 — Bounded-to-asymptotic promotion check

- The exhaustive check below covers m ≤ 5 only. **It is not used to support the general claim.** The general claim rests on the hand proof alone.
- Flag: the lemma counts **queries**. Turning it into a circuit-size statement needs a cost per query. Charged as one gate per query, it gives about n/(2t log t) gates, which is sublinear (file 12 §2). **Any promotion to "ED needs superlinear circuits" is blocked.**

## Step 4 — Falsification and overlap

**Exhaustive small-case search (actually run).** `experiments/tsorter_game.py` was run with Python 3.13, exit 0, in 1 s. It computes the exact optimal adaptive worst case by game search over all weak orders.

| m | t | Exact optimum | Bound | Holds? |
|---|---|---|---|---|
| 2 | 2 | 1 | 1 | ✓ |
| 3 | 2 | 3 | 3 | ✓ |
| 3 | 3 | 1 | 1 | ✓ |
| 4 | 2 | 5 | 5 | ✓ |
| 4 | 3 | 3 | 2 | ✓ |
| 4 | 4 | 1 | 1 | ✓ |
| 5 | 2 | 7 | 7 | ✓ |
| 5 | 3 | 4 | 3 | ✓ |
| 5 | 4 | 3 | 2 | ✓ |
| 5 | 5 | 1 | 1 | ✓ |

**No counterexample.** The bound is tight for t = 2 (these optima equal the minimum comparison counts for sorting 2–5 items, 1/3/5/7, as expected) and loose by 1 for some t ≥ 3. The checker is unverified Python; a bug would undermine the table, but not the proof.

**Overlap with known work.**
- Beigel–Gill, "Sorting n objects with a k-sorter" (author page opened; IEEE Trans. Computers 1990 per the computer.org listing, not opened) show that **sorting** with a k-sorter needs between n log n/(k log k) and 4n log n/(k log k) applications, to first order.
- Lemma T is the same counting bound transferred from sorting to ED by the classical adjacent-pair adversary (t = 2: the Ω(m log m) comparison bound for ED).
- **So T is known in substance.**

**Barriers.** T is a lower bound in a restricted query model, not a circuit lower bound. It relativizes trivially, does not touch the natural-proofs or algebrization conditions, and does not conflict with any of them. It also does not help with any of them.

## Step 5 — Atomic lemmas

| ID | Statement | Preconditions | Status |
|---|---|---|---|
| T-1 | On distinct inputs a query of size k ≤ t has ≤ t! possible answers; so depth d gives ≤ (t!)^d leaves reachable by distinct inputs | t ≥ 2 | Proved (counting) |
| T-2 | If strict total orders π ≠ σ on [m], some pair adjacent in π is inverted in σ | m ≥ 2 | Proved (transitivity) |
| T-3 | If distinct x, y reach the same leaf and (i, j) is as in T-2, no query on that path contains both i and j | same answers ⇒ same queries | Proved |
| T-4 | x′ = x with x_j ← x_i gets identical answers on every query of the path | (i, j) adjacent in x; x distinct; T-3 | Proved (case: S contains j, not i; other keys are not strictly between) |
| T-5 | Hence each leaf reachable by distinct inputs determines the order; m! ≤ (t!)^d | correctness on x′, which needs a domain with ≥ m values to have distinct inputs at all | Proved |

## Step 6 — Gaps

None inside T. **The halted branch** is the step from T to circuits with arbitrary fan-in-k gates. It needs a simulation lemma ("such a circuit can be turned into a t-sorter algorithm with small loss"). That lemma is false in general, since gates can hash or compute arithmetic, and any useful replacement would imply superlinear lower bounds for ordinary circuits. **Stopped there.**

## Step 7 — Three-tier receipt

**Mechanically verified**
- Exact optimal query counts for m ≤ 5, 2 ≤ t ≤ m, all ≥ the bound: `experiments/tsorter_game.out`, produced by `tsorter_game.py`. Exhaustive, but checked by unverified Python, not by Lean.
- Originals unchanged: `originals_check.sha256`.

**Conditional / known-theorem dependent**
- Lemma T for all m and t: **proved by hand** (T-1…T-5), not formalised. It is known in substance (Beigel–Gill sorting bound + the adjacent-pair adversary).

**Unverified / open / falsified**
- Novelty: **none.** T is not a new theorem.
- Any extension to circuits with arbitrary fan-in-k gates (08 Q1): **open**, blocked by the missing simulation lemma.
- **One minimal next test:** formalise T-2 (the adjacent-inversion lemma) in core Lean 4. It is the only step with a nontrivial order-theoretic argument, and the smallest piece that can be mechanically verified.
