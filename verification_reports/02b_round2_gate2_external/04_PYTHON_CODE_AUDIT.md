# 04 — Python code audit (Gate 2)

Prepared 30 Dec 2026: runs and draft 01:00–02:00 UTC (06:30–07:30 IST); verification pass 05:15–05:45 UTC (10:45–11:15 IST, §0.5). Gate 2, item 1. Read with `01_COMPLETE_FILE_MANIFEST_rev2.md`, `02_CLAIM_REGISTER.md` (rev 1 + rev 2 delta) and `03_MATHEMATICAL_AUDIT*.md`.

**Bottom line.** Every Round 1 number that a supplied script prints was reproduced exactly on rerun, apart from wall-clock times. Two output gaps have a known cause: both were manual interventions by the Round 1 operator, not script behaviour.

- `e2b_extend.py` was killed during n = 240. Rerun here, n = 240 completes with 5 of 5 solved and a median of 3,816,696 conflicts.
- The Glucose n = 11 line in `round1_results.txt` was typed by hand. It says "not run", but that run was started and killed before finishing.

`circ.py`'s `q <= p` rule is unsound, confirmed by a forced-circuit test. It changes none of the reported sizes under the corrected or rule-free encodings. The minimum sizes C(T2_3) = 4, C(T2_4) = 7 and all 32 symmetric 4-input values are now **proven minimum**: an explicit circuit, evaluated independently, plus checked DRAT proofs that no smaller circuit exists **at every smaller size**, under a sound encoding. The proof checker was written in this session, because fetching `drat-trim` was blocked (§0.4). It was then stress-tested, and two other solvers agree on all 175 certified instances (§2.6.1 d).

## 0. Scope, independence, environment, provenance

### 0.1 Independence disclosure

The attempt-log scripts (`e1_*`, `e2_*`, `e2b_*`, `ed_local.py`) and `PvsNP_Round1.lean` were written earlier in this same chat. This audit is therefore partly a self-audit. Mitigations used: exact reruns from hashed copies, evaluators and checkers written separately from the audited code, exhaustive checks where feasible, and mutation tests (05). An audit by someone who did not write the code is still recommended before any external use. `grid.py` and `circ.py` came from the other project's T2 thread.

A second disclosure: the runs and first drafts of 04–06 were made by an earlier run of this same Gate 2 request, in this workspace, which was interrupted at about 07:30 IST. Nothing from that run was taken on trust. §0.5 lists what was re-executed or re-checked before delivery, and what changed as a result.

### 0.2 Where things are

This chat is not inside the project "Math unsolved problems reserch", so `/round1_originals/` and `/pvnp/` could not be written to from here. Instead:

- The uploads in this chat were left untouched.
- Byte-identical, read-only mirrors were made in `gate2/round1_originals/` and `gate2/pvnp/`. Every run used a separate working copy (`gate2/work/`).
- Nothing below modifies an original or a Gate 1 draft. Patched files are separate copies plus unified diffs in `gate2/patches/`.

### 0.3 Hash verification

All files match `01_COMPLETE_FILE_MANIFEST_rev2.md`.

| File | SHA-256 (first 16 hex) | Matches manifest rev 2 |
|---|---|---|
| `P_vs_NP_-_attempt_log__round_1.pdf` | 70a6635168bbb249 | yes |
| `P_versus_NP_literature_review_and_barriers.pdf` | f473b900c318695b | yes |
| `round1_results.txt` | 151bd587564dfac2 | yes |
| `e1_pigeonhole.py` | 174308478c1e2fdf | yes |
| `e2_xorsat.py` | a94bb399ddd83de1 | yes |
| `e2b_extend.py` | de87bdfd4eb158f8 | yes |
| `e2b_regular_xorsat.py` | b34c10096ac10c10 | yes |
| `ed_local.py` | 7b8d619c83d5a5e0 | yes |
| `PvsNP_Round1.lean` | b850346b32df73e9 | yes. Not attached to the Gate 2 message; recovered from this chat's Round 1 workspace, where it was written. |
| `PvNP.lean` | d2f8bee3835ce66d | yes |
| `circ.py` | de214b3c31e929c5 | yes |
| `grid.py` | 3cc811eb7e3cfe4e | yes |

**Not supplied to Gate 2:** `run_bg.py` and `sym4.json`. Claims resting only on them (P2-18, P2-19) stay UNVERIFIED. The 32 values `sym4.json` should contain were regenerated and proven minimum (§2.6.1), but they cannot be compared with the file.

### 0.4 Runner conditions

| Item | Value |
|---|---|
| Machine | Linux 6.18.44 x86_64, 2 vCPU, 7 GB RAM (Anthropic cloud workspace) |
| Python | 3.13.18 |
| PySAT | 1.9.dev28 (`minisat22`, `glucose4`, `cadical153` backends) |
| numpy | 2.5.3 (Gate 2 extra checks only) |
| Runner | `scripts/run_logged.sh NAME TIMEOUT WORKDIR CMD…`: records the command, UTC start and end, exit status and wall time; `timeout` enforces the cap; `python3 -B`, so no bytecode is written next to the code |
| Concurrency | Two processes at once on 2 cores, so wall times are inflated and not comparable to Round 1. Conflict counts are unaffected (the solvers are deterministic). |
| Blocked action | Auto mode refused `git clone` plus compiling of `drat-trim` (the standard DRAT checker). I did not work around it. Instead I wrote a ~150-line forward RUP/RAT checker (`scripts/rup_check.py`). It accepts solver proofs for PHP(3)–PHP(6) and rejects two corrupted cases (a proof replayed on a satisfiable formula; a proof starting with non-implied lemmas). It is far less tested than `drat-trim`, so "certified" below means "certified by this checker". Further soundness tests and an independent cross-solver check are in §2.6.1 (d). |

