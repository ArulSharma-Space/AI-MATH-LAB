# Gate 1 — prioritised audit plan, gate report, and continuation note

Prepared 2026-12-29 (about 3:30 AM IST on 30 Dec). Companion to `01_COMPLETE_FILE_MANIFEST.md` and `02_CLAIM_REGISTER.md`.

## 1. Prioritised mathematical audit plan

Priority is set by (a) what you asked to audit most, (b) whether the source exists, (c) how much else depends on the claim.

| Order | Item | Claims | Source available? | What the audit will do (`03_MATHEMATICAL_AUDIT.md`) |
|---|---|---|---|---|
| 1 | **Result A**: SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)] | A-01 … A-05 | **No** — attempt log missing | Extract exact statement and definitions; rebuild oracle, padding and unique decoding; check length inequalities, query-length limits, multilinear-extension well-definedness (field size vs dimension), space and query-tape accounting, oracle fan-in, gate vs wire count ("four gates, O(n) wires"), uniformity; then compare with Wilson (1985) "Relativized circuit complexity" and Aaronson–Wigderson (2008), both to be opened and checked before being cited. |
| 2 | **Result B**: Element Distinctness in O(n)-size oracle circuits via columnsort | B-01 … B-03 | **No** — attempt log and `ed_local.py` missing | Check Leighton's columnsort preconditions (shape r × s with r ≥ 2(s−1)² and s dividing r, as I recall it — to be verified from the source before use), rounding, recursion, stage and comparator counts, oracle gate count and fan-in, depth, work recurrence, base cases, duplicate handling, and the final "adjacent equal" test; then determine what changes at polylog fan-in. |
| 3 | Barrier analysis attached to A and B | to be extracted | **No** | Separate "this is a necessary condition for a future proof" from "this is a new lower bound or separation". |
| 4 | `PvsNP_Round1.lean` claims | X-02 | **No** | Compile, print axioms, compare statements with A/B. |
| 5 | Literature-review PDFs vs Claude Doc rev 16 | LR-* | PDFs **no**; doc yes | Text diff each PDF against rev 16 and against each other. |
| 6 | Phase 2 T2_n results | P2-09 … P2-14, P2-16 | Yes | **Done** in `03_MATHEMATICAL_AUDIT.md` Part II (10-step format). |
| 7 | Barrier claims in the literature review | LR-37…LR-52, LR-68 … LR-80 | Yes | **Done** in `03` Part III (8 topics; necessary condition vs actual result). Full-text source checks remain for Gate 2. |
| 8 | Remaining LR claims | LR-01 … LR-67, LR-81, LR-82 | Yes | Source check (Gate 2 literature review). |

Items 6 and 7 are done (file 03). Item 8 is Gate 2 literature work. Items 1–5, the core of your request, are blocked.

## 2. Gate 1 report

**Completed work**
- Searched the whole project; full inventory with hashes (`01`).
- Detected missing files (10 of 13 expected) and flagged likely version drift: the project's Round 1 is a different body of work (T2_n circuits) from the one your directive describes (oracle construction, Element Distinctness, pigeonhole, XOR-SAT).
- Registered 120+ claims with unique IDs, one claim per ID (`02`).
- Wrote this prioritised plan.
- Wrote `03_MATHEMATICAL_AUDIT.md` for the available material: T2_n results (all PROVED after closing two unstated steps; all KNOWN in substance) and the barrier analysis (no new lower bound or separation in Round 1; LR-52 and LR-51 wording problems added).

**Unresolved claims**
- Results A and B entirely (A-01 … B-03), all claims of the missing files (X-01, X-02).
- Most literature-review claims (UNVERIFIED until sources are opened).

**Missing evidence**
- Attempt log PDF; both literature-review PDFs; `round1_results.txt`; `e1_pigeonhole.py`; `e2_xorsat.py`; `e2b_extend.py`; `e2b_regular_xorsat.py`; `ed_local.py`; `PvsNP_Round1.lean`.
- Round 1 SAT logs, solver versions and seeds (never saved).
- The command that produced `sym4.json`.

