# 10 — Research lab architecture (Gate 3)

A design for a public, reproducible GitHub repository. **Nothing has been created on GitHub.** Make it yourself when you have time; no repository is connected to this project.

## 1. Folder layout

```
AI-MATH-LAB/
├── README.md                  # what this is; "audit and reproduction of known results"; status table
├── research_manifest.md       # every file: path, sha256, origin (original / AI-generated / audited / patch)
├── original/                  # Round 1 files, byte-identical, READ-ONLY (never edited)
│   ├── round1/                #   attempt log PDF, lit review PDF (one copy), *.py, *.lean, round1_results.txt
│   └── SHA256SUMS             #   checked by CI on every push
├── patches/                   # unified diffs against original/, one per fix, named P-<area>-<n>.diff
├── proofs/                    # hand proofs in Markdown/LaTeX: one file per claim ID
├── python/                    # audited scripts (patched copies + new audit scripts), each with a header:
│                              #   claim IDs it supports, seed, expected output file
├── lean/                      # lean-toolchain (pinned: leanprover/lean4:v4.37.1) + .lean files
├── experiments/
│   └── <date>_<name>/         # command.txt, environment.txt (python/pysat/solver versions, CPU),
│                              #   stdout.txt, meta.txt (start, end, exit, wall), certificates/ (DRAT, compressed)
├── literature/
│   └── sources.yaml           # one entry per source: grade OPENED / LOCATED / UNVERIFIED, date, URL/DOI, what was checked
├── claims/
│   ├── claims.yaml            # the claim registry (format below)
│   └── CHANGELOG.md           # every status change, with date and reason
├── open_questions/            # one file per question, from 08
├── verification_reports/      # the Gate 1–3 audit files, frozen once reviewed
├── contribution_log/          # who did what: human, which AI system, which session
└── .github/workflows/check.yml
```

## 2. The claim registry

One YAML entry per claim. **One ID = one mathematical statement**; never reuse or merge IDs.

```yaml
- id: P2-03
  statement: "C(T2_4) = 7 over the binary basis B2 (size = number of gates)."
  definitions: [D3-B2-circuits, D4-T2]
  source: "original/round1/... Doc 'Phase 2', Result 1"
  origin: AI-generated (Round 1), audited Round 2
  dependencies: [CODE-01, CODE-04, CODE-05-fixed, P-CIRC-1]
  evidence:
    - type: computation
      path: experiments/2026-12-30_circ_validation/
      certificate: DRAT, 500/500 VERIFIED by drat-trim
    - type: proof
      path: proofs/encoding_completeness.md
  status: PROVED            # one of: PROVED, FORMALLY VERIFIED, EXPERIMENTALLY TESTED, KNOWN RESULT,
                            # POTENTIALLY NEW, CONJECTURE, UNVERIFIED, INCORRECT, INCOMPLETE
  status_note: "computer-assisted; encoding completeness is a hand proof, not formalised"
  literature: [S10, "Knuth TAOCP 7.1.2 (not checked)"]
  history:
    - 2026-12-29: EXPERIMENTALLY TESTED (Gate 1; strict encoding was incomplete)
    - 2026-12-30: PROVED computer-assisted (Gate 2, DRAT)
```

Rules:
1. A status may only go **up** with new evidence linked in `evidence`, and only **down** with a reason in `history`.
2. FORMALLY VERIFIED requires a Lean file in `lean/` that CI compiles, plus its `#print axioms` output.
3. EXPERIMENTALLY TESTED requires an `experiments/` folder with command, environment and raw output.
4. POTENTIALLY NEW requires a `literature/` entry listing the searches done and their dates.

## 3. Separating original from audited work

- `original/` is never edited. CI fails if any hash in `SHA256SUMS` changes.
- Every change to an original program is a file in `patches/` plus a patched copy in `python/` or `lean/`, whose header names the patch ID.
- Every document says at the top whether it is **original (AI-generated, unaudited)**, **audit**, or **new work**.

## 4. Continuous integration (`.github/workflows/check.yml`)

On every push, CI:
1. Verifies `original/SHA256SUMS`.
2. Installs Lean via `elan` with the pinned toolchain and runs `lean` on every file in `lean/`. It fails on any `sorry` (`grep`) and stores `#print axioms` output.
3. Runs the fast Python checks (< 5 minutes total: `ed_local` patched, `grid.py 18`, the small `circ` validation) and compares non-timing output with stored expected output.
4. Re-checks stored DRAT certificates with drat-trim. These are small for n ≤ 4.

Long experiments (e1 at n = 11, e2b at n = 240) are **not** in CI. They are documented in `experiments/` with their logs.

## 5. Independent review procedure

Before any claim moves to PROVED or POTENTIALLY NEW:
1. The proof is read line by line by someone other than its author: a teacher, a university student, or an online forum such as Mathematics Stack Exchange for small lemmas. An AI review counts as *a check*, not as *the* independent review.
2. The reviewer writes a short note in `verification_reports/`.
3. For computations, the reviewer re-runs the command from `experiments/<…>/command.txt` on their own machine and confirms the output.

## 6. Daily continuation protocol

Keep `research_state.md` at the root, updated at the end of each session:
- current gate or task;
- files touched;
- claims changed;
- open issues;
- the exact next task;
- a paste-able continuation prompt.

The GATE status files in this project already follow this format.