### 0.5 Verification pass (10:45–11:15 IST)

The first run started this check just before it was interrupted (07:29–07:30 IST: the rerun comparison and the every-smaller-size certification). This pass repeated both and did the rest.

| Check | Result |
|---|---|
| Upload hashes, this message's attachments | All 11 attached originals match manifest rev 2. `PvsNP_Round1.lean` (not attached) matches through the mirror. |
| Gate 1 drafts mirrored in `gate1_drafts/` | Byte-identical to the uploads (9 files) |
| Rerun outputs vs `round1_results.txt` (`verify/diff_reruns.py`, run twice) | `ed_local`: byte-identical. `e1`: all 13 completed rows identical except wall time. `e2`: all 27 lines identical once timing columns are removed. `e2b` + extend: all 14 rows identical in n, solved and median conflicts. The only new row is n = 240. |
| Lean (05) | 6 files × 2 toolchains = 12 compiles, all exit 0, no errors, no warnings. All 9 axiom printouts identical to the earlier logs. All 8 mutants still fail. |
| Certification gap | The earlier draft called C(T2_4) = 7 "proven minimum" with only s = 6 certified. Because the encoding asks for exactly s gates with no dead gates, that does not exclude a circuit with 5 or fewer gates. **Closed:** every smaller size is now certified (136 more UNSAT answers, all accepted). The run was repeated in this pass with identical clauses, answers and proof lengths. |
| Checker | 0 false acceptances in 484 soundness trials. MiniSat 2.2 and Glucose 4 agree on all 175 certified UNSAT instances. |
| Literature behind 06 | The key sources were re-opened; see 06 §2. |
| Corrections to the earlier draft | The certification gap above. G-F1 restated as 15 of 18 covered n, plus n = 2 (§2.5). The columnsort citation trail corrected (§2.4). A miscount fixed: 30 non-constant symmetric functions, not 31. P2-06 and P2-17 upgraded (§4). Errata E-7 to E-9 added. |

## 1. Run ledger

Seeds are the scripts' own fixed seeds. "Matches Round 1" compares every printed number except wall-clock times.

| Run | Command | Cap (s) | Start → end (UTC) | Exit | Wall (s) | Seed | Matches Round 1 |
|---|---|---|---|---|---|---|---|
| ed_local | `python3 -B ed_local.py` | 1200 | 01:03:56 → 01:04:46 | 0 | 49.1 | `random.seed(20261230)` | Identical, byte for byte |
| e1_pigeonhole | `python3 -B e1_pigeonhole.py` | 900 | 01:03:56 → 01:18:56 | **124** (cap) | 900.0 | none needed (deterministic) | All 13 completed rows identical in result and conflicts; Glucose n = 11 unfinished at the cap |
| e2b_regular_xorsat | `python3 -B e2b_regular_xorsat.py` | 900 | 01:04:46 → 01:04:48 | 0 | 2.2 | `Random(7)` | Identical |
| e2b_extend | `python3 -B e2b_extend.py` | 1500 | 01:04:48 → 01:17:04 | 0 | 735.7 | `Random(11)` | Identical for n = 165–225; **adds n = 240** |
| e2_xorsat | `python3 -B e2_xorsat.py` | 1500 | 01:17:04 → 01:18:51 | 0 | 107.9 | `Random(20261230)` | Identical |
| grid_20 | `python3 -B grid.py 20` | 900 | 01:18:52 → 01:19:07 | 0 | 15.1 | deterministic | No Round 1 log exists; matches the doc's 21 (n = 9) and 29 (n = 12) |
| circ_audit | `python3 -B scripts/circ_audit.py work/pvnp runs/circ_audit.json` | 3600 | 01:21:04 → 01:21:57 (first patch); rerun 01:40:30 → 01:41:49 (final patch) | 0 / 0 | 52.9 / 79.0 | solver-deterministic | Matches every circ value quoted in the doc; both runs identical |
| circ_fixed timeout test | inline script, `runs/circ_fixed_timeout_test.out` | 120 | 01:39 | 0 | ~6 | — | New (patch P2) |
| ed_extra_checks | `python3 -B scripts/ed_gate2_extra_checks.py work/ed_extra 8` | 3000 | 01:19:05 → 01:22:42 | 0 | 216.1 | `Random(20261231)` | New checks (§2.4) |
| ed_local_fixed | `python3 -B ed_local_fixed.py` (patch P5) | 1200 | 01:26:28 → 01:27:33 | 0 | 65.4 | as original | New m = 64 test passes 400/400 |
| circ_unsat_certify | `python3 -B scripts/circ_unsat_certify.py work/pvnp runs/circ_unsat_certify.json 3000000` | 3600 | 01:21:57 → 01:54:10 | 0 | 1933.0 | solver-deterministic | New (§2.6.1 a) |
| circ_certify_sym4 | `python3 -B scripts/circ_certify_sym4.py work/pvnp runs/circ_audit.json runs/circ_certify_sym4.json` | 3600 | 01:32:55 → 01:50:34 | 0 | 1059.9 | solver-deterministic | New (§2.6.1 b) |
| circ_certify_smaller_sizes | `python3 -B scripts/circ_certify_smaller_sizes.py work/pvnp runs/circ_audit.json runs/circ_certify_smaller_sizes.json` (run from `scripts/`) | 3000 | 01:59:58 → 02:00:50 | 0 | 52.2 | solver-deterministic | New (§2.6.1 c), end of the first run |
| circ_certify_smaller_sizes_recheck | same, output `runs/circ_certify_smaller_sizes_recheck.json` | 3000 | 05:28:18 → 05:29:14 | 0 | 56.4 | solver-deterministic | Verification pass: 136 of 136 certified again; every entry identical in clauses, answer and proof length |
| rerun comparison | `python3 -B verify/diff_reruns.py` | none | 05:29 (first at 01:59) | 0 | < 1 | — | Verification pass: output identical to the first comparison (`verify/diff_reruns_recheck.out`) |
| checker soundness and cross-solver | `python3 -B verify/checker_soundness.py`; `python3 -B verify/checker_soundness_1c.py` | none / 900 | 05:17:39 → about 05:18:30; 05:19:46 → 05:19:51 | 0 / 0 | about 50 / 5 | `Random(20261230)`, `Random(7)` | New (§2.6.1 d), verification pass |
| Lean recompiles and mutants | `verify/lean_reverify.sh` | none | 05:17:00 → 05:19:21 | 0 | about 141 | — | 05, verification pass |

