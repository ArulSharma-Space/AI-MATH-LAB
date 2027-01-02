# AI-MATH-LAB

**An audit-and-reproduction lab for small facts in Boolean circuit complexity that came up while studying P vs NP.**

> **Scope.** This repository does **not** attempt to resolve P vs NP and makes no claim about it.
> It records what was checked, how, and with what result. Every claim carries one status label
> (below), and every computational claim points to a reproducible experiment folder.

A separate, self-contained track on Goldbach's conjecture lives in [`goldbach/`](goldbach/README.md). It claims no proof and is not part of the claim registry below.

Maintainer: Arul Sharma (student). Most code and documents were written by an AI assistant (Claude, Anthropic) and audited in stages; see `contribution_log/`. Nothing here has yet had an independent human review.

---

## 1. Main results

| ID | Statement | Status | Evidence |
|---|---|---|---|
| P2-02 | C(T2₃) = 4 over B2 | PROVED (computer-assisted), KNOWN | DRAT certificates, `verification_reports/02_round2_gate2/` |
| P2-03 | C(T2₄) = 7 over B2 | PROVED (computer-assisted), KNOWN | same, plus re-run by `check.sh` |
| LAB-LEAN-01 | C(T2₄) ≤ 7 | FORMALLY VERIFIED (Lean 4, upper bound) | `lean/T2Circuits.lean` |
| LAB-LEAN-02 | C(T2₅) ≤ 10 | FORMALLY VERIFIED (Lean 4, upper bound) | `lean/T2Circuits.lean` |
| LAB-Q2-00 | C(T2₅) ≥ 9 | PROVED (computer-assisted); value KNOWN (Knuth) | `experiments/2026-12-30_T2_5_exact/` |
| LAB-Q2-01 | C(T2₅) = 10 | PROVED (computer-assisted); value KNOWN (Knuth), not new | `experiments/2026-12-30_T2_5_cubes/` |
| LAB-LEAN-03 | C(T2₆) ≤ 13 | FORMALLY VERIFIED (Lean 4, upper bound) | `lean/T2Circuits.lean` |
| LAB-Q2-02 | C(T2₆) = 13 | CONJECTURE (lower bound out of reach here) | `experiments/2026-12-30_T2_6_s11_s12_probe/` |
| A-01 | Round 1 "Result A" (oracle, SPACE ⊆ SIZE) | KNOWN RESULT | `verification_reports/02*/06_*` |
| B-01 | Round 1 "Result B" (Element Distinctness via columnsort) | PROVED, conditional on Leighton's theorem; not new | `verification_reports/01_round2_gate1/03_MATHEMATICAL_AUDIT_rev3.md` |

T2ₙ(x) = [x₁ + … + xₙ ≥ 2]. C(f) = fewest gates in a circuit of arbitrary 2-input gates (basis B2) computing f.
Full registry: `claims/claims.yaml` (history of every status change: `claims/CHANGELOG.md`).

### Status labels

PROVED · FORMALLY VERIFIED · EXPERIMENTALLY TESTED · KNOWN RESULT · POTENTIALLY NEW · CONJECTURE · UNVERIFIED · INCORRECT · INCOMPLETE.
"Computer-assisted PROVED" = UNSAT certified by a checked DRAT proof **plus** a hand proof that the SAT encoding loses no circuits (not formalised).

## 2. Repository layout

```
├── README.md              this file
├── CHANGELOG.md           repository history
├── CITATION.cff           how to cite
├── ROADMAP_90_DAYS.md     the 13-week task list (to 2027-03-29)
├── research_state.md      current task, open issues, next step
├── research_manifest.md   sha256 of every file outside original/
├── check.sh               one-command verification (stand-in for CI)
├── original/              Round 1 inputs, byte-identical, READ-ONLY, with SHA256SUMS
├── python/                audited code: SAT encoding (circ_gate2.py), drivers (t2_exact.py, cube_run.py)
├── lean/                  Lean 4 sources (toolchain pinned in lean-toolchain)
├── experiments/           one folder per run: command.txt, environment.txt, raw output, certificates
├── goldbach/              separate track: Goldbach's conjecture (no proof claimed); see goldbach/README.md
├── claims/                claim registry (YAML) and its changelog
├── literature/            sources.yaml, each graded OPENED / LOCATED / UNVERIFIED
├── open_questions/        status of open questions Q1–Q4
├── verification_reports/  frozen audit documents (Round 2 Gates 1–3, external Gate 2, NR-01); see its README
├── contribution_log/      who did what, per day
├── patches/  proofs/      reserved (patches so far live inside verification_reports/02*/patches/)
```

## 3. Reproducing the results

Requirements: Python ≥ 3.10 with `python-sat`; CaDiCaL and drat-trim built from source; Lean 4 v4.37.1 (no Mathlib).

```sh
sh check.sh <path/to/lean> <path/to/cadical> <path/to/drat-trim>
```
This checks the hashes of `original/`, compiles every Lean file (and fails on `sorry` / `native_decide`), and re-proves C(T2₄) = 7 with a DRAT check, in about a minute. Longer runs are documented, with exact commands, in each `experiments/*/command.txt`.

## 4. Provenance and integrity

- `original/` is never edited; `original/SHA256SUMS` and `verification_reports/SHA256SUMS` detect any change.
- Changes to original programs exist only as separate patched copies and diffs.
- Large certificates: `experiments/2026-12-30_T2_5_exact/certificates/T2_5_s8.drat.xz` (151 MB) is not in Git because GitHub refuses files over 100 MB; it is kept in the project's shared folder.

## 5. License

No license has been chosen yet, so by default all rights are reserved by the maintainer.
