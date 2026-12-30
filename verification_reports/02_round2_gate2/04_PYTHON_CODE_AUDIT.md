# 04 — Python code audit (Gate 2)

Prepared 2026-12-30, 01:00–01:45 UTC. **Originals were not modified.** All runs used byte-identical copies in a scratch folder (hashes in `results/round1_reruns/src_hashes.txt`, matching manifest rev 2). Corrections are separate patch files in `patches/`.

## 0. Execution conditions

| Item | Value |
|---|---|
| Machine | Linux x86_64 cloud container, 4 vCPU, 15 GB RAM (Round 1's hardware was not recorded) |
| Python | 3.13.18 |
| SAT library | python-sat (pysat) 1.9.dev28: MiniSat 2.2, Glucose 4, CaDiCaL 1.5.3 as bundled (Round 1's pysat version was not recorded) |
| DRAT checker | drat-trim, built from `marijnheule/drat-trim` master (source sha256 d834b649…, "Last edit: April 21, 2024") with `gcc -O2` |
| Runner | `timeout <limit> python3 -u <script>.py` with `PYTHONDONTWRITEBYTECODE=1`, from a scratch copy; wall time and exit status in `results/round1_reruns/*.meta` |
| Seeds | fixed in the scripts: e2 `Random(20261230)`, e2b `Random(7)`, e2b_extend `Random(11)`, ed_local `random.seed(20261230)`; e1, grid, circ are deterministic |

Timings below are this machine's and are not comparable to Round 1's. All **non-timing** numbers are compared exactly.

## 1. Summary table

| Script | Ran? | Exit | Matches `round1_results.txt` / Round 1 files? | Main findings |
|---|---|---|---|---|
| `ed_local.py` | yes, 44 s | 0 | **All 37 output lines identical** | m = 64, ℓ = 4 test is trivial; 9 table rows break their fan-in target; τ ≤ 3 clamp |
| `e1_pigeonhole.py` | yes, 1,349 s | 0 | All conflict counts identical where both exist | "glucose4 11 not run" is not script output; the script really reaches n = 11 (UNSAT, 4,633,183 conflicts); 2 summary lines missing from Round 1 |
| `e2_xorsat.py` | yes, 89 s | 0 | All non-timing numbers identical | Planted instances verified; conclusions are restricted |
| `e2b_regular_xorsat.py` | yes, 3 s | 0 | All non-timing numbers identical | 3-regular, 1–4 solutions per instance |
| `e2b_extend.py` | yes, 573 s | 0 | n = 165…225 identical; **this run also produced n = 240**, which the Round 1 file lacks | Round 1 output was truncated |
| `grid.py` | yes (`python3 grid.py 30`), 13 s | 0 | Sizes match the Round 1 Doc for n ≤ 20 | Proof of correctness in §6; label bug CODE-12; dead gates when rows = 1 |
| `circ.py` | yes, as a library, 3 variants | 0 | All Round 1 values reproduced (XOR, MAJ₃, T2₂₋₄, 3-input histogram, `sym4.json`) | `q <= p` rule unsound but harmless here; 500 UNSAT answers DRAT-certified under the fixed encoding |
| `run_bg.py` | yes, n = 4, s = 6 and 7 | 0 | — | Thin wrapper; inherits the strict rule |

## 2. `ed_local.py` (Result B)

**What it builds.** A recursive columnsort network on 2^e slots (`sort_network`), with s = 2^⌊(e−1)/3⌋ columns and r = 2^e/s rows. It recurses until a block has ≤ 2^max(τ,3) keys, which becomes one "base sorter". Each base sorter on q keys of ℓ bits becomes q·ℓ oracle gates, one per output bit, each reading all q·ℓ input bits. After sorting there are m − 1 "neighbours differ" gates (fan-in 2ℓ) and an AND tree with fan-in k.

**Checked by reading the code against Leighton's steps.** Steps 1–8 match the columnsort description in Chaudhry–Hamon–Cormen (Dartmouth TR2003-445, opened; it cites Leighton, IEEE Trans. Computers C-34(4):344–354, 1985). Step 2 (`w[(p % s)*r + p//s] = v[p]`) is "pick up column-major, lay down row-major". Step 4 is its inverse. Steps 6–8 sort the half column `v[0:h]`, the s − 1 shifted windows and the last half column. That is the shift by r/2 with ±∞ padding, implemented without padding keys. The code asserts `r % s == 0 and r >= 2(s-1)^2` at every level. The Lean lemma `shape` shows the stronger r ≥ 2s² also holds.

**0-1 principle check [1].** The 0-1 principle applies here: the network is a fixed sequence of "sort this subset of slots" operations, so it is a comparator network. The exhaustive test covers only (r, s) = (8, 2), one level with ideal base sorters. Larger sizes get random tests [2] (300 or 60 random-key inputs plus the same number of 0-1 inputs, per setting), which are evidence, not proof. Correctness for all sizes rests on **Leighton's theorem** (KNOWN RESULT; the primary paper was located, not read).

**Work recurrence.** `W` counts exactly the keys passing through base sorters. Test [2] asserts `sum(len(op)) == W(e,tau)` for 9 settings. The Lean definition `W τ e` is the same recurrence with the arguments swapped. The five `#guard` values agree with the Python values.

**Gate count.** `ed_circuit_size` = ℓ·W + (m − 1) + ⌈(m − 2)/(k − 1)⌉. Test [3] asserts the built circuit has exactly this many gates. Proposition B's bound n·4^D + 2m follows from W ≤ 2^e·4^D (Lean `W_le`), plus (m − 1) + AND-tree ≤ 2m.

**Item A: the τ ≤ 3 fan-in clamp.** `base = 1 << max(tau, BASE_MIN_EXP)` with `BASE_MIN_EXP = 3`. So for every τ ≤ 3 the sorter fan-in is **8ℓ, not 2^τ·ℓ** (checked: τ = 0…3 all give 40 at ℓ = 5; τ = 4 gives 80). Proposition B is stated only for τ ≥ 4, and its bound has (τ − 3) in a denominator. The clamp is therefore not a contradiction, but:
- **9 of the 20 rows of table [4] exceed their own fan-in target** by factors of 2.9 to 35.7. All 9 have τ = 3, so they lie outside Proposition B. One more τ = 3 row (e = 30, n^(1/4)) meets its target but is still outside Proposition B. Full list: `results/g2_misc_checks.out` (b).
- The rows that meet their targets with τ ≥ 4 are n^(1/2) (all e), n^(1/4) (e = 40, 60) and (log n)² (all e). Only these support Corollaries 1–2 numerically.
- **Effect on claims:** B-01…B-05 (proved by hand) are unaffected. EXP-B6 (the table) is **INCORRECT as labelled** for those 9 rows. The attempt log's figure "n^(1/4) at n ≈ 10^14 gives about 4,000n gates" uses the e = 40 row (τ = 5, fan-in 2,560 ≤ 3,062), which is valid.

**Item B: the m = 64, ℓ = 4 test.** With 4-bit keys there are only 16 values. By pigeonhole every 64-key input has a repeated key, so ED is constantly 0 and the output shows "0 distinct, 400 with a collision". Agreement on those 400 inputs only shows the circuit outputs 0 when ED = 0. It says nothing about distinct inputs at m = 64. **Re-test (separate script):** m = 64 with ℓ = 6 (τ = 3), ℓ = 7 (τ = 3) and ℓ = 7 (τ = 4): gate counts equal the formula (20,321; 23,697; 6,560), and 200/200 inputs agree in each case, 100 distinct and 100 with a collision. Patch P-ED-1 swaps the test to ℓ = 6; the patched script prints 400/400 (200 distinct). **Effect:** EXP-B3 is downgraded from "1,600/1,600" to "1,200 informative + 400 forced". The corrected test passes, so the conclusion stands.

**Item C: bound check [5] used ℓ = 1 only.** Re-checked for ℓ ∈ {e, 2e, 3e} with 5 ≤ e < 60 and 4 ≤ τ < e: the bound holds, max ratio 0.939. The patched script (ℓ ∈ {1, e, 2e}, e < 80) gives max ratio 0.954.

**Model notes.** The "oracle gates" are arbitrary Boolean functions of fan-in ≤ k. This is the model of Proposition B, not a circuit with a fixed oracle language. Depth `D` is the recursion depth, not circuit depth.

## 3. `e1_pigeonhole.py` (Route 1)

- **Encoding.** PHP(n): n+1 pigeons, n holes. The clause count (n+1) + n·C(n+1, 2) matches for n = 1…10. Brute force confirms UNSAT for n ≤ 3. Variables number n(n+1), as printed. ✓
- **Solver configuration.** pysat `minisat22` and `glucose4`, default settings, `conf_budget(30,000,000)`, `solve_limited()`. Conflicts come from `accum_stats()`.
- **Re-run.** All conflict counts are **identical** to Round 1: MiniSat n = 5…10 (201 … 10,712,415), n = 11 budget hit at 30,000,000; Glucose n = 5…10 (157 … 1,025,658).
- **The Glucose n = 11 line.** The script only stops when the budget is hit or a run takes over 240 s. Glucose n = 10 took 133 s in Round 1, so **as written the script goes on to n = 11.** The line "glucose4 11 (not run: stopped after n=10 to save time; …)" has no `print` statement that could produce it. It is a hand-written annotation in what is labelled "raw outputs", recording a manual interruption. In this run the script went on as written: **Glucose n = 11 is UNSAT after 4,633,183 conflicts (842.5 s)**, and the loop then stopped because the run took over 240 s. Total wall time was 1,349 s, exit 0. The script then prints two summary lines that are **also missing from Round 1's "raw outputs"**:
  - `minisat22: conflict ratio per extra hole over the last sizes: 3.39, 13.06, 20.99`
  - `glucose4: … 5.38, 3.97, 4.52`

  So the Round 1 section was not the script's complete output. **Correction:** erratum E-RES-2 (§8). No conclusion depends on the missing lines. Note that Glucose's growth per extra hole (≈ 4–5×) is much smaller than MiniSat's. The attempt log's "≈ 9× per hole" describes MiniSat only.
- **Interpretation.** An UNSAT run of a CDCL solver can be turned into a resolution refutation whose size is polynomial in the number of conflicts and the formula size (the attempt log cites Beame–Kautz–Sabharwal, JAIR 22, 2004; bibliographic record located, paper not read). Haken's theorem then forces exponentially many conflicts **for resolution-based solvers only**. The data are consistent with that (ratio ≈ 21× from n = 9 to 10 for MiniSat). They show nothing about SAT algorithms in general: PHP has short proofs in extended Frege and cutting planes, and counting-based methods refute it in polynomial time. **Status:** EXP-R1a EXPERIMENTALLY TESTED (reproduced); R1-3 PROVED (restricted, given BKS 2004 and Haken 1985).

## 4. `e2_xorsat.py` (Route 2)

- **Generator.** Each equation picks 3 *distinct* variables (`rng.sample`), and the right-hand side comes from a hidden assignment, so every instance is satisfiable. Repeated equations are possible. They are consistent, so harmless. Checked: section A instances n = 1000/2000/4000 have rank 897/1800/3600 and the planted solution satisfies them.
- **Gaussian elimination.** Full elimination with rows as Python integers; it is correct (pivot search, eliminate in all other rows, consistency check on zero rows, back-substitution with free variables = 0). Every output is checked with `check()`.
- **WalkSAT.** Correct flip bookkeeping: a flip toggles every equation containing the variable. The greedy score is (#sat − #unsat) among those equations, and the minimum is taken. Noise 0.5 is fixed and untuned. The budget is 2000·n flips. "0/10 at n = 200" means the **budget ran out**, not that local search cannot solve it.
- **CNF encoding.** Four clauses per equation, each forbidding one wrong assignment. ✓ Section C shows CDCL solves these random instances with ≤ 118 median conflicts.
- **Re-run.** All non-timing numbers identical: the solved flags; flips 293 / 4731 / 50133 / None / None; conflicts 12 … 114.
- **Interpretation limits.** The "clustered" label relies on thresholds for *random* 3-XORSAT (≈ 0.818 clustering, ≈ 0.918 satisfiability). The source paper (MRZ, arXiv cond-mat/0207140) was opened, but its abstract gives no numbers, so the figures are UNVERIFIED. Planted vs random distributions are not identical in general; no argument is given that α = 0.9 planted instances are clustered. The conclusion "solution-space geometry alone does not imply hardness" is a KNOWN observation (XORSAT is the standard example). The experiment illustrates it. It does not prove it.

## 5. `e2b_regular_xorsat.py` and `e2b_extend.py`

- **Degree regularity.** The configuration model with 3 stubs per variable is rejection-sampled until no equation repeats a variable. Checked on all 45 replayed instances: every variable appears in exactly 3 equations, no equation has a repeated variable, there are no duplicate equations, the system is consistent, and Gauss solves it. Each instance has **1 to 4 solutions** (n − rank ∈ {0, 1, 2}). Satisfiable but nearly unique, which matters for interpretation.
- **Re-run.** `e2b_regular_xorsat.py`: all conflict medians identical (17 … 66,633). `e2b_extend.py`: identical for n = 165…225, and it continued to **n = 240: 5/5 solved, median 3,816,696 conflicts, 36.49 s** (median Gauss 0.0029 s). The loop only stops early if the median time exceeds 60 s. At n = 225 it was 9.38 s in Round 1 and 7.07 s here, so the script as written always runs n = 240. **The Round 1 results file is truncated** (erratum E-RES-1). The missing row strengthens the trend rather than reversing it.
- **Differences between the two scripts.** `e2b_extend.py` imports `planted_regular` and repeats the main loop with seed 11, sizes 165…240 and a 60 s stop (vs 150 s). It is a continuation, not a modification. Its header line duplicates the first table's, which is why `round1_results.txt` shows two header lines.
- **Medians are noisy.** n = 180 has 583,803 and n = 195 has 219,097. With 5 instances per size, no growth rate should be fitted.
- **Resolution interpretation.** The cited lower bounds (Tseitin/Urquhart 1987; Ben-Sasson–Wigderson 2001) are for **unsatisfiable** XOR systems on expanders. These instances are satisfiable, so no resolution refutation of them exists and those theorems do not apply directly. The CDCL blow-up is **EXPERIMENTALLY TESTED only** (R1-5 stays an experimental claim). The fact that each instance has 1–4 solutions makes the analogy plausible but not proved.

## 6. `grid.py`

**Construction.** The inputs fill a rows × cols grid row by row. The circuit takes the OR of each row and of each column (`or_chain`), then the T2 of the row-ORs and of the column-ORs (`t2_any`: AND for 2 items, `t2_chain` for ≥ 3), then the OR of the two. `best(n)` tries every rows ∈ [1, n] and keeps the smallest.

**Correctness proof (independent).** Let S be the set of cells holding a 1.
- (⇐) If |S| ≤ 1, at most one row-OR and at most one column-OR is 1, so both T2s are 0 and the output is 0.
- (⇒) If |S| ≥ 2, take two distinct cells in S. They differ in row or in column (cells are distinct (row, col) pairs). So ≥ 2 row-ORs or ≥ 2 column-ORs are 1, and the output is 1.

`t2_chain` is correct by induction: after processing x₁…x_j, `o` = OR and `t` = T2 of the prefix, since T2(prefix + x) = T2(prefix) ∨ (OR(prefix) ∧ x). This is the grid lemma, which Lean formalises as `grid_lemma`. Base cases: for 1 row or 1 column, that side contributes nothing (`t2_any` returns None) and the other side is a plain T2 chain. **PROVED** for all n ≥ 2.

**Exhaustive checks.** The script verifies n ≤ 20. An independent evaluator (bounds-checked node references, own AND/OR) re-verified n = 2…18 on all inputs. **EXPERIMENTALLY TESTED** (plus the proof above).

**Gate counts and unnecessary gates.**
- With rows = 1 the code still builds the row-OR chain (n − 1 OR gates) that nothing reads. These are dead gates: 1, 2, …, 7 for n = 2…8.
- They affect the printed minimum only at **n = 2** (size 2, live size 1). For n = 3, 5, 7 the best grid (rows = 2) has no dead gates but is one gate worse than the 3n − 5 chain (5 vs 4, 11 vs 10, 17 vs 16). So `best(n)` is not min(grid, chain), and its column is not "the best known circuit" for small n.
- Wire count is exactly 2 × gates (every gate has fan-in 2).

**CODE-12 confirmed.** The printed column `2n+4sqrt(n)-9` uses √n. The circuit exceeds that value at n = 5 (11 > 9.9), 7, 10, 13, 17, 21, 26 and more. The proved bound uses ⌈√n⌉, and every n = 2…18 satisfies it (`g2_misc_checks.out`, column "bound"). Patch P-GRID-1 fixes the label only.

**No optimality claim.** The grid sizes are upper bounds. The only matching lower bounds are SAT-based at n ≤ 4 (§7), plus 2n − 3 from gate elimination. Nothing here shows the grid circuit is optimal.

## 7. `circ.py` (and `run_bg.py`)

**Encoding reconstructed from the source.**
- *Gates:* s gates. Gate i selects exactly one pair (j, k) with j < k < n + i (sequential-counter "equals 1" encoding, `CardEnc.equals(..., encoding=1)`). So a gate never reads the same node twice, which is fine because such a gate would be unary and therefore degenerate.
- *Operations:* three bits (o01, o10, o11) with g(0,0) = 0 fixed. Three clauses exclude 000 (constant 0), 011 (= x_j) and 101 (= x_k). The 5 remaining operations are AND, OR, XOR, x_j∧¬x_k and ¬x_j∧x_k. (Checked by enumerating the 8 bit patterns against the clauses.)
- *Semantics:* for each truth-table row t, pair (j, k) and values (a, b), clauses tie `val[i][t]` to the chosen op. Inputs are constants per row.
- *Output:* the last gate equals f, or ¬f when f(0) = 1 (the `neg` flag).
- *No dead gates:* every gate except the last is read by some later gate.
- *Symmetry breaking 1:* the ordering rule below.
- *Symmetry breaking 2:* for symmetric f, gate 0 reads (x0, x1).

**Completeness argument for the model (hand proof; the code's comment cites Knuth TAOCP 7.1.2 and Kojevnikov–Kulikov–Yaroslavtsev 2009, not opened).** Any minimum B2 circuit for f can be transformed, without adding gates, into one this encoding admits:
1. Push negations forward. If g(0,0) = 1, replace g by ¬g and change each reader's op to absorb the negation (still a binary op); at the output, use `neg`.
2. A degenerate gate (constant or projection) can be removed by rewiring its readers. That turns some readers into degenerate gates, which are removed in turn. The size strictly drops, so a *minimum* circuit has none.
3. A dead gate can be deleted.
4. Order (below).
5. For symmetric f, rename inputs.

**The `if q <= p` rule (CODE-05).** For consecutive gates i and i+1 where gate i+1 does not read gate i, the clause forbids every pair with q ≤ p. That includes **q = p: two independent consecutive gates reading the same pair with different operations.**
- *Counterexample:* T2₃ = (x0∨x1)∧x2 ∨ (x0∧x1) has a 4-gate circuit A = x0∨x1, B = x0∧x1, D = A∧x2, out = B∨D. Its only topological orders are (A,B,D,out), (B,A,D,out) and (A,D,B,out). The strict rule rejects all three: A and B have the same pair, and in (A,D,B,out) the pair of D, (2,3), comes after B's pair (0,1). So the strict encoding excludes a valid optimal circuit. **INCORRECT** (confirmed in Gate 1).
- *Fixed rule (`q < p`), proof of completeness.* Among all topological orders of a circuit, take one whose sequence of selected pairs is lexicographically least. Suppose gate i+1 does not read gate i and pair(i+1) < pair(i). Swapping them keeps a topological order. The swapped gate's pair is unchanged: it does not read node n+i and cannot read itself. So the sequence gets smaller at position i, a contradiction. Hence the least order satisfies the non-strict rule.
- *Combined with symmetry breaking 2:* minimise lexicographically over input permutations **and** orders together. The first gate reads two inputs, so the least sequence starts with (0,1). The swap argument fixes the permutation and goes through unchanged. ∎
- *Why Round 1's numbers survived:* every function tested also has an optimal circuit that the strict rule admits.

**Run (Gate 2, `scripts/g2_circ_validation.py`).** The three variants (strict original, fixed `q < p`, no rule) were built in memory from the original source text, which was left unchanged. Each computed the smallest s for 294 functions: XOR₂₋₄, T2₂₋₄, all 32 symmetric 4-input functions and all 256 3-input functions.
- **The three variants agree on all 294.**
- Values: XOR_n = n − 1; T2₂ = 1, T2₃ = 4, T2₄ = 7; 3-input histogram 8/30/114/80/24 (sizes 0–4); `sym4.json` reproduced exactly (32/32 values).
- Every SAT circuit was re-evaluated by an evaluator written in the audit script (not `circ.eval_circuit`).
- **All 500 UNSAT answers of the fixed variant were re-solved with CaDiCaL proof logging and checked by drat-trim: 500/500 "s VERIFIED".**

**The four levels the directive asks to separate:**

| Level | Meaning | T2₃ = 4, T2₄ = 7, sym4 values, 3-input histogram |
|---|---|---|
| 1. SAT-found candidate | solver returned a model | ✓ (all) |
| 2. Independently evaluated circuit | the model's circuit checked on all inputs by separate code | ✓ (all): **upper bounds proved** |
| 3. UNSAT under a complete encoding | fixed encoding (proof above) UNSAT at s − 1, **with a DRAT certificate checked** | ✓ (all, Gate 2). Under Round 1's strict encoding UNSAT was not evidence, because that encoding is incomplete. |
| 4. Proven minimum circuit size | level 3 + a proof that the encoding is complete for B2 | **PROVED, computer-assisted**: the completeness proof is the hand argument above (not formalised); UNSAT is DRAT-certified; the CNF generator itself is unverified code |

So P2-02, P2-03 and P2-05 move from EXPERIMENTALLY TESTED to **PROVED (computer-assisted; not formally verified)**. P2-06 (max 7 over symmetric 4-input functions) likewise. P2-17 ("smallest n with C(T2_n) < 3n − 5 lies in 5…9") now has a certified lower end: C(T2₄) = 7 = 3·4 − 5.

**`timeout` (CODE-08).** It is accepted by `find_circuit` and never used. `size()` doesn't pass one, and `run_bg.py` doesn't either. Any "28-minute limit" in Round 1 (P2-18) came from outside the scripts, and no log exists. Patch P-CIRC-2 implements it. **Note found while testing:** pysat's CaDiCaL ignores `interrupt()`. A first version of the patch with a 3 s limit was still running after 10 minutes and was stopped. The patch therefore requires an interruptible solver (`glucose4` and similar) when a timeout is given; tested: 3.1 s → `'TIMEOUT'`.

**`run_bg.py`.** It runs `find_circuit(n, s, symmetric=True)` once and checks a SAT circuit with `eval_circuit`. Re-run: T2₄ at s = 6 is UNSAT and at s = 7 is SAT (circuit verified). It inherits the strict rule, so the n = 5…7 runs in P2-18, had they finished, would have needed re-checking.

**`sym4.json`.** It is not valid JSON: a trailing `max 7` line follows the object. The 32 values themselves are exactly reproduced.

## 8. Patches (separate files; originals untouched)

Each uses the 5-point format: (1) problem, (2) why it is wrong, (3) fix, (4) effect on claims, (5) do earlier conclusions stand?

| ID | File | (1) Problem | (2) Why | (3) Fix | (4) Effect | (5) Earlier conclusions |
|---|---|---|---|---|---|---|
| P-CIRC-1 | `patches/circ.py.gate2.diff` | `if q <= p` | Excludes valid optimal circuits (T2₃ counterexample) | `if q < p`, with a completeness proof (§7) | CODE-05 INCORRECT → fixed; P2-02/03/05/06 now certified | **Stand**: all 294 values unchanged |
| P-CIRC-2 | same diff | `timeout` unused | Signature promises a limit it never applies | Timer + `solve_limited(expect_interrupt=True)`, returns `'TIMEOUT'`; asserts an interruptible solver | CODE-08 fixed | No Round 1 number used it |
| P-ED-1 | `patches/ed_local.py.gate2.diff` | m = 64, ℓ = 4 test | 2^ℓ < m forces ED = 0 | Test m = 64 with ℓ = 6 | EXP-B3 now informative at m = 64 | **Stand**: 400/400, 200 distinct |
| P-ED-2 | same | Table rows mislabelled | 9 rows exceed their fan-in target; τ = 3 is outside Prop. B | Print the numeric target and an "ok/EXCEEDS, τ<4" flag | EXP-B6 rows corrected | Corollaries rely only on valid rows |
| P-ED-3 | same | Bound check only for ℓ = 1 | Bound is stated for all ℓ | Check ℓ ∈ {1, e, 2e} | B-02 numerical support widened | **Stands** (max ratio 0.954) |
| P-GRID-1 | `patches/grid.py.gate2.diff` | Column uses √n | Not the proved bound; circuit exceeds it | Print 2n + 4⌈√n⌉ − 9 | CODE-12 fixed | Doc's ⌈√n⌉ statement stands |
| E-RES-1 | erratum | `round1_results.txt` stops at n = 225 | Script as written always runs n = 240 | Add row n = 240 (this run): 5/5, median 3,816,696 conflicts | EXP-R1c extended | Strengthens trend |
| E-RES-2 | erratum | "glucose4 11 (not run…)" and the missing ratio lines | Hand-written line inside "raw outputs"; the script's own last two lines are absent | Replace with this run's row: glucose4 n = 11 UNSAT, 4,633,183 conflicts; add the two ratio lines | EXP-R1b extended to n = 11 | No conclusion depends on it; Glucose grows ≈ 4–5× per hole |
| E-SYM4 | erratum | `sym4.json` invalid JSON | Trailing `max 7` | Read the first JSON object only | CODE-11 | Values stand |

Patched copies are in `patches/*.gate2` and were tested: patched `ed_local.py` exits 0 (`results/ed_local_patched.out`), patched `grid.py` and `circ.py` were run on small cases.

## 9. Claims status changes from this file

- **EXPERIMENTALLY TESTED (reproduced in Gate 2):** EXP-R1a, EXP-R1b (n ≤ 10 identical; n = 11 new), EXP-R2a…c, EXP-R1c (+ n = 240), EXP-B1, EXP-B2, EXP-B4, EXP-B5 (+ ℓ > 1).
- **EXP-B3:** reproduced. The m = 64 case is now informative via P-ED-1.
- **EXP-B6:** 9 rows INCORRECT as labelled; the other 11 reproduced.
- **CODE-02, CODE-03:** UNVERIFIED → **PROVED** (by reading and enumeration).
- **CODE-05, CODE-08, CODE-12:** remain INCORRECT for the originals; fixed in patches.
- **P2-02, P2-03, P2-05, P2-06:** → **PROVED (computer-assisted, DRAT-certified, not formalised)**.
