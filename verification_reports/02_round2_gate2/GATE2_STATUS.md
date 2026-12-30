# Gate 2: status report, decision and research state record

Prepared 2026-12-30, about 01:35 UTC (07:05 IST). Gate 1 files, deltas and all originals (`/round1_originals/`, `/pvnp/`) are unchanged. The 7 files re-uploaded with your approval message are byte-identical to the saved originals.

## 1. Completed work

| Deliverable | File | Done |
|---|---|---|
| Python audit, all 8 scripts run | `04_PYTHON_CODE_AUDIT.md` | ✓ |
| Lean audit, both files compiled under Lean 4.37.1 (Round 1's version) and 4.33 | `05_LEAN_FORMAL_VERIFICATION_AUDIT.md` | ✓ |
| Literature and novelty review | `06_LITERATURE_AND_NOVELTY_REVIEW.md` | ✓ |
| Separate patches (unified diffs + patched copies, tested) | `patches/` | ✓ |
| Audit scripts and raw outputs | `scripts/`, `results/` | ✓ |

## 2. Main findings

1. **Every Round 1 number was reproduced exactly** (non-timing values) by re-running the scripts with their fixed seeds. That covers `ed_local.py` (37/37 lines identical), e1, e2, e2b, e2b_extend, grid, circ/`sym4.json`, and the Lean axiom printout.
2. **The Round 1 results file is not the complete raw output.**
   - `e2b_extend.py` actually produces an n = 240 row (median 3,816,696 conflicts).
   - The "glucose4 11 not run" line was typed by hand. The script really runs n = 11 (UNSAT, 4,633,183 conflicts).
   - Two summary lines are missing.
   
   No conclusion changes.
3. **`circ.py`.** The `q <= p` rule is unsound, as found in Gate 1. With the fixed rule, whose completeness is proved in 04 §7, all 294 tested values are unchanged, and **500/500 UNSAT answers are DRAT-certified**. So C(T2₃) = 4, C(T2₄) = 7, the sym4 table and the 3-input histogram are now **PROVED, computer-assisted (not formalised)**. The `timeout` parameter was dead code. While patching it I found that pysat's CaDiCaL ignores interrupts.
4. **`ed_local.py`.**
   - The τ ≤ 3 clamp gives fan-in 8ℓ, and 9 of 20 table rows exceed their own fan-in target. All of those have τ = 3, which is outside Proposition B.
   - The m = 64, ℓ = 4 test is forced. Redone with ℓ = 6 and 7: it passes.
   - The bound also holds for ℓ > 1.
5. **Lean.** Both files compile with no `sorry` and standard axioms only. Mutated statements are rejected.
   - "propext only" (LEAN-07) holds under 4.33 but not under 4.37.1.
   - `rr_core` is still only fraction arithmetic.
   - `injective_iff_groupPairs` is near-tautological.
   - `PvsNP_Round1.lean` proves the arithmetic of Result B, not columnsort or the circuit.
6. **Literature.**
   - **Result A appears to be a special case of Chen–Hu–Ren, arXiv:2511.14038 (Nov 2025 preprint), Thm 1.5: BPE^{Ã} ⊆ SIZE^A[O(n)].** That depends on one check: their size measure was not found in the part I read. So A is class **B (known)**, not "likely folklore".
   - **"OpenAI Theorem 2.2" is real:** it is in the OpenAI preprint "The matrix multiplication exponent is nine fourths" (24 Nov 2026, unrefereed). I opened it and quote it in 06 §3. If correct, it gives ED an n(log n)^σ Boolean-circuit lower bound.
   - **Result B** (that bound cannot hold for n^ε-fan-in oracle circuits) is at most a **potentially new observation (class D)**.
   - arXiv:2611.30887 is unrelated to A and B.
   - Leighton 1985 is located (MIT TM-272 / IEEE TC C-34(4)). Its theorem is confirmed through an opened secondary source (Chaudhry–Hamon–Cormen 2003).
7. **No claim is a new theorem (class E). Nothing advances P vs NP.**

## 3. Unresolved claims and missing evidence

- The **missing "earlier review/report"** (Propositions 1–2, Q1–Q3): A-14, B-11 and B-15 stay UNVERIFIED.
- Chen–Hu–Ren full text, AW 2009 definitions and Leighton's original paper: located or partly read only (arxiv.org downloads are blocked here; pages were read through a web-fetch tool).
- The 3-XORSAT thresholds 0.818/0.918: UNVERIFIED (the opened abstract has no numbers).
- The OpenAI Theorem 2.2 proof: not checked (111 pages, unrefereed).
- Wilson's "2n + o(n)" constant: not found.
- P2-18/P2-19 (Round 1's 28-minute SAT runs): no logs exist, so they stay UNVERIFIED.

## 4. Errors found in Gate 2 (new)

| ID | Item | Status |
|---|---|---|
| E-RES-1 | `round1_results.txt` truncated (n = 240 missing) | erratum |
| E-RES-2 | Hand-written Glucose line; missing summary lines | erratum |
| EXP-B6 | 9 table rows exceed their fan-in target | INCORRECT as labelled |
| EXP-B3 | m = 64 test uninformative | corrected test passes |
| LEAN-07 | "propext only" is version-dependent | corrected |
| A-13 | "likely folklore" understates a documented 2025 result | corrected |
| grid | dead gates when rows = 1 (affects n = 2 only); `best(n)` is not min(grid, chain) for n = 3, 5, 7 | noted |

My own error, disclosed: my first version of patch P-CIRC-2 hung on CaDiCaL. A test run was stopped after 10 minutes, and the patch was fixed and retested.

## 5. Gate-completion decision

**Gate 2 deliverables (04, 05, 06) are COMPLETE, pending your review.** The open items in §3 need either your files (the missing report) or reading full papers. None of them blocks Gate 2. **Gate 3 has not started.**

One honest note for your Gate 3 decision: the directive says Gate 3 should proceed only "when Gates 1 and 2 identify sound mathematical or computational contributions worth developing." What Gates 1–2 found is sound but **known** (A, the T2 work) or a **small conditional observation** (B). A paper is not justified as things stand. The learning roadmap (09), lab architecture (10) and 90-day plan (11) are still worth doing.

## 6. Research state record

- **Current gate:** 2 (complete, awaiting review)
- **Files inspected:** all 13 Round 1 files + `PvNP.lean`, `circ.py`, `grid.py`, `run_bg.py`, `sym4.json`
- **Claims verified in Gate 2:** EXP-* reproduced; CODE-02/03 PROVED; P2-02/03/05/06 PROVED (computer-assisted); LN2-* and LEAN-01…05 FORMALLY VERIFIED (Lean 4.37.1)
- **Claims rejected:** CODE-05, CODE-08, CODE-12, LEAN-06, LR-73 (from Gate 1); EXP-B6 (9 rows) as labelled; LEAN-07 as unqualified
- **Open issues:** §3
- **Required from you:** the "earlier review/report", if it exists
- **Exact next task:** on your go-ahead, Gate 3 begins with `07_RESEARCH_PAPER_ASSESSMENT.md` (expected verdict: no paper yet), then 08–11 and `00_MASTER_README.md` last

## 7. Continuation instruction (paste into a new session)

> Continue the P vs NP Round 2 audit in project "Math unsolved problems reserch". Read `/mnt/project-files/round2_gate2/GATE2_STATUS.md` first, then `round2_gate1/GATE1_STATUS_rev2.md`. Gates 1 and 2 are complete, pending my review. Originals are in `/round1_originals/` and `/pvnp/`; never edit them or earlier drafts; put corrections in separate files. [Either: "I approve Gate 2, start Gate 3 with 07_RESEARCH_PAPER_ASSESSMENT.md" / or: list your review comments.] Use the labels PROVED, FORMALLY VERIFIED, EXPERIMENTALLY TESTED, KNOWN RESULT, POTENTIALLY NEW, CONJECTURE, UNVERIFIED, INCORRECT, INCOMPLETE. Tooling notes: Lean 4.37.1 is downloadable from github.com/leanprover/lean4/releases; drat-trim from raw.githubusercontent.com/marijnheule/drat-trim.
