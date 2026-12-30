# 05 — Open problems (carefully defined)

These are the next questions that follow from the audited Round 1 work. Each has a precise statement, what is known, how an answer could be verified, and an honest note on whether it matters for P vs NP. **None of them would resolve P vs NP.** They are training problems: small enough to finish, checkable by machine, and close to real research practice.

Notation: B2 circuits, C(f) = minimum number of gates (see 02).

---

## Q1. Exact values of C(T2_n) for n = 5, …, 9

**Statement.** Determine C(T2_n) exactly for n = 5, 6, 7, 8, 9.

**Known.** 2n − 3 ≤ C(T2_n) (Schnorr-type bound) and C(T2_n) ≤ min(3n − 5, grid bound). So:

| n | lower 2n − 3 | best upper known to us | 3n − 5 |
|---|---|---|---|
| 5 | 7 | 10 | 10 |
| 6 | 9 | 13 | 13 |
| 7 | 11 | 16 | 16 |
| 8 | 13 | 19 | 19 |
| 9 | 15 | 21 | 22 |

Exact: C(T2_2) = 1, C(T2_3) = 4, C(T2_4) = 7 (EXPERIMENTALLY TESTED; see 04 for the n = 5 status from this round).

**How to verify an answer.** An upper bound is verified by exhibiting a circuit and checking all 2^n inputs (and optionally in Lean with `decide`). A lower bound "no circuit with s gates" needs an UNSAT result **plus a proof certificate** (DRAT/LRAT file from the SAT solver, checked by an independent checker such as `drat-trim` or `cake_lpr`). Without a certificate, an UNSAT answer is only EXPERIMENTALLY TESTED.

**Prerequisite.** Use the corrected encoding (`scripts/circ_fixed.py`, non-strict ordering rule). Ideally prove in writing that every symmetry-breaking rule keeps at least one optimal circuit.

**Relevance to P vs NP.** None directly. It is a well-defined finite problem good for learning SAT encodings and certification.

## Q2. Smallest n with C(T2_n) < 3n − 5

**Statement.** Find the least n such that C(T2_n) < 3n − 5. Round 1 showed it lies in {5, …, 9}.

**Note.** Q2 is answered by Q1 for n ≤ 9. Showing it is 9 requires certified UNSAT results for s = 3n − 6 at n = 5, 6, 7, 8 — expensive. Showing it is smaller only needs one circuit (cheap to check).

## Q3. Does C(T2_n) ≥ 2n + c√n hold in B2? (CONJECTURE, Round 1)

**Statement.** Is there a constant c > 0 such that C(T2_n) ≥ 2n + c√n for all large n, for circuits that may use every binary gate (including XOR)?

**Known.** True for monotone circuits: 2n + Θ(√n) (Sergeev 2020). For B2, I found no result above 2n − O(1) specific to T2_n (03, §3). Search the literature more carefully before working on it — this may already be known or known to be hard.

**Why it is hard.** Gate elimination usually loses only O(1) per step; getting a √n term needs a global argument. Also, B2 lower bounds above 3.1n are not known for *any* explicit function, though that does not block a 2n + c√n bound for this particular function.

**Relevance.** None to P vs NP; it would be a small new fact in concrete circuit complexity if true and not already known.

## Q4. Formalise Result B in Lean

**Statement.** In Lean 4, define B2 circuits and size, and prove for all n:
(a) the upper bound C(T2_n) ≤ 2n + 4⌈√n⌉ − 9 by a verified general construction;
(b) the lower bound C(T2_n) ≥ 2n − 3 by gate elimination.

**Why.** Currently Lean verifies only the n = 9 instance and the abstract grid lemma (see 01, R1–R4). (a) is a moderate project; (b) is harder (requires formalising "delete a gate and fold the negation").

**Relevance.** None to P vs NP; good practice for formalising circuit arguments.

## Q5. Certify the SAT experiments

**Statement.** Re-run every UNSAT claim (C(T2_3) > 3, C(T2_4) > 6, the 32 symmetric 4-input values) with proof logging, check the proofs independently, and record solver versions and hashes.

**Relevance.** Turns EXPERIMENTALLY TESTED into machine-checked lower bounds (modulo the encoding being correct, which itself needs a written proof — see Q1 prerequisite).

## Q6. Formalise the real Razborov–Rudich statement

**Statement.** State and prove in Lean: if a property Γ of n-bit truth tables is (i) decidable in time poly(2^n), (ii) large, and (iii) false on every function computed by circuits of size s(n), then there is a distinguisher, of the corresponding running time, against any pseudorandom function family computed by such circuits.

**Known.** The full theorem is in Razborov–Rudich 1997. What Round 1 formalised is only the final arithmetic step (02, Result C).

**Prerequisite.** A machine model in Lean (Mathlib's `Turing` or Complexitylib), which this sandbox cannot install. Needs a working Mathlib setup.

**Relevance.** Infrastructure only; it helps check whether a proposed lower-bound argument is "natural".

---

### Not on this list, on purpose

- A new P vs NP proof attempt. You asked not to start one until the audit is complete, and nothing in Round 1 points to a route around the known barriers (relativisation, natural proofs, algebrisation).
- Anything framed as "publishable". Q1–Q3 could become a short note only if a careful literature search shows the answers are not known.
