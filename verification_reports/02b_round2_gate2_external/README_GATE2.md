# Gate 2 bundle: contents

Produced 30 Dec 2026 (UTC) outside the project, from byte-identical copies of the Round 1 files. SHA-256 hashes are in `runs/sha256_inputs.txt` and match `01_COMPLETE_FILE_MANIFEST_rev2.md`. No original file and no Gate 1 draft was modified.

Work was done in two sittings. The first run (about 06:30–07:30 IST) made the runs and first drafts and was interrupted. The verification pass (from 10:45 IST) re-checked everything before delivery (04 §0.5, 05 §2.1, 06 "Verification pass").

| Path | What it is |
|---|---|
| `04_PYTHON_CODE_AUDIT.md` | Gate 2 item 1: reruns, findings, certification of the small circuit minima, patches (five-point format), proposed status changes |
| `05_LEAN_FORMAL_VERIFICATION_AUDIT.md` | Gate 2 item 2: compiles under Lean 4.37.1 and 4.33.0, axioms of every theorem, mutation tests, faithfulness limits, Lean patches |
| `06_LITERATURE_AND_NOVELTY_REVIEW.md` | Gate 2 item 3: sources opened, A–G classification, novelty verdicts; **ends with the Gate 2 report, decision, research state record and continuation instruction** |
| `00_EARLIER_REVIEW_EXTRACT.md` | The "missing earlier review" identified (this chat's research report); verbatim Propositions 1–2 and Q1–Q3, with audit notes |
| `patches/` | `*.patch` unified diffs; patched copies `circ_fixed.py`, `grid_fixed.py`, `ed_local_fixed.py`, `PvNP_patched.lean`, `PvsNP_Round1_patched.lean`; `round1_results_ERRATA.md` (errata E-1 to E-9, with the exact Round 1 commands) |
| `runs/` | Raw output (`*.out`), run metadata (`*.meta`: command, cap, UTC times, exit status, wall time), JSON results, Lean outputs, mutation tests. 16 logged runs. |
| `scripts/` | Audit code written in Gate 2: `run_logged.sh`, `ed_gate2_extra_checks.py`, `circ_audit.py`, `circ_unsat_certify.py`, `circ_certify_sym4.py`, `circ_certify_smaller_sizes.py`, `rup_check.py` (self-written DRAT checker), `prop2_size_check.py`, `fill_cert_table.py` and `fill_cert_table_v2.py` (generate the tables in 04 §2.6.1) |
| `verify/` | Verification pass: `lean_reverify.sh` and its outputs (12 compiles, 8 mutants, axiom comparison), `checker_soundness.py` and `checker_soundness_1c.py` (soundness and cross-solver tests), `diff_reruns.py` (rerun versus `round1_results.txt`, run twice), `cert_section.md` |
| `work/` | Working copies the runs used: `pvnp/` (incl. `circ_norule.py`, the rule-free encoding the certification imports), `lean/` (audit copies, patched copies, exploratory `try_kernel_W.lean`, and `mut/` with the 8 mutants and their outputs), `r1/`, `ed_extra/` |

**To reproduce a run,** use the command and working directory in its `.meta` file. You need Python 3.13 with `python-sat` 1.9 and numpy, plus Lean 4.37.1 (and 4.33.0 for the cross-check).

**DRAT proofs are not stored.** They are produced in memory and checked at once; the largest has 454,298 lines. Rerunning a certification script regenerates them: for the 136 proofs of `circ_certify_smaller_sizes.py`, the rerun gave the same verdicts and the same proof lengths. To re-check with `drat-trim`, have the script write each CNF and proof to disk first.

The project folders `/round1_originals/`, `/pvnp/` and `/round2_gate1/` were not reachable from this chat, so nothing here was placed in them.
