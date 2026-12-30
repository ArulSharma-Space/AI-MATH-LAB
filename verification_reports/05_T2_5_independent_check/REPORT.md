# Independent check of C(T2₅) = 10 (open question Q2 at n = 5): steps 1–4

**Document status: NEW WORK (independent AI check, audit).** Written by Claude (claude.ai chat, 30 Dec 2026), separately from the Claude Code thread that produced `experiments/2026-12-30_T2_5_*`. An AI check is *a* check, not *the* independent review required by `03_round2_gate3/10 §5`. **No claim status in `claims/claims.yaml` is changed here.** Proposed registry notes are in §6. Nothing here is about P vs NP.

Scope, as requested: (1) a literature and baseline check; (2) a soundness and completeness audit of the encoding in `circ_fixed.py` at n = 5; (3) the design of a bounded, logged pilot for s = 7, 8, 9; (4) a three-tier receipt. While this check ran, the other thread finished and certified C(T2₅) = 10 (LAB-Q2-01). So this report is also a review of that result.

Everything below can be re-run from the repository root:

```sh
python3 -B verification_reports/05_T2_5_independent_check/step2_completeness.py      # step 2, about 3 s
python3 -B verification_reports/05_T2_5_independent_check/step3_pilot.py --selftest  # step 3 self-test
```

Both scripts import the frozen files they use read-only, after checking each file's SHA-256 against `original/SHA256SUMS` or `research_manifest.md`.

---

## 1. Literature and baseline (done before any run)

| Source | Grade | What it says about T2₅ |
|---|---|---|
| A. S. Kulikov, D. Pechenev, N. Slezkin, *SAT-based Circuit Local Improvement*, arXiv:2102.12579 v3 (MFCS 2022) | OPENED: full text via an automated fetch that returns a model's summary, not read line by line | Knuth found the exact circuit size of every function in B4 and B5, citing TAOCP Vol. 4, Fascicle 0 (later Vol. 4A §7.1.2). The paper prints no value for T2₅. |
| A. P. Goucher, blog post on Complex Projective 4-Space, cp4space.hatsya.com/?p=4525 (30 Jun 2020, edited 12 Oct 2022) | OPENED (secondary source; via an automated fetch) | Knuth (2005) determined the minimum cost of each of the 2³² five-input functions. Goucher's independent search matches the 5-input table in TAOCP 7.1.2. The post gives no value for any named function and links no 5-input dataset. |
| D. E. Knuth, TAOCP Vol. 4A §7.1.2 (= L-001) | LOCATED (cited by both sources above); not opened | — |
| `literature/sources.yaml` L-002 (Soeken et al., ISMVL 2017) and L-003 (aristk/boolean-circuits) | as graded there | L-002: same statement about Knuth. L-003: lists 10 for n = 5, not marked proven, and claims C(THR2ₙ) ≥ 2n − 1 for n ≥ 4 (unrefereed). |

