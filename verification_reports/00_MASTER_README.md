# P vs NP student research project: master README

Last updated 2026-12-30 (end of Round 2, Gate 3).

## 1. Objective and scope

- **Objective:** learn research-level theoretical computer science honestly, by auditing AI-assisted Round 1 work on topics around P vs NP: circuit lower bounds, barriers, and proof complexity.
- **Scope:** small, checkable claims.
- **This project has not solved P vs NP and makes no claim about it.** None of its results is a new lower bound, a new separation, or progress towards either answer.

## 2. Where things are (`/mnt/project-files/`)

| Folder | Contents | Status |
|---|---|---|
| `round1_originals/` | The 13 Round 1 files you uploaded (attempt log PDF, literature-review PDF ×2 (byte-identical), `round1_results.txt`, 5 Python scripts, `PvsNP_Round1.lean`) | **Original, never edited** |
| `pvnp/` | The earlier T2 work: `PvNP.lean`, `circ.py`, `grid.py`, `run_bg.py`, `sym4.json` | **Original, never edited** |
| `pvnp/round2_audit/` | Audit work done before the three-gate directive | Superseded by the gates; kept for the record |
| `round2_gate1/` | 01 manifest, 02 claim register, 03 mathematical audit (rev 1–3 and deltas), Gate 1 status | Approved by you |
| `round2_gate2/` | 04 Python audit, 05 Lean audit, 06 literature review, `patches/`, `scripts/`, `results/`, Gate 2 status | Approved by you |
| `round2_gate3/` | 07 paper assessment, 08 open questions, 09 learning roadmap, 10 lab architecture, 11 90-day plan, Gate 3 status | Pending your review |
| `uploads/` | Files you uploaded (stored by the app) | — |

**Original vs corrected work.** Originals live only in `round1_originals/` and `pvnp/`; their SHA-256 hashes are in `round2_gate1/01_COMPLETE_FILE_MANIFEST_rev2.md`. Every correction is a separate file:
- `round2_gate2/patches/*.diff` (unified diffs);
- `*.gate2` patched copies;
- errata inside 03 and 04.

Earlier drafts are never overwritten: later revisions are new files (`_rev2`, `_rev3`, deltas).

## 3. Main claims and current status

| Claim | Status | Where |
|---|---|---|
| Result A: oracle with SPACE^{Ã}[O(n)] ⊆ SIZE^A[O(n)] (4 gates, O(n) wires) | **PROVED** under stated conventions; **KNOWN**: appears to be a special case of Chen–Hu–Ren, arXiv:2511.14038, Thm 1.5 | 03 rev 3, 06 §2 |
| Result B: ED in O_ε(n) size with n^ε-fan-in oracle gates, so the OpenAI ED bound is "non-local" | **PROVED, conditional on Leighton's columnsort theorem**; at most a **potentially new observation**; depends on an unrefereed preprint | 03 rev 3, 06 §3 |
| C(T2_n) ≤ 2n + 4⌈√n⌉ − 9; C(T2_n) ≥ 2n − 3 | **PROVED**, **KNOWN** (Dunne; Schnorr) | 03 |
| C(T2₉) ≤ 21 | **PROVED**; monotone circuit **FORMALLY VERIFIED** in Lean | 03 rev 2, 05 |
| C(T2₃) = 4, C(T2₄) = 7, symmetric 4-input table | **PROVED, computer-assisted** (DRAT-certified, not formalised) | 04 §7 |
| Lean files (`PvNP.lean`, `PvsNP_Round1.lean`) | **FORMALLY VERIFIED** as stated (Lean 4.37.1 and 4.33, no `sorry`); they verify arithmetic and abstract lemmas only | 05 |
| PHP / XOR-SAT experiments | **EXPERIMENTALLY TESTED** (all numbers reproduced); illustrate known theorems | 04 |

## 4. Known errors (rejected or corrected)

- `circ.py` ordering rule `q <= p`: **INCORRECT**, because it excludes valid circuits. Fixed in P-CIRC-1, with a completeness proof; no Round 1 value changed.
- `circ.py` `timeout`: **INCORRECT** (dead code). Fixed in P-CIRC-2.
- `grid.py` bound column uses √n instead of ⌈√n⌉: **INCORRECT** label. Fixed in P-GRID-1.
- `PvNP.lean` header calls `rr_core` the natural-proofs core: **INCORRECT** description (it is fraction arithmetic).
- `ed_local.py`:
  - the m = 64, ℓ = 4 test is trivial;
  - 9 table rows exceed their fan-in targets (τ = 3, outside Prop. B).
  - Corrected in P-ED-1/2.
- `round1_results.txt` is not complete raw output: the n = 240 row is missing, one line is hand-written, and two summary lines are missing.
- LR-73 and other literature-review items: see 02.

## 5. Outstanding questions

- The missing "earlier review/report" (Propositions 1–2, Q1–Q3) is cited but was never supplied.
- Full reading of Chen–Hu–Ren, Aaronson–Wigderson (definitions) and Leighton 1985 is still needed.
- Research questions: `round2_gate3/08_OPEN_RESEARCH_QUESTIONS.md`.

## 6. How to reproduce

Tested on Linux x86_64 with Python 3.13, `pip install python-sat`, and gcc.

```bash
# Python (run on COPIES, not inside round1_originals/, to avoid creating __pycache__ there)
mkdir run && cp round1_originals/*.py pvnp/{grid.py,circ.py,run_bg.py} run/ && cd run
export PYTHONDONTWRITEBYTECODE=1
python3 ed_local.py          # ~1 min; compare with round1_results.txt
python3 e2b_regular_xorsat.py; python3 e2_xorsat.py     # seconds / ~1.5 min
python3 e2b_extend.py        # ~10 min
python3 e1_pigeonhole.py     # ~25 min
python3 grid.py 20

# Independent checks
python3 ../round2_gate2/scripts/g2_misc_checks.py .

# circ.py: three encodings + DRAT certification
curl -LO https://raw.githubusercontent.com/marijnheule/drat-trim/master/drat-trim.c && gcc -O2 -o drat-trim drat-trim.c
python3 -I ../round2_gate2/scripts/g2_circ_validation.py ../pvnp/circ.py ./drat-trim ./dratwork   # ~1 min

# Lean (core only, no Mathlib): toolchain 4.37.1 from github.com/leanprover/lean4/releases
lean round1_originals/PvsNP_Round1.lean     # prints #print axioms lines
lean pvnp/PvNP.lean
lean round2_gate2/results/lean/PvNP_axioms.lean    # axioms of every PvNP.lean theorem
```

Expected outputs are in `round2_gate2/results/`. Timings vary by machine; compare only the non-timing columns.

## 7. How to contribute or review

- Pick a claim ID from `round2_gate1/02_CLAIM_REGISTER*.md`.
- Re-check its proof or re-run its command.
- Write your result as a **new** file (never edit originals or earlier reports), with the date, your name, and what you checked.
- The repository design for doing this on GitHub is in `round2_gate3/10_RESEARCH_LAB_ARCHITECTURE.md`.

## 8. Priorities

[Line removed in the public copy: personal schedule.]
