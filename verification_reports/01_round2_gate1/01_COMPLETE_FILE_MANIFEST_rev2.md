# 01 — Complete file manifest, revision 2

Prepared 2026-12-29, about 22:25 UTC. This **supersedes** `01_COMPLETE_FILE_MANIFEST.md` (rev 1, preserved unchanged). The change: your 22:02 UTC message delivered 14 files.

## 1. Expected inventory: status now

| # | Expected file | Status | Stored at (unchanged copy) | SHA-256 |
|---|---|---|---|---|
| 1 | P vs NP — attempt log, round 1.pdf | **PRESENT** (12 pages, Claude Docs export, dated 30 Dec 2026) | `round1_originals/P_vs_NP_-_attempt_log__round_1.pdf` | `70a6635168bbb249be48db820245bce54b141c44c3410add8b87f0324942133b` |
| 2 | P versus NP literature review and barriers.pdf | **PRESENT** (14 pages) | `round1_originals/P_versus_NP_literature_review_and_barriers.pdf` | `f473b900c318695b7690ce1dab05ff07673bb335459ff9b3360bd019d5f91c07` |
| 3 | P versus NP literature review and barriers (1).pdf | **PRESENT. DUPLICATE of #2** (byte-identical: same hash, same size 104,391 bytes) | `round1_originals/P_versus_NP_literature_review_and_barriers_1.pdf` | same as #2 |
| 4 | round1_results.txt | **PRESENT** | `round1_originals/round1_results.txt` | `151bd587564dfac29057e1ab232ed63e1c6a1d499311d670ec6a2ff9abe678a5` |
| 5 | e1_pigeonhole.py | **PRESENT** | `round1_originals/e1_pigeonhole.py` | `174308478c1e2fdf32f217044bb4730214e6f69320f9ce508e2893fcc48e81c7` |
| 6 | e2_xorsat.py | **PRESENT** | `round1_originals/e2_xorsat.py` | `a94bb399ddd83de113ae3432ddbd97a5a33c1c379d74dbe31e083412c7d3dd62` |
| 7 | e2b_extend.py | **PRESENT** | `round1_originals/e2b_extend.py` | `de87bdfd4eb158f8b882e13b837d503f1e33dd15dc7adcfed9136a21ed5e63b5` |
| 8 | e2b_regular_xorsat.py | **PRESENT** | `round1_originals/e2b_regular_xorsat.py` | `b34c10096ac10c10ba0419fdd1a5fa9d0e4684aaceebd57fbdc8ad93cb9ba070` |
| 9 | ed_local.py | **PRESENT** | `round1_originals/ed_local.py` | `7b8d619c83d5a5e0d1d1d2aba9856e1f7648902aea713f31c03816d2dafb32fa` |
| 10 | grid.py | PRESENT | `pvnp/grid.py` | `3cc811eb…b70b` (rev 1) |
| 11 | circ.py | PRESENT | `pvnp/circ.py` | `de214b3c…c13c0` (rev 1) |
| 12 | PvNP.lean | PRESENT | `pvnp/PvNP.lean` | `d2f8bee3…1eff` (rev 1) |
| 13 | PvsNP_Round1.lean | **PRESENT** (your 21:55 message said it was not attached; it did arrive at 22:02) | `round1_originals/PvsNP_Round1.lean` | `b850346b32df73e926b4a404e216f877e33eb8e80f3ee5605adf75fa1a2e4058` |

