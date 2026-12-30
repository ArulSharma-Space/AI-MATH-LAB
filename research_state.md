# research_state.md (verification_reports/03_round2_gate3/10 §6)

Updated 2026-12-30 ~09:00 UTC by Claude (thread "Run the 90-day research plan").

- **Current task:** 90-day plan, Claude-doable parts. Lab skeleton (plan weeks 9, 11) done locally; Lean compile (week 10) done;
  Knuth check (week 8) done second-hand; Q2 at n = 5 finished: C(T2_5) = 10 certified (cube-and-conquer). Known value, not new.
- **Files touched:** only `AI-MATH-LAB/` (new files). Originals, Gate 1–3 files, patches unchanged (`check.sh` step 1).
- **Claims changed:** new LAB-LEAN-01/02 (FORMALLY VERIFIED). LAB-Q2-00 and LAB-Q2-01 PROVED (computer-assisted).
- **Open issues:**
  1. (done) T2_5 at s = 9.
  2. T2_6 at s = 10 probe interrupted too (46 min, no answer).
  3. TAOCP 4A §7.1.2 not opened; confirm the printed value of C(T2_5) (Arul, plan week 8, optional).
  4. No human independent review yet (10 §5).
- **Deliberately not done:** Q1 lower bounds; any P vs NP attempt; contacting anyone (GitHub mirror made at Arul's request, private); paper writing.
- **Next task:** roadmap week 1 done except reading L-006 (fetch was rate-limited; retry). Weeks 2-4 run started 2026-12-30: resume with experiments/2027-01_T2_6_s10/command.txt (results.jsonl records finished cubes; check `grep -c VERIFIED`).
- **Continuation prompt:** "Continue AI-MATH-LAB from research_state.md. Keep originals and gate files unchanged; use the 9 labels; no P vs NP claims."

## Addendum ~13:20 UTC (claude.ai chat; independent check, pull request `claude/t2-5-independent-check-and-gate3-report`)

- **Added:** `verification_reports/05_T2_5_independent_check/` and `verification_reports/03b_round2_gate3_external/`. No claim status changed.
- **Findings for this registry (proposals in 05/REPORT.md §6):**
  1. The certified CNFs (s = 7, 8, 9 base, 10) are byte-identical to `circ_fixed.py`'s, so the completeness proof in 05 §2.2 covers them. 800/800 rewritten T2_5 circuits are accepted by the real CNF, and the 16-cube split for s = 9 covers every case.
  2. Lemma 1 (gate elimination) gives C(T2_n) >= C(T2_{n-1}) + 2. With LAB-Q2-01 this yields **C(T2_6) >= 12**, so only s = 12 is open for LAB-Q2-02, not s = 11 and 12.
     The T2_6 s = 10 run started at 12:42 UTC (`experiments/2027-01_T2_6_s10/`) therefore tests Lemma 1 rather than being needed for the bound,
     if the lemma survives review. A SAT answer there would refute Lemma 1, LAB-Q2-01 or the encoding.
  3. The C5 comment in `circ_fixed.py` / `circ_gate2.py` says "<" where the code requires "≤". This is documentation only.
  4. `rup_check.py` (02b) falsely rejects glucose-family DRUP proofs unless deletions are ignored. 02b's own CaDiCaL-based certificates are unaffected.
  5. The s = 8 and s = 9 DRAT proofs are not in Git (one is outside Git, the others deleted), so those checks rest on logs until regenerated.
- **Next (optional):** a human reads Lemma 1 and 05 §2.2; or run the pilot command in 05 §4 (re-certifies s <= 7 with a second toolchain).
