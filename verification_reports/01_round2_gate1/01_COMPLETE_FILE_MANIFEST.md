# 01 — Complete file manifest (Gate 1)

Prepared: 2026-12-29, about 21:55 UTC (3:25 AM IST, 30 Dec). Auditor: Claude, Round 2 thread.
Scope: every file the Master Research Directive lists, plus every file actually present in this project.

## 0. How this inventory was made

- **Searched:** the project's shared folder (`/mnt/project-files/`, all subfolders), the attachments on your directive message (there are none), the project chat and both project threads, and the project's Claude Doc. This project was not upgraded from an older project, so there is no older chat history to search.
- **Not searchable from here:** your own computer, other claude.ai chats outside this project, email, Google Drive. Your computer is not linked to this thread.
- **Integrity:** SHA-256 hashes below were computed on 2026-12-29. Original files were not modified. One correction to my own conduct: while running `grid.py` earlier in this session, Python wrote a cache folder `pvnp/__pycache__/` next to the originals. I deleted it; it contained only compiled bytecode that I generated, and no original file was touched.

## 1. Expected inventory versus what exists

| # | Expected file | Status | What exists instead / notes |
|---|---|---|---|
| 1 | `P vs NP — attempt log, round 1.pdf` | **MISSING** | No attempt-log file anywhere in the project. The closest material is the "Phase 2 results" section of the Claude Doc (row D1), which covers T2_n circuits, not Results A or B. |
| 2 | `P versus NP literature review and barriers.pdf` | **MISSING as a PDF** | The project has a live Claude Doc with this exact title (D1). A PDF would be an export of some revision of it. I cannot tell which revision either PDF came from. |
| 3 | `P versus NP literature review and barriers (1).pdf` | **MISSING** | "(1)" is the usual browser suffix for a second download of the same filename. Whether it is a duplicate or a different revision **cannot be determined** without both files. Not compared. |
| 4 | `round1_results.txt` | **MISSING** | — |
| 5 | `e1_pigeonhole.py` | **MISSING** | — |
| 6 | `e2_xorsat.py` | **MISSING** | — |
| 7 | `e2b_extend.py` | **MISSING** | — |
| 8 | `e2b_regular_xorsat.py` | **MISSING** | — |
| 9 | `ed_local.py` | **MISSING** | Presumably the Element Distinctness / columnsort code behind Result B (inferred from the filename only; contents unknown). |
| 10 | `grid.py` | **PRESENT** | `pvnp/grid.py` (P3). |
| 11 | `circ.py` | **PRESENT** | `pvnp/circ.py` (P2). |
| 12 | `PvNP.lean` | **PRESENT** | `pvnp/PvNP.lean` (P1). |
| 13 | `PvsNP_Round1.lean` | **MISSING** | Per your instruction, every claim depending on it is UNVERIFIED. |

**Summary: 3 of 13 expected files are present; 10 are missing** (counting the two PDFs separately and the literature review as missing in PDF form). All material for **Result A** (oracle / linear space) and **Result B** (Element Distinctness / columnsort) is missing: neither result is mentioned anywhere in the project's files, doc, or chat. I searched the doc text for "oracle", "distinct", "columnsort", "pigeonhole" and "xor": the only hits are the literature-review paragraphs on relativization, algebrization, locality and SoS, which are background, not Results A or B.

## 2. Files actually present

### 2a. Original Round 1 files (preserve; do not edit)

| ID | Path | Size (bytes) | SHA-256 | Last modified (UTC) | Origin |
|---|---|---|---|---|---|
| P1 | `pvnp/PvNP.lean` | 5006 | `d2f8bee3835ce66de95928c4c4459182e762ab2cc5fe89ab2c9126b111fb1eff` | 2026-12-29 19:54 | AI-generated in Round 1 thread "Review P versus NP literature and barriers" |
| P2 | `pvnp/circ.py` | 4844 | `de214b3c31e929c5e3f635f5ae15f42265ef7a38730582dcf20ad5d42f3d13c0` | 19:54 | same |
| P3 | `pvnp/grid.py` | 2301 | `3cc811eb7e3cfe4edbbb148198005b3bfac6e561c8bae832522bc55c188da70b` | 19:54 | same |
| P4 | `pvnp/run_bg.py` | 430 | `e7f700244953b29d53ea21d41c668e7973090166a5a8deaa5672d46067b339d3` | 19:54 | same; **not in your expected list** |
| P5 | `pvnp/sym4.json` | 391 | `ed26122b74bc07b4fee66a68468c4cb3759f693130554626798be6ebc0f34401` | 19:54 | same; **not in your expected list**. Output file, not code. Note: despite the `.json` name it is not valid JSON — a second line `max 7` follows the JSON object. |
| D1 | Claude Doc "P versus NP: literature review and barriers", https://claude.ai/artifact/2CP3tdAjfGYRWp7Ad1XWBu | — | revision 16 (read 2026-12-29) | edited up to ~20:18 | AI-generated in the same Round 1 thread; a living document, so its content can change. |