**All 13 expected files are now present. One pair is an exact duplicate (#2 = #3).**

Also received: copies of four of my Gate 1 drafts (`01`, `02`, `03`, `GATE1_AUDIT_PLAN_AND_STATUS`). They are stored apart in `round2_gate1/user_uploaded_copies/`. `01` and `03` are byte-identical to my drafts. `02` and `GATE1…` are my **earlier** versions, from before the 21:53 UTC updates. These are not Round 1 material.

Handling: the uploads were copied byte-for-byte into the project folder `round1_originals/`, using the names you gave them. Nothing was edited.

## 2. Two Round 1 bodies of work

The bundle confirms that there were **two separate Round 1 efforts**:

| | Round 1 "T2" (this project) | Round 1 "attempt log" (other workspace) |
|---|---|---|
| Main document | Claude Doc rev 16 (= literature-review PDFs, see §3) | Attempt log PDF |
| Results | T2_n circuits (P2-*), RR arithmetic lemma | Routes 1, 2; Result A (oracle); Result B (ED/columnsort) |
| Code | `circ.py`, `grid.py`, `run_bg.py`, `sym4.json` | `e1_*.py`, `e2_*.py`, `e2b_*.py`, `ed_local.py`, `round1_results.txt` |
| Lean | `PvNP.lean` (Lean 4.33, 5 theorems) | `PvsNP_Round1.lean` (Lean 4.37.1 per its header, 14 theorems) |

## 3. Literature-review PDF vs the project's Claude Doc

I compared the text of the PDF with the text of the live Claude Doc (revision 16), word by word after normalising whitespace. Similarity is 0.97. Every difference found is a layout artefact: LaTeX source of two display formulas that the PDF prints and the doc renders, and reordered table cells. **I found no substantive difference.** The PDF includes the "Phase 2 results" section (T2_n). **Conclusion: both PDFs are one export of the project's Claude Doc, at revision 16 or a revision with the same text.**

## 4. Missing dependency discovered: an "earlier review/report"

The attempt log and `PvsNP_Round1.lean` refer to items that do **not** exist in the supplied literature review:
- "the review's Proposition 1" (Lean `P_eq_NP_iff`, "abstract form");
- "the review's / earlier report's Proposition 2" (fan-in n^{1/2+δ}; Lean `injective_iff_groupPairs`);
- "open question Q1", "Q2", "Q3" (Result A "answers Q2"; Result B "partly answers Q1").

The supplied PDF has no numbered Propositions and no Q1–Q3. **So there is another document (an earlier review or report from the other workspace) that is MISSING.** Claims that depend on it: the "answers Q2 / partly answers Q1" framing, and the content of "Proposition 2" that Result B "extends". Both are UNVERIFIED.

## 5. New files: purpose, dependencies, claims

| File | Purpose | Dependencies | Claims (IDs in `02` rev 2) | Connections | Origin |
|---|---|---|---|---|---|
| Attempt log PDF | Round 1 report: Routes 1–2, Results A–B, Lean summary, barrier scorecard, open questions | Missing "earlier review" (§4); 2026 external notes | AL-*, A-*, B-*, R1-*, R2-* | Cites all scripts and the Lean file | AI-generated (Claude Docs export), dated 30 Dec 2026 |
| `ed_local.py` | Builds the columnsort network, checks sorting (0-1 principle for 16 keys; random tests), builds gate-level ED circuits for small cases, compares the gate count with the formula, tabulates large n | Python standard library only | B-*, EXP-B* | Result B; matches Lean W/D definitions | AI-generated |
| `PvsNP_Round1.lean` | Core Lean 4 (header says 4.37.1), 14 theorems, 5 `#guard` tests | none (no Mathlib) | LEAN2-* | Result B counting; "review's Propositions 1, 2" | AI-generated |
| `round1_results.txt` | Raw outputs (run 2026-12-30) of ed_local, e1, e2, e2b + extend, and the Lean axiom printout | — | EXP-* | All scripts | Generated output; contains at least one hand-written line (§6) |
| `e1_pigeonhole.py` | PHP(n) CNF; MiniSat 2.2 / Glucose 4 conflict counts with a 30M budget | PySAT | EXP-R1* | Route 1 | AI-generated |
| `e2_xorsat.py` | Planted random 3-XORSAT, α = 0.9: Gaussian elimination, WalkSAT-style search, CDCL | PySAT | EXP-R2* | Route 2; imported by e2b scripts | AI-generated |
| `e2b_regular_xorsat.py` | Planted 3-regular 3-XORSAT, CDCL vs Gauss, n = 30…150 | PySAT, e2_xorsat | EXP-R1b* | Route 1 | AI-generated |
| `e2b_extend.py` | Same, n = 165…240, seed 11, 20M budget | PySAT, e2_xorsat, e2b_regular_xorsat | EXP-R1b* | Route 1 | AI-generated |

## 6. Version drift and inconsistencies found (recorded, not fixed)

1. **e2b_extend output is incomplete.** The script loops over n = 165, 180, 195, 210, 225, **240**. It stops early only if the median time exceeds 60 s. At n = 225 the median is 9.38 s, so n = 240 should have run. `round1_results.txt` ends at 225. Either the run was cut off or the output was truncated. The e2b table header is also printed twice (one from each script; consistent with concatenation).
2. **Hand-written line in the results file.** "glucose4 11 (not run: stopped after n=10 to save time …)" cannot be printed by `e1_pigeonhole.py`, which would have tried Glucose at n = 11. This line was added by hand or by a different run.
3. **Lean version drift.** `PvsNP_Round1.lean` says it was checked with Lean 4.37.1. This sandbox has Lean 4.33.0, which `PvNP.lean` used. A Gate 2 compile may differ.
4. **Doc vs code: fan-in formula.** AL: fan-in ≤ 2^τℓ. Code: max(2^{max(τ,3)}ℓ, 2ℓ). The two agree for τ ≥ 3; for τ < 3 the code uses 8ℓ.
5. **Table rows outside the proposition.** In `round1_results.txt` [4], rows with τ = 3 exceed their fan-in target (for example e = 20, n^{1/4} target ≈ 80.5, actual 320) and are outside Proposition B (τ ≥ 4).
6. **Weak test case.** ED test m = 64, ℓ = 4 has no distinct inputs possible (16 < 64), so it only checks the trivial case.
7. **External labels.** AL's "OpenAI's Theorem 2.2" does not appear in the Williams note that AL cites (opened in this audit), and AL gives no source for it.

## 7. Dependency map (both Round 1 bodies)

```
OTHER WORKSPACE                                              THIS PROJECT
Attempt log PDF (AL)                                          Claude Doc rev16 == lit-review PDF (x2, duplicate)
 ├─ Route 1 ─► e1_pigeonhole.py ─┐                            └─ Phase 2 ─► grid.py, circ.py(+run_bg.py, sym4.json), PvNP.lean
 │           e2b_regular_xorsat.py ─► e2b_extend.py ─┤
 ├─ Route 2 ─► e2_xorsat.py (imported by e2b*) ──────┼─► round1_results.txt (raw outputs; see §6)
 ├─ Result A ─► (pen and paper only)                 │
 ├─ Result B ─► ed_local.py ─────────────────────────┘
 │             PvsNP_Round1.lean (shape, W_le, D_le, nodup_iff_adjDistinct)
 ├─ "review's Prop. 1, 2; Q1–Q3" ─► MISSING earlier review/report (§4)
 └─ External, unrefereed: Williams note (13 Dec 2026, opened); "OpenAI Theorem 2.2" (unverified)
```

## 8. Prioritised audit sequence (updated)

1. Result A: **done** (03 rev 3, Part I.A).
2. Result B: **done** (03 rev 3, Part I.B), conditional on Leighton's theorem.
3. Routes 1–2, mathematical content: **done** (03 rev 3, Part I.C).
4. Gate 2 (after your review): run all scripts; compile both Lean files; audit `circ.py`'s constraint and the unused `timeout`; check the §6 inconsistencies; open the unverified citations.
5. Ask for the missing earlier review/report (§4).
