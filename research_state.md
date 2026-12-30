# research_state.md (verification_reports/03_round2_gate3/10 §6)

Updated 2026-12-30 ~08:35 UTC by Claude (thread "Run the 90-day research plan").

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
- **Next task:** (a) read literature L-006 (GitHub issue on six-input symmetric functions) before any n = 6 compute; (b) if still open, write a resumable cube runner (skips cubes already in a results file) and run T2_6 at s = 10 (~14 h on 4 cores), then estimate s = 11, 12 from samples. s = 12 may be out of reach here.
- **Continuation prompt:** "Continue AI-MATH-LAB from research_state.md. Keep originals and gate files unchanged; use the 9 labels; no P vs NP claims."