Raw outputs: `runs/<name>.out`; metadata: `runs/<name>.meta`.

## 2. Script-by-script audit

### 2.1 `e1_pigeonhole.py` (Route 1, pigeonhole formulas)

**Code reading.** `php(n)` builds n + 1 "pigeon in some hole" clauses and n·C(n+1, 2) "no two pigeons share a hole" clauses. The printed clause counts match this formula: 81 at n = 5 and 738 at n = 11. The stopping rule is "break if budget hit or more than 240 s". A final summary line of conflict ratios is printed only if the script ends normally.

**Rerun.** All 13 completed rows reproduce Round 1 exactly, in both result (UNSAT) and conflict count. Examples: MiniSat 201 → 10,712,415 for n = 5 → 10, then a 30,000,000-conflict budget hit at n = 11; Glucose 157 → 1,025,658 for n = 5 → 10.

**Finding E1-F1: the hand-written line.**

- Round 1 line: `glucose4 11 (not run: stopped after n=10 to save time; …)`.
- The script cannot print this. Glucose at n = 10 took 133 s in Round 1 (148 s here), under the 240 s stop, so the script goes on to n = 11.
- This chat's Round 1 command history shows the run was stopped with `pkill -f e1_pigeonhole.py` while Glucose n = 11 was running. The line was then appended with `echo … >> e1_output.txt`.
- So "not run" is **inaccurate**: the run was started and killed before finishing. The Gate 2 rerun ended the same way (exit 124 at the 900 s cap).
- At the observed rate (~7,000 conflicts/s), finishing Glucose n = 11 would take roughly an hour. The script's summary line never printed in either run.
- Status: the data are **EXPERIMENTALLY TESTED** (exactly reproduced); the line is **INCORRECT as written**. See errata E-1 in `patches/round1_results_ERRATA.md`.

**Finding E1-F2: the attempt log's derived numbers.** "About 9× per extra hole" is the geometric mean (10,712,415/201)^(1/5) = 8.81. "21× from 9 to 10" is 10,712,415/510,308 = 20.99. Both are correct.

**Scope.** The data show one solver family slowing down on one formula family. The general statement for all resolution-based solvers rests on Haken (1985) plus the CDCL-to-resolution simulation (R1-1, R1-3; see 06), not on these runs.

### 2.2 `e2_xorsat.py` (Route 2, clustered XOR-SAT)

**Code reading.**

- *Gaussian elimination* runs over GF(2) with integer bitmasks. It tests consistency, sets free variables to 0, and every returned solution is re-checked by `check()`.
- *Instance generator:* m = round(αn) equations on 3 distinct variables each. Equations may repeat, which is standard for the random model. The right-hand sides come from a hidden assignment.
- *Local search:* `walksat_xor` picks a random unsatisfied equation. With probability 0.5 it flips a random variable from it; otherwise it flips the variable with the lowest (break − make) score.

**Planted versus random geometry (PROVED here, one line).** For a consistent linear system, the solution set is a translate of the kernel of the coefficient matrix. The right-hand side only shifts it, so distances, cluster structure and frozen variables are the same as for the homogeneous random system. The planted instances therefore have exactly the geometry of random 3-XORSAT at α = 0.9. That α lies between the clustering threshold 0.818469 and the satisfiability threshold ≈ 0.9179 (sources in 06).

**Rerun.** Identical:

- Gaussian elimination solved all instances up to n = 16,000. Timings: 77.5 s in Round 1 and 68.3 s here.
- Local search solved 10/10 at n = 25, 50 and 100, and 0/10 at n = 200 and 400.
- CDCL needed at most a 118-conflict median up to n = 160.