**Errors discovered** (all recorded in `02`, none repaired in the originals)
- CODE-05: `circ.py` ordering rule `if q <= p` can exclude valid optimal circuits. Answer to your specific question: yes — two independent gates with the same unordered input pair and different operations can never be adjacent under this rule, and there are circuits (example in `02`) where every valid ordering makes them, or another pair, violate it. Round 1's reported numbers were nevertheless reproduced with the rule fixed and with it removed (earlier, unreviewed R2 work).
- CODE-08: `timeout` parameter unused.
- CODE-12: misleading `√n` column in `grid.py` output.
- LEAN-06: Lean file header overstates what `rr_core` proves.
- LR-73: Williams/natural-proofs "largeness" statement probably the wrong way round.
- `sym4.json` is not valid JSON.
- Doc proofs of P2-12 and P2-14 leave standard steps unstated (INCOMPLETE as written).

**Corrections made**
- None to any original file.
- Before your revision, I had written a separate corrected copy `pvnp/round2_audit/scripts/circ_fixed.py`. It is a full copy, not yet a unified diff; Gate 2 will add the diff and the five-point correction note your patch policy requires.
- Deleted Python cache folders that my own runs created (`pvnp/__pycache__`, `round2_audit/scripts/__pycache__`).
- Added a warning banner to `pvnp/round2_audit/00_README.md` saying it predates your revision, uses "Result A/B" for different results, and is unreviewed.

**Work done outside Gate 1 before your revision (disclosed, not relied on)**
- Re-ran `grid.py`, `circ.py` validations, and compiled `PvNP.lean` with Lean 4.33.0 (all compiled; axioms printed). Started two longer SAT runs (T2_5 with 9 gates, T2_6 with 12); I **stopped them after about 20 minutes without a result** when you revised the request. Nothing was established by them.

**Remaining tasks (Gate 1)**
- `03_MATHEMATICAL_AUDIT.md` Part I: Results A and B (blocked on files). Parts II and III are done.

**Gate-completion decision: Gate 1 is NOT complete.** The inventory, claim register, and the audit of all available material (03 Parts II–III) are done, but the mathematical audit of Results A and B cannot start because their sources are missing. Per your instructions I have not started Gate 2 or Gate 3.

## 3. What I need from you

1. Upload the missing files to this thread (or tell me where they are). The essential ones are the **attempt log PDF**, **`PvsNP_Round1.lean`** and **`ed_local.py`**. The others are needed for Gate 2.
2. Confirm whether Results A and B came from a different chat than this project's Round 1 thread. If so, uploading the attempt log from that chat is enough to start.

## 4. Research state record

- **Current gate:** 1 (in progress, blocked).
- **Files inspected:** P1 `PvNP.lean`, P2 `circ.py`, P3 `grid.py`, P4 `run_bg.py`, P5 `sym4.json`, D1 Claude Doc rev 16.
- **Claims registered:** A-01…A-05, B-01…B-03, X-01, X-02, P2-01…P2-24, CODE-01…CODE-12, LEAN-01…LEAN-07, LR-01…LR-82, MEM-01…02.
- **Claims verified:** see `02` §8.
- **Claims rejected (INCORRECT):** CODE-05, CODE-08, CODE-12, LEAN-06, LR-73.
- **Open issues:** missing files; uncertified SAT UNSAT results; T2_n exact values for n = 5…9.
- **Required files:** listed in §3.
- **Exact next task:** on receipt of the attempt log, extract Results A and B verbatim into new claim IDs (replacing the paraphrased A-0x/B-0x), then write Part I of `03_MATHEMATICAL_AUDIT.md`, starting with Result A (compare with Aaronson–Wigderson 2009 and Wilson 1985), then Result B (compare with Chen et al. 2020 on oracle fan-in).

## 5. Continuation instruction (paste into the next session)

```
Continue the P vs NP Round 2 audit, Gate 1. Read /round2_gate1/01_COMPLETE_FILE_MANIFEST.md,
02_CLAIM_REGISTER.md and GATE1_AUDIT_PLAN_AND_STATUS.md in the project files first.
Gate 1 is NOT complete: Results A (SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)]) and B (Element Distinctness
via columnsort) are unaudited because the attempt log PDF, PvsNP_Round1.lean and ed_local.py were
missing. 03_MATHEMATICAL_AUDIT.md Parts II-III (T2_n results, barriers) are done. If those files are now
attached, verify their hashes, add them to the manifest, extract Results A and B verbatim into the
claim register, and write Part I of 03_MATHEMATICAL_AUDIT.md. Do not start
Gate 2 or 3. Do not modify original files. pvnp/round2_audit/ predates the revised directive and is
unreviewed; its "Result A/B" mean the T2_n results, not the directive's A and B.
```
