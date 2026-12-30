# Gate 1: status report, decision and research state record (rev 2)

Prepared 2026-12-29, about 22:35 UTC (30 Dec, 04:05 IST). It replaces nothing: `GATE1_AUDIT_PLAN_AND_STATUS.md` (rev 1) stays on disk unchanged.

## 1. Completed work

| Item | File | State |
|---|---|---|
| File inventory, hashes, duplicates, version drift, dependency map | `01_COMPLETE_FILE_MANIFEST_rev2.md` (rev 1 kept) | Done. All 13 expected files are present. `PvsNP_Round1.lean` arrived. |
| Claim register | `02_CLAIM_REGISTER.md` (rev 1) + `02_CLAIM_REGISTER_rev2.md` (delta) | Done. Result A/B claims are taken from the sources, not from summaries. |
| Mathematical audit, Results A and B (10 steps each) | `03_MATHEMATICAL_AUDIT_rev3.md` Parts I.A, I.B, I.C | Done |
| Mathematical audit, T2 results; tightened II.3 and II.5 | `03_MATHEMATICAL_AUDIT.md` + `_rev2.md` | Done |
| Barrier analysis, cleaned leads | `03_MATHEMATICAL_AUDIT_rev2.md` Part III + rev 3 locality update | Done |
| Independent arithmetic checks (padding, columnsort shape, recurrences, bound) | `scripts/gate1_independent_checks.py` + `.out` | Run in this session. All checks passed. |
| Originals preserved byte-for-byte | `/round1_originals/` (14 uploads), `/pvnp/` | Done. No original was edited. |

## 2. Main findings (short)

- **Result A** (SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)]): **PROVED** under the stated conventions (query tape counted; size = wires; oracle gates of any fan-in). The write-up is **INCOMPLETE**: it needs lemmas L1–L3. It uses 4 gates and λ + 4 = O(n) wires. Its technique is Wilson's (1985) and is very likely folklore. **Not POTENTIALLY NEW.**
- **Result B** (ED via recursive columnsort): **PROVED, conditional on Leighton's columnsort theorem**, for m a power of two and 4 ≤ τ < e. **INCOMPLETE** as written: other m need padding, and τ < 3 and τ = 3 fall outside the proposition. The m = 64, ℓ = 4 test is trivial (6 bits cannot hold 64 distinct 4-bit keys). It gives no ordinary-circuit lower bound. At polylog fan-in, columnsort gives nothing useful. Prop. B′ shows that the sorting route itself costs about n log n / log log n there.
- **Classification:** at most a **potentially new observation (category D)**, namely that the 2026 ED claim does not hold for fan-in n^ε oracle gates. It depends on external claims that are unread or unrefereed.
- **T2 results:** all KNOWN (Dunne 1984; Schnorr 1974). The two gaps are closed in 03 rev 2.
- **No new lower bound or separation** comes out of Round 1.

## 3. Errors found (INCORRECT)

CODE-05, CODE-08, CODE-12 (`circ.py` ordering rule and its consequences), LEAN-06 (calling `rr_core` "the RR core"), LR-73. The register lists more INCOMPLETE items.

## 4. Unresolved claims and missing evidence

1. **The "earlier review/report"** with Propositions 1, 2 and Q1–Q3. The attempt log cites it (A-14, B-11, B-15) but it is not among the 13 files. **Please upload it if you have it.**
2. Leighton 1985: not located (B-07).
3. AW 2009's exact definition of an algebrizing separation (L3): located, not read.
4. The 2026 ED bound ("Theorem 2.2"), arXiv:2611.30887 and arXiv:2511.14038: unverified leads.
5. All Round 1 experiments and the `PvsNP_Round1.lean` compile: not run in Gate 1 (that is Gate 2 work).

## 5. Corrections made

None to originals. Corrections are separate: `pvnp/round2_audit/scripts/circ_fixed.py` (made before the directive, unreviewed), the errata in 03 rev 1–3, and the register deltas.

## 6. Gate-completion decision

**Gate 1 deliverables are COMPLETE, pending your review.** Items 1–4 in §4 are open, but none of them blocks Gate 1. They are inputs for Gate 2 (literature) or need files from you. **Gate 2 has not started** and will not start until you say so.

## 7. Research state record

- Current gate: 1 (finished, awaiting review)
- Files inspected: all 13 expected, plus `PvNP.lean`, `circ.py`, `grid.py`, `run_bg.py`, `sym4.json` and the Claude Doc rev 16
- Claims audited: Results A and B, Routes 1–2, barrier scorecard, T2 results 1–4, Lean statements
- Claims verified (PROVED): see register §8
- Claims rejected (INCORRECT): CODE-05, CODE-08, CODE-12, LEAN-06, LR-73
- Open issues: §4 above
- Required files: the earlier review/report (optional but useful)
- Exact next task: on your go-ahead, Gate 2 begins with `04_PYTHON_CODE_AUDIT.md`, running the Round 1 scripts, then the `PvsNP_Round1.lean` compile for `05`

## 8. Continuation instruction (paste into a new session)

> Continue the P vs NP Round 2 audit in project "Math unsolved problems reserch". Read `/mnt/project-files/round2_gate1/GATE1_STATUS_rev2.md` first. Gate 1 is complete, pending my review. Originals are in `/round1_originals/` and `/pvnp/`; never edit them. [Either: "I approve Gate 1, start Gate 2 with 04_PYTHON_CODE_AUDIT.md" / or: list your review comments.] Use the labels PROVED, FORMALLY VERIFIED, EXPERIMENTALLY TESTED, KNOWN RESULT, POTENTIALLY NEW, CONJECTURE, UNVERIFIED, INCORRECT, INCOMPLETE.