**Finding E2-F1: local search is one heuristic.** The local-search result covers one algorithm, at noise 0.5 and a budget of 2,000n flips. It shows that this local search fails, not that local search fails in general. Status: EXPERIMENTALLY TESTED.

**Finding E2-F2: the attempt log's CDCL sentence is too broad.**

- AL p. 3 says CDCL "also blows up on satisfiable systems of XOR equations".
- On the random α = 0.9 instances (part C), CDCL was easy at the sizes tested: median conflicts never exceeded 118 up to n = 160.
- A plausible reason, not tested here: removing variables that appear in only one equation leaves a "core". For random 3-XORSAT that core is non-empty above α ≈ 0.818, the same threshold as clustering (S18 in 06). At α = 0.9 it is only part of the instance, so n ≤ 160 means a small core. Whether CDCL blows up on larger random instances was **not tested**.
- The blow-up was observed only on the **3-regular** instances of §2.3, which are all core.
- The sentence should name the 3-regular family. Status: **INCOMPLETE as written**.

### 2.3 `e2b_regular_xorsat.py` and `e2b_extend.py` (Route 1, XOR systems versus CDCL)

**Code reading.** The configuration model gives every variable exactly 3 occurrences, with m = n equations. Equations with a repeated variable are rejected. Two identical equations are possible but rare. Gaussian elimination solves every instance, and an `assert` re-checks each solution.

**Rerun.** Identical for n = 30 through n = 225 (median conflicts 17 → 745,686).

**Finding E2b-F1: the stop at n = 225.**

- The script's loop includes n = 240 and stops early only when the median time exceeds 60 s. At n = 225 the median was about 9.4 s, so n = 240 should have run.
- This chat's Round 1 command history shows `pkill -f e2b_extend.py` was issued while n = 240 was running, to save time. Nothing in `round1_results.txt` says so.
- **Gate 2 rerun:** n = 240 finishes with 5 of 5 solved, median 3,816,696 conflicts and median 63.98 s. Gaussian elimination takes at most 0.0040 s.
- The 60 s rule would have fired after this row, but 240 is the last value anyway. The complete output therefore has 6 rows in the second table. See errata E-2.
- The table header appears twice because two scripts' outputs were concatenated. This is harmless.

**Interpretation.** Medians over 5 instances are noisy: 583,803 at n = 180 but 219,097 at n = 195. From n = 30 to 240 the median grows by a factor of about 2.2 × 10⁵, roughly ×2.4 per 15 extra variables. That looks exponential but proves nothing.

Urquhart (1987) and Ben-Sasson–Wigderson (2001) cover **unsatisfiable** XOR systems on expanders. These satisfiable planted instances are outside those theorems. Status: EXPERIMENTALLY TESTED only.

### 2.4 `ed_local.py` (Result B)

**Rerun.** Output identical to Round 1, byte for byte.

**Finding ED-F1: the fan-in clamp versus Proposition B.**

- `ed_circuit_size` uses `base = 1 << max(tau, 3)` and fan-in `k = max(base*l, 2*l)`. So for τ ≤ 2 the actual fan-in is 8ℓ, not 2^τ·ℓ. At τ = 3 the two agree.
- Proposition B assumes τ ≥ 4, so **the proposition is unaffected**.
- Table [4] is affected: it clamps τ with `max(3, ·)`. Recomputed row by row (`runs/ed_extra_checks.out`, block [X3]), **9 of its 20 rows miss their stated fan-in target, and 10 of 20 lie outside Proposition B (τ = 3)**. Example: e = 20 with target n^(1/4) ≈ 80.5 actually has fan-in 320.
- Every "2^√(log n)" row misses its target, and every "n^(1/8)" row does too.
- The attempt log's headline example (n ≈ 10¹⁴, fan-in n^(1/4), about 4,000n gates) is the row e = 40, τ = 5, fan-in 2,560 ≤ 3,062.5. It is inside Proposition B, so **that example stands**.
- Patch P5 makes the table print "meets target" and "in Prop. B" columns.

**Finding ED-F2: the m = 64, ℓ = 4 test is vacuous.**

- 2⁴ = 16 < 64 keys, so every input has a collision. All 400 test inputs are "with a collision" and ED ≡ 0; a constant-0 circuit would pass.
- Two other cases (m = 16, ℓ = 4 and m = 32, ℓ = 5) have 2^ℓ = m. Their distinct inputs are therefore permutations of the whole key space, a narrow special case.
- Only m = 16, ℓ = 6 tests generic distinct inputs.
- **None of the four gate-level circuits is inside Proposition B** (their τ values are 0, 0, 3, 3).

**Gate 2 check X2 (new): gate-level circuits inside Proposition B.** Three circuits were built and compared with brute-force ED. In each, 2^ℓ ≥ 4m, so generic distinct inputs exist. Input classes: random distinct, one forced duplicate, near-miss (distinct keys, one pair differing in a single bit), duplicate in adjacent positions, and duplicate far apart.

| m | ℓ | τ | n | Gates (= formula) | Max fan-in (= 2^τ·ℓ) | Bound n·4^D + 2m | Inputs | Agree |
|---|---|---|---|---|---|---|---|---|
| 32 | 8 | 4 | 256 | 1,056 | 128 | 1,088 | 250 (50 per class) | 250/250 |
| 64 | 8 | 4 | 512 | 7,488 | 128 | 8,320 | 100 (20 per class) | 100/100 |
| 64 | 9 | 5 | 576 | 2,368 | 288 | 2,432 | 100 (20 per class) | 100/100 |

