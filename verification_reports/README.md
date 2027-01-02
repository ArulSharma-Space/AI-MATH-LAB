# Verification reports

Frozen audit documents, in the order they were written. **Do not edit.** Corrections go in new files.
Checksums for every file in this folder: `SHA256SUMS`.

| # | Folder | What it is | Origin |
|---|---|---|---|
| 00 | `00_MASTER_README.md` | Project-wide summary written at the end of Round 2 | this project |
| 00 | `00_pre_directive_round2_audit/` | First Round 2 audit, written before the 3-gate directive replaced the request (unreviewed) | this project |
| 01 | `01_round2_gate1/` | Gate 1: file manifest, claim register, mathematical audit (drafts kept as rev1–rev3) | this project |
| 02 | `02_round2_gate2/` | Gate 2: Python audit, Lean audit, literature review, patches, results | this project |
| 02b | `02b_round2_gate2_external/` | A second, independent Gate 2 produced in Arul's other chat, uploaded 2026-12-30 (complete bundle: docs, scripts, runs, patches, Lean work, verification logs). Includes the identified "missing earlier review" (`00_EARLIER_REVIEW_EXTRACT.md`) and errata E-1…E-9 | other chat |
| 03 | `03_round2_gate3/` | Gate 3: paper assessment (no paper yet), open questions Q1–Q4, learning roadmap, this lab's design, 90-day plan, feasibility audit | this project |
| 04 | `04_NR-01_ED_tsorter/` | Narrow-lemma review NR-01: t-sorter query lower bound for Element Distinctness | this project |
| 05 | `05_gate2_reconciliation_DRAFT.md` | Comparison of 02 and 02b, verdict by verdict (draft, in progress) | this lab |

## How 02 and 02b relate

Both Gate 2s reach the same main verdicts: every Round 1 number reproduces; `circ.py`'s `q <= p` rule is unsound and `q < p` fixes it;
C(T2_3) = 4 and C(T2_4) = 7 are certified; Result A is a KNOWN RESULT; Result B is not new as a theorem.
Differences, not yet reconciled line by line:
- 02b identifies the "missing earlier review" (an Advanced Research report in that chat); 02 could not.
- Result A: 02b cites Aaronson–Wigderson Thm 5.6 and Chen–Hu–Ren Thm 5 (ITCS 2026); 02 cites Chen–Hu–Ren arXiv:2511.14038 Thm 1.5.
- 02b withdraws Gate 1's INCORRECT flag on claim LR-73 (Williams and natural proofs).
- 02b used a self-written DRAT checker (drat-trim was blocked there); 02 used drat-trim.

## Public copy

Three personal study-planning files are not included here (`03_round2_gate3/09_…`, `03_round2_gate3/11_…`,
`00_pre_directive_round2_audit/06_…`), and personal-schedule lines are redacted in `00_MASTER_README.md` and
`03_round2_gate3/GATE3_STATUS.md`. `SHA256SUMS` below matches this public copy.