**Conclusion of step 1.** Certifying C(T2₅) is a **reproduction** of a value already computed by Knuth (and, by Goucher's account, reproduced once more). It is not open. No opened source *prints* C(T2₅). Knuth's table is still unread, and so is the definition of "cost" there; I recall it as the number of binary steps in a Boolean chain, which is B2 size, but that is from memory.

**Bounds before running anything:**

| Bound | Value for n = 5 | Status here |
|---|---|---|
| Schnorr's 2n − 3 | C ≥ 7 | KNOWN (Schnorr 1974; cited second-hand, not opened) |
| Lemma 1 below, from C(T2₄) = 7 | C ≥ 9 | PROVED here by hand, conditional on P2-03. Agrees with L-003's 2n − 1. |
| Running sum 3n − 5 | C ≤ 10 | KNOWN; FORMALLY VERIFIED in this repository (LAB-LEAN-02) |
| Grid construction (`original/pvnp/grid.py`, 2 × 3 grid) | C ≤ 11 | checked: Gate 2 rerun `grid_20.out` prints `grid_size=11 … verified=True` for n = 5 |

**Lemma 1 (gate elimination, Schnorr's method).** For n ≥ 3, C(T2ₙ) ≥ C(T2ₙ₋₁) + 2 over B2.

*Proof.* Take a minimum circuit D for T2ₙ.
- (i) In D every gate reads two distinct nodes and depends on both. Otherwise the gate computes a constant, a node or its negation, and can be removed: rewire its successors, absorb a negation into their tables (B2 allows all 16 functions), or, at the output, negate the predecessor's table. That contradicts minimality, since T2ₙ is neither constant nor a literal.
- (ii) Let G be the first gate in a topological order. It reads two distinct inputs xᵢ, xⱼ.
- (iii) Suppose both were read only by G. Then the output depends on (xᵢ, xⱼ) only through g(xᵢ, xⱼ), so fixing (xᵢ, xⱼ) gives at most two distinct functions of the other n − 2 variables. In fact it gives three: T2ₙ₋₂ for (0,0), T1ₙ₋₂ = OR for (0,1) and (1,0), and the constant 1 for (1,1). These are distinct because n − 2 ≥ 1. So one of them, call it x, is read by at least two distinct gates.
- (iv) Set x = 0. The restriction of T2ₙ is T2ₙ₋₁ on the remaining variables. Each gate reading x now depends on at most one node, so it can be removed as in (i). That removes at least two gates and adds none, so C(T2ₙ₋₁) ≤ C(T2ₙ) − 2. ∎

*Consequences.*
- With C(T2₄) = 7 (P2-03), C(T2₅) ≥ 9. This excludes every size s ≤ 8 without any n = 5 SAT run. It is a second route, independent of the s = 7, 8 certificates; the cube log's meta.txt cites Schnorr for s ≤ 6.
- With C(T2₅) = 10 (LAB-Q2-01), **C(T2₆) ≥ 12**. So only s = 12 is left for the conjecture C(T2₆) = 13 (LAB-Q2-02), not s = 11 and s = 12. This is a routine consequence. "Not seen in the sources opened" does not make it new.
- Lemma 1 is a hand proof by an AI. It is not formalised and has not been reviewed by a human.

---

## 2. Soundness and completeness of the encoding at n = 5

### 2.1 What `circ_fixed.py` actually enforces

This list comes from reading the code, not its comments. There are s gates, gate i = node n + i, and each gate's table is (o01, o10, o11) on inputs (a, b) = (smaller index, larger index).

| ID | Constraint | Code |
|---|---|---|
| C1 | exactly one input pair (j, k) with j < k < n + i per gate | `CardEnc.equals(…, bound=1, encoding=1)` |
| C2 | g(0,0) = 0, and the table is not constant, not a, not b (5 tables allowed) | three clauses per gate |
| C3 | output = last gate, negated iff f(0…0) = 1 | `if tt[0] == 1: … neg = True` |
| C4 | every gate except the last is read by a later gate | "no dead gates" clauses |
| C5 | if gate i + 1 does not read gate i, then pair(i) ≤ pair(i + 1) lexicographically | `if q < p: cls.append([-sp, -sq])` |
| C6 | if `symmetric=True`: gate 0 reads (x₀, x₁) | unit clause |

Two remarks:
- **The C5 comment is stale.** `circ_fixed.py` still says "require pair(i) < pair(i+1)". The code requires ≤, which is the sound rule. The code is right; the comment documents the old, unsound strict rule. This is a documentation erratum only.
- **`symmetric=True` is not checked by the code.** C6 is unsound for a non-symmetric f, and nothing stops a caller from passing such an f. `step3_pilot.py` checks symmetry before setting the flag.

### 2.2 Completeness (hand proof)

**Claim.** For every f on n inputs that is neither constant nor a literal, the encoding at s = C(f) has a satisfying assignment, with `symmetric=True` if f is symmetric. Hence UNSAT at **every** s < s₀ implies C(f) ≥ s₀. UNSAT at one size alone does not, because C4 together with "exactly s gates" forbids padding.

*Proof.* Take a minimum B2 circuit for f. By (i) of Lemma 1 its gates read distinct nodes and are non-degenerate. Every non-output gate is read, so the output is the unique sink and comes last in every topological order. Three steps then give an assignment.

1. **Order (C5).** While some gate i + 1 does not read gate i and pair(i + 1) < pair(i), swap the two gates and relabel later references. The two swapped pairs reference only nodes below n + i, so they are unchanged. The sequence of pairs therefore decreases strictly in lexicographic order at position i, and the process terminates. The output stays last.
2. **First gate (C6, symmetric f).** Relabel the variables so that gate 0's two inputs become x₀, x₁; f is unchanged. Then sort again. Nothing can move gate 0: a swap at position 0 needs a pair smaller than (0, 1), the least pair, and later swaps never touch gate 0, which reads only inputs.
3. **Tables (C1–C3).** In topological order, orient each gate (smaller index first) and, if g(0,0) = 1, negate the gate's output and compensate in its successors' tables. Negating the last gate toggles the output flag. Every gate is then 0 on the all-zero input, so the output flag equals f(0…0), which is C3.

Wiring is unchanged by step 3, so C4 and C5 still hold. ∎

The proof is general in n. For n = 5 it needs only that T2₅ is symmetric and is neither constant nor a literal (both true).

### 2.3 Mechanical checks (`step2_completeness.py` → `step2_completeness.log`, `step2_completeness.out.json`): **PASS**, 2.6 s

| Test | What it checks | Result |
|---|---|---|
| A | The certified CNFs equal, byte for byte, what `circ_fixed.py` builds (and what `python/circ_gate2.py` builds) | s = 7, 8: SHA-256 equals the recorded hash and the stored `.cnf.xz`. s = 9: equals the cube run's base CNF `852d40b7…`. s = 10: equals the recorded hash. `circ_gate2.py` gives identical bytes for s = 7–10. |
| B | PySAT's exactly-one encoding loses no assignment | every one-hot assignment satisfiable, zero-hot and two-hot rejected, for all 11 list lengths at n = 5, s ≤ 11 (10 … 105) |
| C | Falsification attempt for §2.2 | Four T2₅ circuits of different structure: the solver's 10-gate circuit, the running sum, a half-adder design (10 gates) and grid.py (11). Each was rewritten 200 times (random variable permutation, topological order, input orientation, output negations), then normalised by §2.2. **800/800** compute T2₅, satisfy C1–C6 checked directly, and are accepted by the real CNF. Also **80/80** random circuits on 5 inputs (s = 3–8, symmetric flag off), each against its own CNF. |
| D | The test can fail | The original strict rule (`original/pvnp/circ.py`) rejects **600/600** correctly normalised 10-gate circuits: every one starts with two gates on (x₀, x₁). Skipping the sort is rejected 539/600 times; skipping the relabel, 489/600. On all 1,200 control circuits the CNF's verdict equals the direct constraint check (0 disagreements). |
| E | The s = 9 cube split covers every case | The 16 cubes are exactly "gate 1 reads pair p" for its 15 selector variables 46–60, plus "gate 1 reads none". Every assignment lies in some cube (SAT check of the negation: UNSAT). The base CNF is circ_fixed's s = 9 CNF. All 16 cubes are logged as drat-trim VERIFIED; those proofs were deleted. |

### 2.4 What this does and does not establish

- The completeness argument (§2.2) applies to **exactly the CNFs that were certified**: by test A they are byte-identical. The ordering rule and the first-gate rule are therefore sound together, not just one at a time.
- The proof is by hand and not formalised. Test C is a falsification attempt and cannot prove completeness by itself.
- Certificates: s = 7's CNF and DRAT proof are in Git. s = 8's proof (151 MB) is kept outside Git. s = 9's proofs (about 30 GB) were checked once by drat-trim and then deleted; they can be regenerated by re-running `experiments/2026-12-30_T2_5_cubes/command.txt`. So the s = 8 and s = 9 checks rest on logs unless someone re-runs them.
- §7 records the independent re-check of the stored s = 7 proof that ran during this report.

---

## 3. Bounded pilot design (`step3_pilot.py`)

**What the script does for each (solver, s):**
- **Solve.** A worker process builds the CNF with `circ_fixed.py` (SHA-256 checked; the symmetric flag is set only after checking that the function is symmetric). It writes the CNF in `python/t2_exact.py`'s DIMACS format, so hashes compare directly with the repository's runs. It then solves with PySAT (`glucose4`, `cadical153`) with proof logging. The worker runs under coreutils `timeout`, so a run past the limit is UNKNOWN. Memory is capped with RLIMIT_AS, because PySAT keeps proofs in memory; hitting the cap is also recorded as UNKNOWN.
- **SAT.** The circuit is decoded and re-checked by an evaluator written in the script, not circ's own. It checks the input pairs, normalised non-degenerate tables, no dead gates, and all 2ⁿ inputs (32 for n = 5).
- **UNSAT.** The proof goes to disk and is checked against the CNF file on disk: by drat-trim if `--drat-trim` is given, otherwise by `rup_check.py`.
- **Exact value.** "C = s*" is printed only if s* is SAT-verified **and every s < s\*** is certified UNSAT. Otherwise the script lists the missing sizes.
- **Stop rules.** The run stops on a SAT circuit that fails the re-check, a rejected proof, two solvers disagreeing, or a SAT answer below a lower bound already proved here (for n = 5, below 9).
- **Logs.** Each run writes `command.txt`, `environment.txt` (Python, PySAT, CPU, SHA-256 of every file used), `meta.txt` (UTC start and end, exit status, wall time, verdict, CNF hash, proof lines per run), `raw/` (stdout, stderr, result JSON), `cnf/`, `proofs/`, `circuits/` and `summary.json`. The `.cnf` and `.drat` files are git-ignored by the repository's `.gitignore`; their hashes are in `meta.txt`.

**Controls run here** (`step3_controls/`; known answers; these do **not** test T2₅):

| Run | Result |
|---|---|
| `--selftest` | **11/11 PASS.** The repository's 10-gate circuit is accepted. Four corrupted circuits are rejected (wrong table, dead gate, degenerate gate, unordered pair). For each solver, the full T2₄ s = 6 proof is accepted, while the proof with 60% of its lemmas removed and the proof against the satisfiable s = 7 CNF are rejected. |
| T2₃, s = 1–4, both solvers | **"EXACT: C(T2₃) = 4"**: s = 1–3 certified UNSAT by both solvers, s = 4 SAT re-checked by both |
| T2₄, s = 1–7, both solvers | **"EXACT: C(T2₄) = 7"**: s = 1–6 certified UNSAT by both, s = 7 SAT re-checked by both. cadical153's s = 6 proof has 65,601 lines, the same count as Gate 2's record, so the run is reproducible. |
| T2₄, s = 6, 0.5 s limit | UNKNOWN (exit 124), with no claim made |

**A finding from the first control run.** The run stopped at once, by design. `rup_check.py` (Gate 2) rejected glucose4's proofs, starting at T2₃, s = 2. The cause is a known DRUP convention. MiniSat-family solvers delete clauses satisfied at the top level, including the reasons for top-level units. `rup_check.py` honours every deletion, but drat-trim ignores deletions of unit clauses. With deletions ignored, the same proofs are accepted. Ignoring deletions is still sound, because the clause database then holds only original clauses and verified lemmas, a superset of the honoured one. The harness, not the frozen checker, now checks with deletions honoured first and ignored second, and records which mode accepted. Gate 2's own certificates were CaDiCaL proofs and are unaffected. The stopped attempt is kept in `step3_controls/first_attempt_stopped/`.

**What to expect for T2₅ under 60–300 s limits.** These estimates use the repository's logs (external CaDiCaL):
- s = 7 took 9 s, so it fits.
- s = 8 took 412 s to solve and produced a 934 MB proof, so it will be UNKNOWN at 300 s. Its proof would also strain the in-memory PySAT route.
- s = 9 needed up to 1,695 s per cube, so it will be UNKNOWN.

So the pilot can independently re-certify s ≤ 7 with a second solver and a second checker. For s ≥ 8, the right tool is external CaDiCaL with proofs on disk plus drat-trim (`python/t2_exact.py`, `python/cube_run.py`), which the other thread has already used.

---

## 4. Three-tier receipt

**Mechanically verified in this check (reproducible commands above):**
- The certified CNFs (s = 7, 8, 9 base, 10) are byte-identical to what `circ_fixed.py` builds.
- The exactly-one encoding loses no assignment at the list lengths used.
- 800/800 rewritten T2₅ circuits and 80/80 random circuits are accepted after normalisation.
- The controls behave as they should: strict rule 600/600 rejected, 0 CNF-versus-constraint disagreements.
- The 16-cube split covers every case, and its base CNF is the s = 9 CNF.
- The pilot harness passes its self-test 11/11 and reproduces C(T2₃) = 4 and C(T2₄) = 7, with every smaller size certified by two solvers.
- Read-only files are unchanged (§7).

**Known or dependent on literature and logs:**
- The value of C(T2₅) is known from Knuth, as reported by KPS (opened) and Goucher (secondary); TAOCP itself is not opened.
- Schnorr's 2n − 3 bound is cited second-hand.
- drat-trim's verdicts for s = 8 and for the 16 cubes of s = 9 rest on logs from the other thread; those proofs are not in Git.
- Lemma 1 and the completeness proof are hand proofs, not formalised and not reviewed by a human.

**Open, and the next single run:**
- Re-certify T2₅ at s = 1–7 with the second toolchain (the in-memory proofs need several GB of RAM):

```sh
python3 -B verification_reports/05_T2_5_independent_check/step3_pilot.py --n 5 --sizes 1-9 \
    --solvers glucose4 cadical153 --timeout 300 --check-timeout 3600 --mem-gb 6 \
    --out experiments/<date>_T2_5_pilot_circ_fixed
```

- Expected outcome: s ≤ 7 certified UNSAT, s = 8, 9 UNKNOWN, no exact claim. A SAT answer at s ≤ 8 would contradict Lemma 1 and P2-03; the script would stop, and so should we.
- After that, and only if wanted: regenerate and re-check the s = 8 and s = 9 proofs on a machine with drat-trim, and have a human read Lemma 1 and §2.2.

---

## 5. Files

| File | Purpose |
|---|---|
| `REPORT.md` | this report |
| `step2_completeness.py`, `.log`, `.out.json` | step 2 checks and their full output |
| `step3_pilot.py` | step 3 harness (pilot, worker, checker and self-test modes) |
| `step3_controls/` | self-test log and control runs (CNF and proof files git-ignored; hashes in each `meta.txt`) |
| `s7_recheck/` | independent re-check of the stored s = 7 certificate (§7); added when it finishes |

Hashes of every file here are in `verification_reports/SHA256SUMS` and `research_manifest.md`.

## 6. Proposed registry notes (not applied; for review)

1. **LAB-Q2-00.** Add Lemma 1 (with P2-03) as a second, SAT-free route for s ≤ 8. The s ≤ 6 part of the current evidence rests on Schnorr's bound, stated only in the cube run's meta.txt.
2. **LAB-Q2-01.** Add to status_note: the s = 9 proofs were checked once and deleted, and the s = 8 proof is outside Git, so both checks rest on logs until regenerated.
3. **LAB-Q2-02.** C(T2₆) ≥ 12 follows from LAB-Q2-01 and Lemma 1, so only s = 12 remains for C(T2₆) = 13.
4. **Errata.** (a) The C5 comment in `circ_fixed.py` (and `python/circ_gate2.py`) says "<" where the code requires "≤". (b) `rup_check.py` falsely rejects glucose-family proofs unless deletions are ignored; Gate 2's CaDiCaL-based certificates are unaffected.

## 7. Integrity, and the re-check of the stored s = 7 certificate

- **Read-only inputs unchanged.**
  - In the repository, `original/SHA256SUMS` and `verification_reports/SHA256SUMS` both verify (`sha256sum -c`) after this work.
  - In the Gate 2 workspace this check ran from, the five read-only folders (`round1_originals/`, `pvnp/`, `patches/`, `runs/`, `verify/`) still match the 101-file manifest taken at 06:12 UTC, before any new work.
  - Every frozen file the scripts use is opened read-only, after a SHA-256 check, with `python3 -B`, so no bytecode is written next to it.
- **s = 7 certificate.** `experiments/2026-12-30_T2_5_exact/certificates/T2_5_s7.{cnf,drat}.xz` decompress to the recorded CNF (SHA-256 `f838816e…`) and a 581,025-line text DRAT proof. drat-trim accepted this proof on 30 Dec. The second, independent check runs `step3_pilot.py --check`: `rup_check.py`, honouring deletions first and falling back to ignoring them. It started at 12:51 UTC with a 30-minute cap. **Its result is recorded in `s7_recheck/` by a follow-up commit; until then this item is open.**