**Gate 2 check X1 (new): exhaustive verification of the sorting network.**

- *Method.* `ed_local.build(e, e−1)` gives one columnsort level whose column sorts are exact base sorters; it uses the script's own operation lists. After round 1, a 0-1 input is fully described by the number of ones in each column. So enumerating all (r+1)^s count vectors covers all 2^(2^e) 0-1 inputs.
- *Result.* No violations for e = 4, 5, 6, 7, 8. For e = 8 that is 17,850,625 count vectors, covering all 2^256 0-1 inputs, in 198.6 s.
- *Consequence.* By the 0-1 principle (used in CLRS Problem 8-7; see 06) the single level sorts every input. By induction on size, since each recursive column sort is a smaller correct instance, **`ed_local.build(e, τ)` sorts correctly for every m = 2^e ≤ 256 and every τ**.
- This is a computer-assisted proof that does not use the columnsort theorem. For m > 256, correctness rests on that theorem. The chosen shapes satisfy CLRS Problem 8-7's conditions (r even, s | r, r ≥ 2s²; 03 rev 3, B.5).
- *Citation trail, corrected in the verification pass.* The CLRS page opened states the conditions, the eight steps and the 0-1 sorting lemma, and asks the reader to prove correctness; its solution is removed there. Leighton's 1985 paper is located, but its abstract does not mention columnsort. The attribution of columnsort to that paper is therefore from memory, not read.

**Finding ED-F3: the size-bound check used ℓ = 1.** Check [5] verifies the closed-form bound only for ℓ = 1. That is enough for every ℓ: the sorting part scales exactly with ℓ (gates = ℓW), W ≤ 2^e·4R^γ was checked directly in Gate 1 (ratio ≤ 0.983), and the remaining (m − 1) + AND-tree gates are ≤ 2m for every ℓ.

**Status.** Script outputs: EXPERIMENTALLY TESTED (reproduced). Sorting network: PROVED for m ≤ 256 (exhaustive check plus the 0-1 principle); above that, conditional on the columnsort theorem (a textbook result, CLRS 8-7; original proof not read).

### 2.5 `grid.py` (T2 project)

**Rerun.** `grid.py 20` reports verified = True for all n = 2…20, giving 21 gates at n = 9 (3 rows) and 29 at n = 12 (3 rows).

**Structural identity.** The best n = 9 circuit is identical, gate by gate (operation and inputs, in order), to `t2Circuit9` in `PvNP.lean`. Its output is the last gate (`runs/grid_vs_lean.txt`).

**Finding G-F1 (CODE-12): the √n column is wrong far more widely than Gate 1 said.**

- The printed column `2n+4sqrt(n)-9` uses √n rather than ⌈√n⌉. It falls below the built size at **15 of the 18 values n = 3…20 that the theorem covers**: every n except the perfect squares 4, 9 and 16. It is also below at n = 2, which the theorem does not cover. Gate 1 reported only n = 5.
- The true bound 2n + 4⌈√n⌉ − 9 holds for every 3 ≤ n ≤ 20 (checked). The theorem is fine; only the label is wrong. Patch P3.

**Finding G-F2 (new): an unused gate at n = 2.** For n = 2 the reported size is 2, but one OR gate is unused, so C(T2_2) = 1. The reported number is still an upper bound. No other n ≤ 20 has unused gates.

### 2.6 `circ.py` (T2 project: exact sizes by SAT)

**Encoding, read clause by clause.**

- Normalisation: g(0,0) = 0, with an optional final output negation. This is standard; the argument is in CODE-01.
- Non-degeneracy: the three clauses exclude exactly constant 0, the projection x_j and the projection x_k, leaving AND, OR, XOR, a∧¬b and ¬a∧b. **CODE-02 PROVED by reading.**
- Exactly one input pair per gate via `CardEnc.equals` (sequential counter); auxiliary variables are numbered after all main variables, so there are no collisions. **CODE-03 PROVED.**
- Value clauses: each gate equals its operation applied to its two inputs.
- Every gate except the last has a reader (CODE-04).
- Ordering rule (CODE-05), the symmetric first gate (CODE-06), and an output constraint per truth-table row.

**CODE-05: soundness of the ordering rule.**

1. *The non-strict rule is sound* (proof): forbid pair(i+1) < pair(i) when gate i+1 does not read gate i.
   - Take a minimum circuit and, among its topological orders, the one whose sequence of input pairs is lexicographically smallest.
   - Swapping two adjacent independent gates leaves both their pairs unchanged; only later references are renamed.
   - So if pair(i) > pair(i+1), the swap gives a lexicographically smaller sequence, a contradiction.
   - The rule's own clause (`if g in q: continue`) exempts any pair where gate i+1 reads gate i.
   - The output gate is the unique sink of a minimum circuit, so it is last in every order.
2. *Combined with CODE-06:* first relabel the inputs so that some gate reading two inputs reads (x0, x1), then take the lexicographically smallest order. Its first pair is (0, 1), the smallest pair possible. So both rules hold at once. **Sound.**
3. *The strict rule as coded (`q <= p`) is unsound.* Forced-circuit test ([D1] in `runs/circ_audit.out`): A = x0∨x1, B = x0∧x1, D = A∧x2, out = B∨D, which computes T2_3, was fixed by unit clauses into the encoding.

