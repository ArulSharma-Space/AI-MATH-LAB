# Goldbach track

**A separate research track on the strong (binary) Goldbach conjecture: every even n > 2 is a sum of two primes.**

> **Scope.** This folder claims **no proof**. The conjecture is open. It records what is known, what was tried, where each attempt stops, and what was computed, with the exact range. It is kept apart from the circuit-complexity lab: nothing here is in `claims/claims.yaml`.
> Written by an AI assistant (Claude, Anthropic) at Arul's request. **Not reviewed by a human.**

## Sessions

| Session | Date | File | Main outcome |
|---|---|---|---|
| S01 | 2027-01-02 | [`S01_landscape_assessment.md`](S01_landscape_assessment.md) | Landscape assessment by an automated research task: what is proven, conditional and open; every known method fails at the same step (pointwise minor arcs, equivalently the parity barrier); recommended target "MAR⁻". |
| S02 | 2027-01-02 | [`S02_minor_arc_residual.md`](S02_minor_arc_residual.md) | MAR⁻ turns out to be equivalent to quantitative Goldbach (under GRH), so it restates the obstacle rather than reducing it; two S01 statements corrected; the minor-arc cancellation measured for every even n ≤ 2²⁶; three more routes closed with exact failure points. |

The brief both sessions follow is [`DIRECTIVE.md`](DIRECTIVE.md), copied verbatim.

## Main facts so far

| Statement | Label | Where |
|---|---|---|
| Every even n with 4 ≤ n ≤ 10⁸ is p + q; the least prime needed is at most 1093 (at n = 60,119,912) | Computational observation (replication; the literature has 4×10¹⁸) | S01 §F, `experiments/2027-01-02_S01_verify_scan/` |
| Same for 4 ≤ n ≤ 2²⁶ by an independent method (FFT counts, exact) | Computational observation | S02 §F |
| −0.0095 ≤ R(n)/(𝔖(n)n) − 1 ≤ 0.0084 for every even n in (2²⁵, 2²⁶] | Computational observation | S02 table F1 |
| R(n)/(𝔖(n)n) − 1 ≤ 2.9105 + o(1) for all large even n | Established theorem (upper-bound sieve, Wu 2004) | S02 §B2 |
| Under GRH, the one-sided minor-arc bound MAR⁻ ⟺ R(n) ≥ δ𝔖(n)n | Conditional result (rests on a sketch, Lemma S2.1) | S02 §D1, §D3 |
| At major-arc level 1000, the minor-arc integral stays within 0.67 % of its absolute-value bound for every n in (2²⁵, 2²⁶] | Computational observation | S02 §C5, table F2 |
| Binary Goldbach | Unverified conjecture (open) | — |

## Layout

```
goldbach/
├── README.md                     this file: index, state, next step
├── DIRECTIVE.md                  the research brief (verbatim)
├── S01_landscape_assessment.md   Session 1 report (as delivered) + its 71 sources
├── S02_minor_arc_residual.md     Session 2 write-up (A–I format)
├── python/
│   ├── verify_scan.py            S01 computation: check every even n <= N, least Goldbach prime, G(n) vs Hardy–Littlewood
│   └── residual_probe.py         S02 computation: R(n) for all even n <= N by FFT, residual, discrete circle method
└── experiments/                  one folder per run: command.txt, environment.txt, meta.txt, raw output
    ├── 2027-01-02_S01_verify_scan/
    └── 2027-01-02_S02_residual_probe/
```

## Reproducing

Requirements: Python ≥ 3.10 with NumPy ≥ 2 and SciPy. Run from the repository root.

```sh
python3 -I goldbach/python/verify_scan.py 100000000                      # ~3 s, ~1 GB RAM
python3 -I goldbach/python/residual_probe.py 67108864 /tmp/s02 10 30 100 300 1000   # ~32 s, ~4 GB RAM
```

The second command writes `summary.json`. It should match `experiments/2027-01-02_S02_residual_probe/summary.json` except for the timing field.

## Status labels

The sessions use the labels the directive asks for. They correspond to the lab's nine labels as follows:

| Directive label | Lab label (README §1) |
|---|---|
| Established theorem | KNOWN RESULT |
| Proven lemma | PROVED (or KNOWN RESULT if it is already in the literature) |
| Conditional result | PROVED, conditional on the stated hypothesis (as for B-01) |
| Heuristic | UNVERIFIED (heuristic) |
| Computational observation | EXPERIMENTALLY TESTED |
| Unverified conjecture | CONJECTURE |
| Failed approach | INCOMPLETE (route abandoned; failure point recorded) |

Literature grades (OPENED / LOCATED / UNVERIFIED) have the meaning given in `literature/sources.yaml`. S01's 71 sources have not been opened for this repository.

## State and next step

- **Obstacle:** a pointwise lower bound R(n) ≥ δ𝔖(n)n, equivalently MAR⁻ at level N^{1/5} under GRH (S02 §D3).
- **Next task:** check Lemma S2.1 (uniform major arcs under GRH) line by line against a textbook, and upgrade it or record the gap (S02 §I).
- **Open audit item:** whether the major arcs at Siegel–Walfisz level give R\_𝔐(n) ≍ 𝔖(n)n for *every* n, including n with very many divisors (S02 §E).
- **Continuation prompt:** "Continue the Goldbach track from goldbach/README.md. One session, one objective, in the A–I format of DIRECTIVE.md. No proof claims; every number from a script with an experiment folder; do not touch files outside goldbach/ except the changelog, contribution log and manifest."