No version identifiers exist inside any file (no version numbers, dates or changelogs). The only version handles are the hashes above and the doc's revision number.

### 2b. Files generated in this Round 2 thread (not originals)

Written before your directive was revised, under the first version of the Round 2 request. They are **Gate 2-type material that has not been presented or reviewed**, and they use "Result A/B" for the T2_n results, which conflicts with your current naming. I added a warning banner to their README and did not delete them, so nothing is lost.

| Path | Purpose |
|---|---|
| `pvnp/round2_audit/00_README.md` … `06_STUDENT_LEARNING_GUIDE.md` | First-version audit of the T2_n work, grid.py, circ.py, PvNP.lean and the literature review. |
| `pvnp/round2_audit/scripts/circ_fixed.py` | **Separate corrected copy** of circ.py (ordering rule changed from `<=` to `<`). Original untouched. |
| `pvnp/round2_audit/scripts/audit_checks.py`, `sat_validation.py`, `run_t2.py` | Re-check scripts. |
| `pvnp/round2_audit/results/*` | Raw outputs; `PvNP_with_axiom_printout.lean` = P1 plus `#print axioms` lines. |
| `round2_gate1/*` | This Gate 1 output. |

## 3. Purpose, dependencies, claims and connections per present file

### P1 `PvNP.lean`
- **Purpose:** machine-check three facts used in the Phase 2 section of D1.
- **Language / dependencies:** Lean 4, core library only (no Mathlib, no imports). The doc says Lean 4.33. Mathlib version: not applicable.
- **Contents:** `AtLeastTwo`, `grid_lemma`; a small circuit language (`Op`, `Node`, `Gate`, `evalGates`), `t2Circuit9`, `popcount`, `t2Circuit9_size`, `t2Circuit9_correct`; `rr_core`, `rr_core_exact`. No `sorry` appears in the text.
- **Claims:** LEAN-01 … LEAN-06 in 02.
- **Connections:** the circuit `t2Circuit9` is the n = 9 grid circuit that `grid.py` builds; `grid_lemma` is the lemma in D1's Result 2 proof; `rr_core` is D1's "Result 4".
- **Compilation evidence so far:** compiled earlier in this thread with Lean 4.33.0 (conda-forge build), no errors; axioms printed. This belongs to Gate 2 and will be re-presented there.

### P2 `circ.py`
- **Purpose:** find minimum-size B2 circuits by asking a SAT solver "is there a circuit with s gates?" for s = 1, 2, ….
- **Dependencies:** Python 3; `python-sat` (PySAT) with solver `cadical153`; standard library `itertools`, `sys`, `time`. Python and PySAT versions used in Round 1: **not recorded**.
- **Functions:** `find_circuit`, `eval_circuit`, `size`, `sym`.
- **Claims:** CODE-01 … CODE-07.
- **Connections:** imported by P4; produced the values in P5 and the exact sizes quoted in D1 (Phase 2 "Setup", "Validation", Result 1, Result 3, "SAT runs").
- **Already-visible issues (to be audited in Gate 2):** the `timeout` parameter of `find_circuit` is accepted but never used; the ordering constraint `if q <= p` (see CODE-05).

### P3 `grid.py`
- **Purpose:** build Dunne-style row/column circuits for T2_n, pick the best number of rows, and check them on every input for n ≤ 20.
- **Dependencies:** Python 3 standard library only.
- **Claims:** CODE-08 … CODE-10.
- **Connections:** gives the 21-gate n = 9 circuit (same as P1) and the 29-gate n = 12 circuit quoted in D1.

### P4 `run_bg.py`
- **Purpose:** one SAT query for T2_n with s gates, prints JSON. Imports P2.
- **Claims:** none of its own; its outputs are not saved anywhere in the project (no log files exist).
- **Connection:** presumably used for D1's "SAT runs at n = 5 to 7" (inferred from its arguments; no log proves it).