| Topological order | Input pairs | Original (`q <= p`) | Fixed (`q < p`) | No rule |
|---|---|---|---|---|
| A, B, D, out | (0,1) (0,1) (2,3) (4,5) | excluded | allowed | allowed |
| A, D, B, out | (0,1) (2,3) (0,1) (4,5) | excluded | excluded | allowed |
| B, A, D, out | (0,1) (0,1) (2,4) (3,5) | excluded | allowed | allowed |

The original encoding excludes a valid optimal circuit in all three of its orders. An UNSAT answer under the original encoding therefore proves nothing on its own.

**Effect on results: none of the reported values changes.**

| Function | Original | Fixed | No rule | Symmetric flag on/off identical |
|---|---|---|---|---|
| T2_2 | 1 | 1 | 1 | yes |
| T2_3 = MAJ_3 | 4 | 4 | 4 | yes |
| T2_4 | 7 | 7 | 7 | yes |
| XOR_2 / XOR_3 / XOR_4 | 1 / 2 / 3 | 1 / 2 / 3 | 1 / 2 / 3 | yes |
| All 32 symmetric 4-input functions | max 7 | max 7 | max 7 | identical lists (symmetric = on only) |

The 32 values, keyed by output on input weights 0..4 (value vector `v0v1v2v3v4`), are in `runs/circ_audit.out`:

- size 0: the constants 00000 and 11111;
- size 3: OR, NOR, AND, NAND, XOR and XNOR (6 functions);
- size 5: 01110 and 10001;
- size 6: 10 functions;
- size 7: 12 functions, including T2_4 = 00111 and "exactly one" = 01000.

`sym4.json` was not supplied, so it could not be compared. Its stated maximum of 7 agrees.

**CODE-08: `timeout` is unused.** Confirmed: the parameter is accepted and never read. Patch P2 implements it with a child process killed at the limit; PySAT's CaDiCaL backend cannot be interrupted. It returns `'UNKNOWN'`, which `size()` reports separately from UNSAT. Any 28-minute limit in Round 1 must have been imposed outside the script; `run_bg.py` and its logs were not supplied (P2-18 and P2-19 stay UNVERIFIED).

**The four levels of evidence, claim by claim.** "Independently evaluated" means the circuit was re-evaluated by a bitmask evaluator in `circ_audit.py`, separate from `circ.eval_circuit`. "Sound encoding" means the fixed or rule-free encoding. "Certified" means a CaDiCaL 1.5.3 DRAT proof accepted by `rup_check.py`. Level 3 needs UNSAT at **every** smaller size, because the encoding asks for exactly s gates with no dead gates.

| Claim | 1. Circuit found by SAT | 2. Independently evaluated | 3. UNSAT at every smaller size, sound encoding | 4. Proven minimum |
|---|---|---|---|---|
| C(T2_2) = 1 | yes | yes | trivial (a non-literal needs ≥ 1 gate) | **yes** |
| C(T2_3) = 4 (= MAJ_3) | yes | yes | yes: s = 1, 2, 3 under all three sound settings | **yes**, all certified |
| C(T2_4) = 7 | yes | yes | yes: s = 1…6 under all three sound settings | **yes**, all certified (largest proof 454,298 lines, rule-free encoding at s = 6) |
| C(XOR_n) = n − 1, n ≤ 4 | yes | yes | yes | **yes**: lower bound by argument (a circuit depending on n inputs needs n − 1 fan-in-2 gates); XOR_4 at s = 1, 2 also certified |
| 32 symmetric 4-input sizes | yes | yes (30 non-constant) | yes: every s < size, fixed encoding, symmetry flag on | **yes** for all 30 non-constant functions, all certified; the 2 constants have size 0 |

"Proven minimum" also depends on two things outside the solver: the soundness argument above (CODE-01…06), and the checker being correct. Part (d) below tests the checker. `drat-trim` should still re-check the proofs when it can be run. The proofs are held in memory and not written to disk (the largest has 454,298 lines), but they can be regenerated: rerunning (c) reproduced all 136 proofs with identical lengths. The original `circ.py` encoding is not certified anywhere, because its ordering rule is unsound.

#### 2.6.1 Certification runs

Generated from the run outputs by `scripts/fill_cert_table_v2.py`; no number below is typed by hand.

**(a) One size below the minimum, named functions** (`runs/circ_unsat_certify.out`; all three sound settings):

| Claim checked | Encoding | Symmetry flag | Clauses | Solver | Proof lines | Checker verdict | Check time (s) |
|---|---|---|---|---|---|---|---|
| T2_3 (= MAJ_3) needs > 3 gates | circ_fixed | on | 520 | UNSAT | 90 | accepted | 0.0 |
| T2_3 (= MAJ_3) needs > 3 gates | circ_fixed | off | 519 | UNSAT | 177 | accepted | 0.0 |
| T2_3 (= MAJ_3) needs > 3 gates | circ_norule | off | 501 | UNSAT | 166 | accepted | 0.0 |
| XOR_4 needs > 2 gates | circ_fixed | on | 641 | UNSAT | 72 | accepted | 0.0 |
| XOR_4 needs > 2 gates | circ_fixed | off | 640 | UNSAT | 25 | accepted | 0.0 |
| XOR_4 needs > 2 gates | circ_norule | off | 625 | UNSAT | 25 | accepted | 0.0 |
| T2_4 needs > 6 gates | circ_fixed | on | 7,731 | UNSAT | 65,601 | accepted | 33.8 |
| T2_4 needs > 6 gates | circ_fixed | off | 7,730 | UNSAT | 297,040 | accepted | 516.4 |
| T2_4 needs > 6 gates | circ_norule | off | 6,977 | UNSAT | 454,298 | accepted | 1370.1 |

