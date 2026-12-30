> **Status note (added 2026-12-29, 21:50 UTC).** This folder was written under the *first* version of the Round 2 request, before it was revised into the three-gate "Master Research Directive". In this folder, "Result A" and "Result B" mean the T2_n circuit results from the Phase 2 doc, **not** the oracle (SPACE^Ã ⊆ SIZE^A) and Element Distinctness results named in the revised directive. Under the revised directive this material belongs to Gate 2 (grid.py, circ.py, PvNP.lean) and has **not yet been reviewed**. Do not rely on it until Gate 2. Gate 1 output is in `/round2_gate1/`. The SAT runs described as E6 in 04 were stopped before finishing; they produced no result.

# Round 2 audit of Round 1 — start here

Date: 2026-12-29. This folder audits everything produced in Round 1 of the P vs NP project. It does **not** contain a new P vs NP attempt, and nothing here claims P vs NP is solved or that any result is new.

## The one-paragraph summary

Round 1 did not attack P vs NP head-on. It studied a tiny, fully checkable problem: how many logic gates are needed to compute **T2_n**, the function that says "at least two of these n bits are 1". It found (A) a 21-gate circuit for n = 9, beating the simple 3n − 5 = 22 pattern, and (B) the bounds 2n − 3 ≤ (gates needed) ≤ 2n + 4⌈√n⌉ − 9. **I re-derived both proofs independently and they are correct.** But both are **already known** in the literature (Dunne 1984 for the construction; Schnorr 1974 for the lower-bound argument), and neither has anything to do with P vs NP, because T2_n is a very easy function. Lean really did check what it claims, but what it checks is narrow. I also found **one real bug** in the SAT search code (a symmetry-breaking rule that can wrongly exclude valid circuits); it did not change any reported number, and a fixed version is included.

## Words you need

- **Boolean circuit:** a network of tiny logic gates (AND, OR, XOR, …), each taking two bits and producing one. Size = number of gates.
- **C(f):** the fewest gates that can compute the function f.
- **T2_n:** "at least two of the n input bits are 1".
- **Lower bound / upper bound:** "you need at least this many gates" / "this many gates are enough".
- **SAT solver:** a program that decides whether a logic formula can be satisfied; here it searches for small circuits.
- **Lean 4:** a proof assistant; a program that checks every step of a formal proof.

## Status labels used in every file

PROVED · FORMALLY VERIFIED · EXPERIMENTALLY TESTED · CONJECTURE · KNOWN RESULT · UNVERIFIED (exact meanings in 01).

## Headline verdicts

| Result | Verdict |
|---|---|
| **A**: C(T2_9) ≤ 21, so "C(T2_n) = 3n − 5" is false | PROVED · FORMALLY VERIFIED (n = 9 instance) · KNOWN RESULT (Dunne's construction). The "conjecture" it refutes was never a literature conjecture. |
| **B** upper: C(T2_n) ≤ 2n + 4⌈√n⌉ − 9, n ≥ 3 | PROVED (one unstated condition, now filled) · EXPERIMENTALLY TESTED n ≤ 20 · KNOWN RESULT (Dunne). Only the grid lemma and n = 9 are in Lean. |
| **B** lower: C(T2_n) ≥ 2n − 3 | PROVED (standard facts were used silently, now stated) · KNOWN RESULT (special case of Schnorr 1974). Not in Lean. |
| Lean "Razborov–Rudich core" | FORMALLY VERIFIED but it is only fraction arithmetic; not the Razborov–Rudich theorem. |
| SAT encoding in `circ.py` | One rule is **incorrect** (strict ordering). Fixed in `scripts/circ_fixed.py`. All Round 1 numbers reproduce under the fixed and under no rule. |
| Contribution to P vs NP | None. |

## Files

| File | What it is |
|---|---|
| `01_CLAIM_REGISTER.md` | Every claim from Round 1 (results and literature review), assumptions, status. |
| `02_PROOF_AUDIT.md` | Step-by-step independent proofs of A and B, with every gap found. |
| `03_LITERATURE_CHECK.md` | Which results are known, with references (checked vs from memory marked). |
| `04_EXPERIMENT_REPRODUCTION.md` | How to re-run everything, results, what each experiment does and does not show. |
| `05_OPEN_PROBLEMS.md` | Precisely stated next questions, none of which would settle P vs NP. |
| `06_STUDENT_LEARNING_GUIDE.md` | What to learn, in what order, to follow and check this work yourself. |
| `scripts/` | Audit scripts and the fixed SAT encoder. |
| `results/` | Raw outputs and the Lean file with axiom printouts. |

## What changed versus Round 1's own description

1. "Conjecture refuted" → "a naive pattern fails, as already known from Dunne 1984".
2. Lower bound now attributed to Schnorr's 1974 method.
3. The "2019 MPI lecture: 2n − 4" remark is UNVERIFIED (no source found).
4. "RR combinatorial core" → elementary arithmetic lemma.
5. SAT symmetry-breaking rule corrected.
6. Literature review: three small corrections (Williams' ACC proof and natural proofs; random 3-SAT threshold is not proved for k = 3; a Coq formalisation of Cook–Levin was missed). See 03 §6.

## Limits of this audit

- I did not re-read every paper cited in the literature review; items marked "from memory" need checking.
- SAT "no circuit exists" answers are trusted, not certified with proof files.
- Mathlib and Complexitylib could not be installed in this sandbox, so nothing involving Turing machines was formalised.