### P5 `sym4.json`
- **Purpose:** minimum B2 size of each of the 32 symmetric 4-input functions (key = value vector over weights 0…4).
- **Claims:** CODE-11 (32 values, max 7).
- **Provenance gap:** no script in the project writes this file; the command that produced it is not recorded.

### D1 Claude Doc (literature review + Phase 2)
- **Purpose:** literature review, barrier analysis, research plan, then Phase 2 results.
- **Claims:** LR-01 … LR-63 (literature review) and P2-01 … P2-17 (Phase 2) in 02.
- **Connections:** cites P1, P2, P3 by name ("Code and the Lean file are in the project files under pvnp/").
- **Version drift risk:** it is editable. Any PDF exported from it reflects whatever revision existed at export time. If you upload the two PDFs, I will compare each against revision 16 and against each other, line by line.

## 4. Missing files: consequences

| Missing file | What cannot be audited until it arrives |
|---|---|
| Attempt log PDF | The statements, definitions and proofs of **Result A** and **Result B**; any other Round 1 claims recorded only there. |
| Both literature-review PDFs | Whether they match D1; whether they are duplicates or different revisions. |
| `round1_results.txt` | All reported numbers from e1/e2/e2b experiments; the consistency check e2b vs e2 vs results that you asked for. |
| `e1_pigeonhole.py`, `e2_xorsat.py`, `e2b_extend.py`, `e2b_regular_xorsat.py` | Every pigeonhole / XOR-SAT / resolution experiment claim. |
| `ed_local.py` | The computational side of Result B (columnsort, comparator and gate counts). |
| `PvsNP_Round1.lean` | Any formal claim it contains. All such claims: **UNVERIFIED**. |

Per directive rule 13, I have not reconstructed any of these files' contents from their names or from summaries.

**Note on Result A and Result B wording.** The only text I have for them is the description in your directive (for example "SPACE^{Ã}[O(n)] ⊆ SIZE^A[O(n)]", "four gates and O(n) wires", "O(n)-size oracle circuit" for Element Distinctness via columnsort). That is your summary of the claims, not the original statement. I register it in 02 as such, with status UNVERIFIED.

## 5. Duplicates and version drift

- **Duplicates among present files:** none. All five original files have different hashes and purposes.
- **Possible duplicate pair:** the two literature-review PDFs (items 2 and 3) — undecidable without the files.
- **Version drift detected:**
  1. D1 is a living doc at revision 16; any PDF may differ from it.
  2. `PvNP.lean` exists, while your list also names `PvsNP_Round1.lean`. The names suggest two different Lean files (possibly from two different Round 1 sessions). Not comparable without the second file.
  3. The project's own memory notes and doc describe Round 1 as "literature review + T2_n circuit experiments + Lean". Your directive describes Round 1 as including an oracle construction, Element Distinctness, pigeonhole and XOR-SAT experiments. **This strongly suggests there were two separate Round 1 efforts**, and only the T2_n one is in this project. Please confirm.

## 6. Dependency map

```
Present in project                              Missing (expected)
------------------                              ------------------
D1 Claude Doc (rev 16)                          Attempt log PDF ──► Result A, Result B
 ├─ Literature review (LR-*)                     ├─► PvsNP_Round1.lean ?
 └─ Phase 2 results (P2-*)                       ├─► ed_local.py ──► Result B numbers
     ├─ P3 grid.py ──► 21-gate T2_9, 29-gate T2_12   └─► e1/e2/e2b*.py ──► round1_results.txt
     │        └──────► P1 PvNP.lean (t2Circuit9, grid_lemma)
     ├─ P2 circ.py ──► exact sizes (T2_2..4, XOR, MAJ_3)   Lit-review PDFs (2) ─?─ D1
     │     ├─► P5 sym4.json  (producer not recorded)
     │     └─► P4 run_bg.py ──► "n = 5..7 timed out" (no logs)
     └─ P1 PvNP.lean ──► rr_core ("Result 4")
```

## 7. Prioritised audit sequence

See `GATE1_AUDIT_PLAN_AND_STATUS.md` for the full plan. Short version:

1. **Blocked until uploaded:** attempt log PDF → Result A, Result B (highest priority; they are what you asked to audit).
2. `PvsNP_Round1.lean` and `ed_local.py` (formal and computational backing for A and B).
3. Literature-review PDFs (duplicate/revision check against D1).
4. `round1_results.txt` + e1/e2/e2b scripts.
5. Available now: D1 Phase 2 claims (P2-*), then P2 circ.py, P3 grid.py, P1 PvNP.lean — mostly Gate 2 work.