**(b) One size below the minimum, all 32 symmetric 4-input functions** (`runs/circ_certify_sym4.out`; fixed encoding, symmetry flag on): 30 UNSAT answers, 30 accepted by the checker, 0 rejected; the 2 constant functions need no certificate (size 0). Largest proof 126,578 lines; total check time 1046 s.

**(c) Every smaller size** (`runs/circ_certify_smaller_sizes.out`, added at the end of the first run; repeated in this pass as `runs/circ_certify_smaller_sizes_recheck.out`, with identical results). The encoding asks for *exactly* s gates with no dead gates, so UNSAT at size − 1 alone does not rule out a smaller circuit. Named functions: T2_3 at s = 1…2 under all three sound settings; T2_4 at s = 1…5 under all three sound settings; XOR_4 at s = 1 under all three sound settings (24 UNSAT answers). Symmetric functions: 112 UNSAT answers, covering s = 1…size − 2 for all 30 functions of size ≥ 3. All 136 accepted; largest proof 33,473 lines; total check time 50 s.

**(d) Checks on the checker** (`verify/checker_soundness.out`):
- *Cross-solver:* all 175 certified CNFs were rebuilt (identical clause counts) and re-solved by MiniSat 2.2 and Glucose 4. Both said UNSAT on 175; disagreements: 0. This does not use `rup_check.py` at all.
- *Soundness, random formulas:* a proof of an unsatisfiable formula G was replayed on a satisfiable sub-formula F. A sound checker must reject. Accepted on F: 0 of 300 (small instances) and 0 of 150 (non-trivial instances, median 286 lemmas, max 1300).
- *Soundness, real encodings:* clauses were deleted from the T2_3 and T2_4 CNFs until they became satisfiable, and the original proofs replayed: rejected on 16/16 (T2_3 s=3), 4/4 (T2_4 s=4), 14/14 (T2_4 s=5).

### 2.7 `run_bg.py` and `sym4.json`

Not supplied, so they could not be read or compared.

- The doc's SAT runs at n = 5–7 (28-minute limits) were not repeated. That would take at least 84 minutes of solver time and still give no answer without stronger symmetry breaking. P2-18 and P2-19 stay UNVERIFIED.
- P2-17 ("the smallest n with C(T2_n) < 3n − 5 lies in 5…9") no longer depends on these runs. C(T2_2) = 1, C(T2_3) = 4 and C(T2_4) = 7 are now proven minimum, so 3n − 5 is attained for n = 2, 3, 4, and n = 9 gives 21 < 22. P2-17 is therefore **PROVED** (§4).

## 3. Patches and errata (originals untouched)

Each item uses the five-point format: (1) what is wrong, (2) where, (3) the fix, (4) evidence the fix is right and its effect on results, (5) what it does not change.

| ID | File (diff) | (1) Problem | (2) Location | (3) Fix | (4) Evidence and effect | (5) Not changed |
|---|---|---|---|---|---|---|
| P1 | `circ.py` → `circ_fixed.py` (`patches/circ.py.patch`) | Strict ordering rule excludes valid optimal circuits (CODE-05) | `find_circuit`, symmetry breaking 1 | `if q <= p` → `if q < p` | Soundness proof (§2.6); forced-circuit test; all 39 sizes unchanged | Encoding otherwise identical |
| P2 | same file and diff | `timeout` accepted but ignored (CODE-08) | `find_circuit` signature and solve call | When `timeout` is set, the solve runs in a forked child process that is killed at the limit; returns `'UNKNOWN'`; `size()` returns `(None, 'UNKNOWN')`. **A first attempt with `interrupt()` failed:** PySAT's CaDiCaL 1.5.3 backend raises `NotImplementedError` ("Limited solve is currently unsupported by CaDiCaL"), so that version silently ran without a limit. Caught by testing; replaced. | `runs/circ_fixed_timeout_test.out`: T2_5 with s = 9 and timeout 5 s → `'UNKNOWN'` after 5.1 s; T2_3, s = 4 → correct circuit; T2_3, s = 3 → `None` (UNSAT). The circ audit rerun with the final patch matches the first run. | Default `timeout=None` keeps the original single-process path |
| P3 | `grid.py` → `grid_fixed.py` (`patches/grid.py.patch`) | Printed comparison column uses √n (CODE-12) | `__main__` print | Prints 2n + 4⌈√n⌉ − 9 | Bound holds for all 3 ≤ n ≤ 20 | Circuits and sizes unchanged |
| P5 | `ed_local.py` → `ed_local_fixed.py` (`patches/ed_local.py.patch`) | Vacuous m = 64, ℓ = 4 test; table rows silently miss their fan-in targets | `main()` blocks [3] and [4] | Test (6, 4, 3) → (6, 8, 4) with `assert 2^l >= m`; table gains "meets target" and "in Prop. B" columns | Rerun: m = 64 circuit now 400/400 with 200 distinct inputs; 10 table rows flagged | Construction, formulas and Proposition B unchanged |
| E-1 | `round1_results.txt` (errata note, not an edit) | Hand-written "not run" line | Glucose n = 11 line (line 57) | Read as: "glucose4 11: started; killed by hand before completion (Round 1); unfinished at a 900 s cap in Gate 2" | Command history and rerun | All numbers |
| E-2 | `round1_results.txt` (errata note) | e2b_extend table silently truncated | After n = 225 | Add the n = 240 row from the Gate 2 rerun and a note that Round 1 killed the run | Rerun exit 0 | All other rows |
| E-3 | Attempt log p. 3 (errata note) | CDCL blow-up attributed to "satisfiable systems of XOR equations" in general | Route 1, "The wall belongs to the method" | Say "satisfiable 3-regular XOR systems"; note that random α = 0.9 XOR instances are easy for CDCL | e2_xorsat part C (median conflicts ≤ 118 up to n = 160) | — |
| E-4, E-5 | `round1_results.txt`, ed_local blocks [3] and [4] (errata notes) | Vacuous m = 64, ℓ = 4 test; unflagged table rows | As P5 | As P5, as a reading note | As P5 | Proposition B |
| E-6 | Attempt log p. 10 (errata note) | "Four #guard tests"; the file has five | Result B, step 3 | Five tests: four W values plus `D 3 8 = 4` | `PvsNP_Round1.lean` lines 267–271 | — |
| E-7, E-8, E-9 | `round1_results.txt` lines 100, 107, 114 (errata notes) | Repeated header; typed section label; typed "no errors" line | As listed | Read as assembly text, not program output | Assembly command in this chat's record; Gate 2 recompiles exit 0 | — |

The errata notes, with the exact Round 1 commands, are collected in `patches/round1_results_ERRATA.md`. The Lean header rewording (calling `rr_core` the Razborov–Rudich core) is Lean patch L1a in 05.

## 4. Status changes proposed for the claim register (apply as rev 3)

| Claim | Gate 1 status | Gate 2 status |
|---|---|---|
| EXP-R1a, EXP-R1b (pigeonhole data) | UNVERIFIED | **EXPERIMENTALLY TESTED** (exact reproduction); the Glucose n = 11 line is **INCORRECT** (errata E-1) |
| EXP-R2a, R2b, R2c (XOR-SAT) | UNVERIFIED | **EXPERIMENTALLY TESTED** (exact reproduction) |
| EXP-R1c (3-regular XOR versus CDCL) | UNVERIFIED | **EXPERIMENTALLY TESTED**; complete through n = 240 |
| R1-5 (blow-up on satisfiable XOR) | UNVERIFIED | EXPERIMENTALLY TESTED for 3-regular instances only; **INCOMPLETE** wording (E-3) |
| EXP-B1–B5 | UNVERIFIED | **EXPERIMENTALLY TESTED** (reproduced); EXP-B3 has one vacuous case (ED-F2) |
| EXP-B6 (large-n table) | UNVERIFIED | **INCORRECT as labelled** for 9 of 20 rows (fan-in target missed); 10 rows outside Proposition B |
| B-07 (columnsort correctness) | KNOWN, citation UNVERIFIED | **PROVED for m ≤ 256** (exhaustive check plus 0-1 principle). Above 256, KNOWN RESULT as a textbook theorem (CLRS 8-7 opened: statement and lemma, no proof shown); Leighton 1985 located, its abstract does not mention columnsort |
| B-01 (Proposition B) | PROVED, conditional on Leighton | **PROVED unconditionally for m ≤ 256**; conditional on the columnsort theorem for larger m |
| CODE-02, CODE-03 | UNVERIFIED | **PROVED** (encoding read) |
| CODE-05 | INCORRECT | **INCORRECT**, confirmed by forced-circuit test; impact on reported values: none |
| CODE-07 | EXPERIMENTALLY TESTED | **EXPERIMENTALLY TESTED** with an evaluator separate from circ's own |
| CODE-08 | INCORRECT | **INCORRECT**, confirmed; patch P2 |
| CODE-10 | EXPERIMENTALLY TESTED | unchanged; plus the structural identity with Lean's `t2Circuit9` |
| CODE-11 (sym4 values) | EXPERIMENTALLY TESTED | values regenerated under three encodings and all 30 non-constant sizes **proven minimum** (§2.6.1); the file itself was **not supplied**, so it is still not compared |
| P2-06 ("maximum over the 32 symmetric 4-input functions is 7") | EXPERIMENTALLY TESTED | **PROVED** (all 32 values proven minimum; maximum 7, attained by 12 functions) |
| P2-17 ("smallest n with C(T2_n) < 3n − 5 lies in 5…9") | EXPERIMENTALLY TESTED | **PROVED** (§2.7) |
| CODE-12 | INCORRECT (n = 5) | **INCORRECT at 15 of the 18 covered n (3…20)**, and also at n = 2; patch P3 |
| P2-02, P2-03, P2-05 (C(T2_3), C(T2_4), C(MAJ_3)) | EXPERIMENTALLY TESTED | **PROVED**: an explicit circuit, plus certified UNSAT at every smaller size under three sound encodings; checker caveat and cross-checks in §2.6.1 d |
| New G-F2 | — | grid.py n = 2 output contains an unused gate (harmless) |
