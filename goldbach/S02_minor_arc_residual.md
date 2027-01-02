# Goldbach track, Research Session 2 (S02): the minor-arc residual, made precise and measured

> **Provenance.** 2027-01-02, written by Claude (AI) in the claude.ai chat after Arul asked to "try again and again". **Not reviewed by a human.** Labels follow the directive (Established theorem · Proven lemma · Conditional result · Heuristic · Computational observation · Unverified conjecture · Failed approach); [`README.md`](README.md) maps them to the lab's nine labels. Every number below comes from [`experiments/2027-01-02_S02_residual_probe/`](experiments/2027-01-02_S02_residual_probe/) and can be regenerated with one command (§F).

**What "trying again" can and cannot do.** Re-running an attempt does not make a proof more likely. Every method in S01 fails at the same inequality for structural reasons (the L² mass of the minor arcs, the parity barrier), and repetition does not change those reasons. A new session can (a) state the obstacle more sharply, (b) measure it, (c) close off further routes with exact failure points, and (d) track new literature. This session does (a)–(c).

**Summary**
- **No proof**, and no claim beyond n ≤ 2²⁶ = 67,108,864, which is far inside the verified range 4×10¹⁸.
- **S01's target, made precise (§D3).** The "one-sided minor-arc residual bound" MAR⁻ recommended in S01 is *equivalent* to quantitative Goldbach, R(n) ≥ δ𝔖(n)n. As S01 wrote it, the equivalence needs no hypothesis at all. With a genuine major/minor split at level N^{1/5}, it holds under GRH. So MAR⁻ restates the obstacle exactly; it is not a reduction. Two statements in S01 are corrected (§E).
- **The obstacle, measured (§C, §F).** For every even n in (2²⁵, 2²⁶], the minor-arc integral at level P = 1000 is at most **0.67 %** of the absolute-value bound ∫𝔪|S|². That bound is 8.8N, 13 times the smallest main term. Any proof has to capture cancellation of this strength for each n separately, with no averaging over n.
- **Three more routes tried (§D4–D5, attempt log).** The second-moment method cannot work: Σρ² over a dyadic block is 34.9 at 2²⁶ and growing (heuristically like a power of log N). A fourth-moment bound would prove Goldbach for all large n, and it holds numerically with a margin of about 4000. It is out of reach, though: it implies binary Goldbach, which is not known even under GRH. Upper-bound sieve plus averaging gives only a positive proportion of even n (Schnirelmann's idea).

---

## How to read this (teacher's note)

Let R(n) = Σ\_{p+q=n} log p · log q, over ordered pairs of primes. This is the count the circle method produces. Hardy and Littlewood predict R(n) ≈ 𝔖(n)·n, where 𝔖(n) = 2C₂ ∏\_{p|n, p>2} (p−1)/(p−2) and C₂ = 0.6601618…. Put

  **ρ(n) = R(n)/(𝔖(n)·n) − 1**  (the normalised residual).

Then:
- ρ(n) ≥ −1 always, since R(n) ≥ 0, and **Goldbach for n is exactly the statement ρ(n) > −1**.
- ρ(n) ≤ 2.9105 + o(1) is a *theorem*: an upper-bound sieve (Wu 2004, §B2).
- Conjecturally ρ(n) → 0. Measured on (2²⁵, 2²⁶]: **−0.0095 ≤ ρ(n) ≤ 0.0084**.

So the proven band is [−1, 2.91], the observed band is about ±1 %, and the whole conjecture is the claim that ρ never touches the floor −1. Every known method loses control of ρ at individual n. It controls ρ only on average, and §D4 shows why averages of the usual kind can never exclude one bad n.

---

## A. Research objective

1. State S01's target (MAR⁻, S01 §C O6 and §I) precisely, and find out what it is equivalent to.
2. Measure the minor-arc residual on real data at several major-arc levels P, and test S01's L² heuristic (O1).
3. Try further proof routes and record exactly where each stops.

## B. Established results used

- **B1. Major arcs under GRH (standard).** For q ≤ P, (a, q) = 1 and α = a/q + β,
  S(a/q + β) = (μ(q)/φ(q))·v(β) + O(q^{1/2}(1 + |β|N) N^{1/2} (log N)²), where v(β) = Σ\_{m≤N} e(mβ).
  This follows by expanding in Dirichlet characters mod q, using |τ(χ)| ≤ √q, GRH in the form Σ\_{p≤x} χ(p) log p = δ\_χ x + O(x^{1/2} log²(qx)), and partial summation. It is the standard GRH input to the circle method (Vaughan 1997, [G4]).
  GRH for Dirichlet L-functions is now a Lean-certified theorem with human review pending (S01 §B3; spot-checked [G3]).
- **B2. Upper bound for Goldbach representations (theorem).** Let G(N) = #{(p₁, p₂) : 2 < p₁, p₂ < N, p₁ + p₂ = N}. Then G(N) ≤ (C* + ε) C₂ N/(log N)² ∏\_{p|N, p>2} (p−1)/(p−2).
  - The known values of C* are: 8 classically (sieve plus Bombieri–Vinogradov), 7.8342 (Chen 1978), and 7.8209 (Wu 2004). Hardy–Littlewood predict C* = 2 [G1, G2].
  - Since R(N) ≤ (log N)²(G(N) + 2), this gives R(n) ≤ (3.9105 + ε)𝔖(n)n for large even n, that is, **ρ(n) ≤ 2.9105 + ε**.
- **B3. Parity (Selberg).** Sieve bounds are attained by the sets {n : Ω(n) even} and {n : Ω(n) odd} (S01 §D3; Wu's remark in [G2]). So sieve-only upper bounds for primes stay at least twice the truth.
- **B4. Schnirelmann (1930).** An upper-bound sieve plus Cauchy–Schwarz shows that the numbers p + q have positive density (textbook form in Nathanson [G5]).

## C. New observations (each labelled)

- **C1 · Proven lemma (correction to S01).** S01 defines B(n) = R(n) − 𝔖(n)J(n) and MAR⁻ as B(n) ≥ −(1−δ)𝔖(n)J(n). That inequality *is* R(n) ≥ δ𝔖(n)J(n). No GRH and no major/minor split enters, so "GRH + MAR⁻ ⇒ Goldbach" (S01 §I.1) overstates GRH's role. See §D3 for the version with a real split.
- **C2 · Conditional result (GRH); derivation sketch (§D1).** At P = N^{1/5}, the major-arc integral satisfies R\_𝔐(n) = 𝔖(n)n + O(N^{9/10}(log N)²) *uniformly* for even n ∈ (N/2, N].
- **C3 · Proven lemma (§D2), with numerics; audit of S01 §D1.** |𝔖(n) − 𝔖(n, P)| ≤ C·d(n)·(n/φ(n))/P. Uniformity in n therefore needs P to beat the divisor function.
  - That holds at P = N^θ, but not for all n at Siegel–Walfisz level P = (log N)^B.
  - Example: n = 38,798,760 = 2³·3·5·7·11·13·17·19, with 𝔖(n) = 5.784. At P = 10, 𝔖(n, 10) = 3.667, only 63 % of 𝔖(n), and the minor arcs carry **+2.11·n, 37 % of R(n)**.
- **C4 · Computational observation.** The major-arc share of ∫₀¹|S|² matches the prediction Σ\_{q≤P} μ²(q)/φ(q)·(1 − q/(π²P))·N/Σ\_{p≤N} log²p.
  - Measured vs predicted: 0.2083 vs 0.2080 at P = 10, 0.3411 vs 0.3413 at P = 100, 0.4831 vs 0.4782 at P = 1000.
  - S01's O1 heuristic is therefore quantitatively right: the minor arcs keep 52–79 % of the L² mass.
- **C5 · Computational observation (the headline).** The worst-case ratio max\_n |R\_𝔪(n)| / ∫𝔪|S|² over n ∈ (2²⁵, 2²⁶] is 0.150, 0.087, 0.043, 0.019 and 0.0067 at P = 10, 30, 100, 300 and 1000. Meanwhile ∫𝔪|S|² is between 8.8N and 13.5N, while the smallest main term is 0.66N.
- **C6 · Computational observation.** At small P the "minor-arc residual" is mostly deterministic arithmetic, not noise.
  - The correlation between R\_𝔪(n) and the singular-series tail (𝔖(n) − 𝔖(n, P))·n is 0.997 at P = 10, 0.989 at P = 100, and 0.626 at P = 1000.
  - After removing that tail, what is left lies within ±0.77 % of the main term at P = 1000.
- **C7 · Computational observation.** The major-arc part alone is comfortably positive: R\_𝔐(n)/n ≥ 1.306 for every n in the block and every P tested. R\_𝔪(n) takes both signs, negative for 42–57 % of n depending on P. All the danger is in R\_𝔪.
- **C8 · Computational observation.** ρ(n) is not correlated with 𝔖(n): the correlation is −4×10⁻⁵ on (2²⁵, 2²⁶], so the singular series captures the arithmetic of n to this precision.
  - min ρ over the dyadic block (2^j, 2^{j+1}] rises steadily, from −0.107 at j = 15 to −0.0095 at j = 25 (table F1). No drift toward −1.
  - |R(n) − 𝔖(n)n| ≤ 7.3·√n·log n for every even n in (2¹², 2²⁶].
  - The standard deviation of (R − 𝔖n)/√n grows from 6.4 to 18.1 across these blocks, roughly like (log n)^{1.5} on this range. This is consistent with the conjectured O(n^{1/2+ε}) error and proves nothing.
- **C9 · Computational observation.** n = 60,119,912 needs the largest least Goldbach prime below 10⁸ (1093; S01 §F). Its total count is unremarkable: ρ = −0.0021, about 1.5 standard deviations below 0. "Hard for the smallest prime", a local property, and "few representations", a global one, are different phenomena.
- **C10 · Proven lemma (folklore) + unverified conjecture (§D4).** Fourth-moment criterion: if Σ\_{N/2<n≤N} ρ(n)⁴ < 1 for all large N, then Goldbach holds for all large n. The sum is 2.5×10⁻⁴ at N = 2²⁶.
- **C11 · Known result, rediscovered (§D5).** Upper bound (B2) plus the first moment give a positive proportion of Goldbach numbers. This is Schnirelmann's route, and it is capped below 100 %.

## D. Formal derivations

### D1. Lemma S2.1 (uniform major arcs under GRH) — sketch

*Assume* GRH for all Dirichlet L-functions. Let P = N^{1/5} and 𝔐 = ⋃\_{q≤P} ⋃\_{(a,q)=1} {α : ‖α − a/q‖ ≤ P/(qN)}. The arcs are disjoint because 2P² < N. *Then*, uniformly for even n with N/2 < n ≤ N,

  R\_𝔐(n) := ∫\_𝔐 S(α)² e(−nα) dα = 𝔖(n)·n + O(N^{9/10}(log N)²).

*Sketch.*
1. By B1 with |β| ≤ P/(qN), S = M + Δ, where M = (μ(q)/φ(q))v(β), |M| ≤ N/φ(q), and Δ ≪ P q^{−1/2} N^{1/2}(log N)².
2. |S² − M²| ≤ Δ(2|M| + Δ). Integrate over each arc, whose length is 2P/(qN), and sum over a and q ≤ P. The total is ≪ Σ\_q φ(q)(P/(qN))(ΔN/φ(q) + Δ²) ≪ P²N^{1/2}(log N)²Σ\_q q^{−3/2} + P³(log N)⁴Σ\_q φ(q)/q² ≪ P²N^{1/2}(log N)² + P³(log N)⁵.
3. Summing the approximant over a produces the Ramanujan sum c\_q(n), so the main part is Σ\_{q≤P} μ(q)²c\_q(n)φ(q)^{−2}∫\_{|β|≤P/(qN)} v(β)² e(−nβ) dβ.
   - The β-integral equals (n − 1) + O(qN/P). This is because ∫\_{−1/2}^{1/2} v²e(−nβ) = n − 1 for 2 ≤ n ≤ N + 1, and |v(β)| ≤ 1/(2‖β‖).
   - Hence the main part is (n − 1)𝔖(n, P) + O((N/P)Σ\_{q≤P} μ²(q)|c\_q(n)|q/φ(q)²) = (n − 1)𝔖(n, P) + O(N^{1+ε}/P).
4. By Lemma S2.2, 𝔖(n, P) = 𝔖(n) + O(N^ε/P).

With P = N^{1/5}, every error term is O(N^{9/10}(log N)²) = o(N), while 𝔖(n)n ≥ 2C₂·N/2 = C₂N. ∎

*Status:* **Conditional result (GRH).** It is standard in substance. This sketch was written for this session: constants are not tracked, and it has **not been checked line by line against a textbook**. That check is the next task (§I).

### D2. Lemma S2.2 (tail of the binary singular series) — proof

Let 𝔖(n, P) = Σ\_{q≤P} μ(q)²c\_q(n)/φ(q)². For even n and P ≥ 1, there is an absolute constant C with |𝔖(n) − 𝔖(n, P)| ≤ C·d(n)·(n/φ(n))/P.

*Proof.*
1. For squarefree q, c\_q(n) = μ(q/d)φ(d) with d = (q, n). Write q = dr. Then (r, n) = 1 and φ(q) = φ(d)φ(r), so |μ(q)²c\_q(n)/φ(q)²| = 1/(φ(d)φ(r)²).
2. The series converges absolutely (to the Euler product 𝔖(n)), and |𝔖(n) − 𝔖(n, P)| ≤ Σ\_{d|n} φ(d)^{−1} Σ\_{r>P/d} μ(r)²/φ(r)².
3. We have Σ\_{r>y} 1/φ(r)² ≤ C₀ min(1, 1/y), because (r/φ(r))² has bounded mean value; apply partial summation.
4. Hence the tail is ≤ C₀Σ\_{d|n}(1/φ(d))·(d/P) = (C₀/P)Σ\_{d|n} d/φ(d) ≤ C₀·d(n)·(n/φ(n))/P, since d/φ(d) ≤ n/φ(n) for d | n. ∎

*Status:* **Proven lemma** (elementary; a known type of estimate). *Consequence:* this bound is uniform in n only if P grows faster than d(n)·log log n. d(n) exceeds every fixed power of log n infinitely often, so the Siegel–Walfisz level P = (log N)^B does not give uniformity for all n this way. C3 shows the effect is real at small P.

### D3. Lemma S2.3 (what MAR⁻ is equivalent to) — proof

Assume GRH. Split R = R\_𝔐 + R\_𝔪 at P = N^{1/5}, with N = 2^{⌈log₂ n⌉}, so that N/2 < n ≤ N. For 0 < δ < 1, define:
- **(QG\_δ)** R(n) ≥ δ𝔖(n)n for all large even n.
- **(MAR⁻\_δ)** R\_𝔪(n) ≥ −(1−δ)𝔖(n)n for all large even n.

Then MAR⁻\_δ ⇒ QG\_{δ−ε} and QG\_δ ⇒ MAR⁻\_{δ−ε} for every ε > 0.

*Proof.* By Lemma S2.1, R\_𝔐(n) = (1 + o(1))𝔖(n)n uniformly. Add this to, or subtract it from, the hypothesis. ∎

*Reading.* Under GRH, MAR⁻ **is** quantitative Goldbach. QG\_δ for some δ > 0 implies Goldbach for all large n, but it is logically stronger. The upper side, ρ ≤ 2.91, is already a theorem (B2), so only the lower side is open. *Status:* **Conditional result (GRH)**, resting on Lemma S2.1.

### D4. Lemma S2.4 (moment criteria) — proof, and why it fails

Take any finite set I of even n and any k ≥ 1. Then #{n ∈ I : n is not p + q} ≤ #{n ∈ I : |ρ(n)| ≥ 1} ≤ Σ\_{n∈I}|ρ(n)|^{2k}.

*Proof.* If n is not p + q, then R(n) = 0, so ρ(n) = −1. The second inequality is Markov's. ∎ *(Proven lemma; folklore.)*

- **k = 1 (variance; Chebyshev).**
  - On I = (2²⁵, 2²⁶], Σρ² = **34.86**; on (2¹⁵, 2¹⁶] it is 9.82. So the bound is useless, and it gets worse as N grows.
  - Heuristic reason: if |R(n) − 𝔖(n)n| is typically about √n (log n)^c, then Σ\_I ρ² ≍ #I·(log N)^{2c}/N ≍ (log N)^{2c} → ∞.
  - *Even exact knowledge of the variance can never exclude a single exception.* This is the structural reason the exceptional-set theorems (S01 §B2) stop at "almost all".
  - *(Failed approach; computational observation + heuristic.)*
- **k = 2 (fourth moment; Markov).**
  - Σρ⁴ = **2.5×10⁻⁴** on (2²⁵, 2²⁶] and 2.1×10⁻² on (2¹⁵, 2¹⁶]. The same heuristic gives ≍ (log N)^{4c}/N → 0.
  - So **M4**, the statement "Σ\_{N/2<n≤N} ρ(n)⁴ < 1 for all large N", would prove Goldbach for all large n. At N = 2²⁶ it holds with a margin of about 4000.
  - *Why it is out of reach:*
    - (i) M4 implies binary Goldbach for all large n. That is not known to follow from GRH (S01 §B3), so M4 is not known even under GRH.
    - (ii) Σ\_I R(n)^j counts 2j-tuples of primes with p₁ + p₂ = p₃ + p₄ = ⋯ ∈ I, and it has size ≍ N^{j+1}. M4 needs a signed combination of these counts, for j ≤ 4, to be accurate to O(N⁴), which is relative precision 1/N.
    - Green–Tao-type theorems give asymptotics for such systems only up to relative error o(1). The systems are of finite complexity, since the forms x₁, n − x₁, x₂, n − x₂, … are pairwise independent; that check is mine and not taken from a source.
  - *(Failed approach with known tools; M4 itself is an unverified conjecture.)*

### D5. Lemma S2.5 (positive proportion from the upper bound) — proof

Let I be the set of even n in (N/2, N] and A = {n ∈ I : R(n) > 0}.
- By the prime number theorem, Σ\_I R(n) = (3/8 + o(1))N².
- The mean of 𝔖 over even n is 2: the mean of ∏\_{p|n, p>2}(p−1)/(p−2) over even n is ∏\_{p>2}(1 + 1/(p(p−2))) = 1/C₂ (measured: 1.99999992 on the block). So Σ\_I 𝔖(n)n = (3/8 + o(1))N².
- By B2, Σ\_I R = Σ\_A R ≤ (3.9105 + ε)Σ\_A 𝔖(n)n, so Σ\_A 𝔖(n)n ≥ (0.2557 − o(1))Σ\_I 𝔖(n)n.
- Since Σ\_I 𝔖(n)² ≪ N, Cauchy–Schwarz gives #A ≫ N. ∎

*Failure point.* The method gives up a fraction of the mass that depends on the upper constant. Even an ideal constant 1 + ε would leave an exceptional set of relative size O(ε): "almost all", never "all". Sieve constants cannot go below twice the truth anyway (B3). *Status:* **Established (Schnirelmann's method, modern form)**; a **failed approach** as a route to every n.

### D6. The numerical method

- R(n) = (1/M)Σ\_k Ŝ(k)² e(nk/M) exactly for 1 ≤ n < 2N, on ℤ/Mℤ with M = 2N = 2²⁷. Here Ŝ is the discrete Fourier transform of a(m) = log m·[m prime, m ≤ N]. One real FFT of length M plus one inverse gives R(n) for every n at once, in time O(M log M).
- Exact integer counts r(n) come from the same construction with the prime indicator. Their maximum rounding error is 7×10⁻¹⁰, so every r(n) is recovered exactly.
- The discrete circle method puts bin k on a major arc if |k/M − a/q| ≤ P/(qN) for some q ≤ P with (a, q) = 1. The split R = R\_𝔐 + R\_𝔪 is exact on ℤ/Mℤ; it is a discretisation of the continuous one, and arcs at q near P are only a few grid points wide.
- 𝔖(n, P) is computed from c\_q(n) = Σ\_{d|(q,n)} d·μ(q/d), so that 𝔖(n, P) = Σ\_{d≤P, d|n} coef(d).

---

## Attempt log (Session 2)

| # | Attempt | What it gives | Exact failure point | Status |
|---|---|---|---|---|
| T1 | Make S01's target MAR⁻ precise | Lemma S2.3: MAR⁻ ⟺ quantitative Goldbach (under GRH at P = N^{1/5}; with no hypothesis in S01's own wording) | A restatement, not a reduction | Conditional result (GRH); corrects S01 |
| T2 | Second moment (Chebyshev) | Exceptional-set bounds only | Σρ² over a dyadic block is ≫ 1 and grows (9.8 → 34.9 from 2¹⁶ to 2²⁶), so one exception can never be excluded | Failed approach |
| T3 | Fourth moment (Markov) | Would give Goldbach for all large n | Needs 8-prime counts to relative precision 1/N; implies Goldbach, so not known even under GRH | Failed approach; M4 is an unverified conjecture (numerically true with margin ≈ 4000 at 2²⁶) |
| T4 | Upper-bound sieve + first moment | A positive proportion of even n are p + q | Capped by the upper-bound constant, which parity keeps ≥ 2× the truth | Established (Schnirelmann); failed as a route to every n |
| T5 | Elementary ideas: induction n → n+2; Bertrand's postulate; pigeonhole on π(n) ≈ n/log n; "R(n) grows, so it cannot be 0" | — | n = p + q says nothing about n + 2 (q + 2 need not be prime). Bertrand gives a prime p ∈ (n/2, n) with no control of n − p. Pigeonhole needs density > 1/2, but primes have density ≈ 1/log n. Growth of the *average* of R says nothing about a single R(n) (the error behind non-accepted proofs, S01 §E) | Failed approach |

---

## E. Proof audit

**Corrections to S01.**
1. S01 §D1 says that at Siegel–Walfisz level the major arcs give R\_𝔐(n) = 𝔖(n)n(1 + o(1)) "for *every* even n". The standard argument does not give this for n with many divisors: the singular-series tail carries a factor d(n) (Lemma S2.2), and the data show a 37 % effect at P = 10 (C3). Correct versions:
   - uniform under GRH at P = N^{1/5} (Lemma S2.1); or
   - unconditional (Siegel–Walfisz level) for the n whose divisor count d(n) is small compared with P.
   Whether R\_𝔐(n) ≍ 𝔖(n)n still holds for *every* n at P = (log N)^B is **not settled here** (open audit item).
2. S01 §O6/§I: "Together with GRH, this is exactly what a proof needs." As S01 defines B(n), MAR⁻ *is* quantitative Goldbach, and GRH plays no role (C1). With a real split, GRH supplies uniform major arcs and MAR⁻ ⟺ QG (Lemma S2.3). So the reduction proposed in S01 §I.1 is worth writing out, because it isolates the one-sided nature, but it must not be counted as progress toward a proof.

**Audit of this session.**
- Lemma S2.1 is a sketch, not checked against a written source. Lemmas S2.2–S2.5 are short and complete.
- The finite-complexity remark in D4(ii) is my own check.
- Every numerical statement concerns n ≤ 2²⁶ only. It is a finite computation that proves nothing about larger n, and it adds no new verified range.
- Quantifiers: no statement here passes from "on average" or "in the data" to "for all n".
- Floating point: R(n) agrees with direct summation to a relative error of 3.3×10⁻¹⁰ at 23 points, and Parseval holds to 3×10⁻¹⁴. Counts r(n) are exact.

## F. Computational evidence

**Reproduce:** `python3 -I goldbach/python/residual_probe.py 67108864 <outdir> 10 30 100 300 1000`. It takes 32 s on 2 cores, with a peak of about 4 GB of RAM. Output: `stdout.txt` and `summary.json`; environment in `environment.txt`.

**Checks built into the run.**
- Every even n in [4, 2²⁶] has r(n) > 0. This is an independent method (FFT) from the S01 scan, and it agrees.
- All seven S01 table values G(n) are reproduced exactly (6, 28, 127, 810, 5402, 38807, 294266).
- At 23 points, r(n) equals direct counting exactly.

**F1. The normalised residual ρ(n) by dyadic block** (even n only; the last column bounds |R − 𝔖n| using the lower end of each block).

| block of n | even n | min ρ | at n = | max ρ | std ρ | max abs(R − 𝔖n) / (√n·log n) |
|---|---:|---:|---:|---:|---:|---:|
| (2^12, 2^13] | 2,048 | -0.1944 | 5,948 | 0.1186 | 4.45e-02 | ≤ 3.54 |
| (2^13, 2^14] | 4,096 | -0.2031 | 9,602 | 0.1215 | 3.52e-02 | ≤ 4.41 |
| (2^14, 2^15] | 8,192 | -0.1269 | 26,054 | 0.1087 | 2.76e-02 | ≤ 3.70 |
| (2^15, 2^16] | 16,384 | -0.1067 | 33,038 | 0.0923 | 2.22e-02 | ≤ 4.05 |
| (2^16, 2^17] | 32,768 | -0.0877 | 82,022 | 0.0684 | 1.72e-02 | ≤ 4.24 |
| (2^17, 2^18] | 65,536 | -0.0811 | 144,128 | 0.0595 | 1.32e-02 | ≤ 4.95 |
| (2^18, 2^19] | 131,072 | -0.0542 | 285,368 | 0.0503 | 1.02e-02 | ≤ 5.25 |
| (2^19, 2^20] | 262,144 | -0.0456 | 530,822 | 0.0393 | 7.79e-03 | ≤ 5.66 |
| (2^20, 2^21] | 524,288 | -0.0340 | 1,070,684 | 0.0298 | 5.93e-03 | ≤ 6.01 |
| (2^21, 2^22] | 1,048,576 | -0.0269 | 2,357,948 | 0.0243 | 4.48e-03 | ≤ 5.91 |
| (2^22, 2^23] | 2,097,152 | -0.0201 | 6,051,632 | 0.0194 | 3.36e-03 | ≤ 6.14 |
| (2^23, 2^24] | 4,194,304 | -0.0163 | 8,930,354 | 0.0146 | 2.52e-03 | ≤ 6.79 |
| (2^24, 2^25] | 8,388,608 | -0.0121 | 19,171,298 | 0.0106 | 1.89e-03 | ≤ 6.78 |
| (2^25, 2^26] | 16,777,216 | -0.0095 | 34,070,558 | 0.0084 | 1.41e-03 | ≤ 7.24 |

**F2. Discrete circle method on n ∈ (2²⁵, 2²⁶]** (N = 2²⁶; the smallest main term 𝔖(n)n is 0.66N). "Tail" means (𝔖(n) − 𝔖(n, P))·n, and "cancellation" means max\_n abs R\_𝔪(n) divided by the minor-arc L² mass.

| P | major-arc measure | L² share on major arcs: measured | predicted | minor-arc L² mass / N | max abs R\_𝔪(n) / n | cancellation | R\_𝔪(n)/(𝔖(n)n) range | corr(R\_𝔪, tail) | (R\_𝔪 − tail)/(𝔖(n)n) range | 𝔖(n,P)/𝔖(n) range |
|---:|---:|---:|---:|---:|---:|---:|---|---:|---|---|
| 10 | 1.9e-06 | 0.2083 | 0.2080 | 13.47 | 2.1116 | 0.1503 | [-0.1374, 0.3651] | 0.997 | [-0.0215, 0.0324] | [0.634, 1.120] |
| 30 | 1.7e-05 | 0.2714 | 0.2715 | 12.40 | 1.1252 | 0.0866 | [-0.0807, 0.1945] | 0.996 | [-0.0130, 0.0194] | [0.804, 1.071] |
| 100 | 1.8e-04 | 0.3411 | 0.3413 | 11.21 | 0.5107 | 0.0435 | [-0.0495, 0.0883] | 0.989 | [-0.0089, 0.0104] | [0.910, 1.047] |
| 300 | 1.6e-03 | 0.4074 | 0.4072 | 10.09 | 0.1941 | 0.0188 | [-0.0217, 0.0342] | 0.929 | [-0.0080, 0.0082] | [0.966, 1.018] |
| 1000 | 1.8e-02 | 0.4831 | 0.4782 | 8.80 | 0.0626 | 0.0067 | [-0.0108, 0.0112] | 0.626 | [-0.0075, 0.0077] | [0.989, 1.008] |

**F3. Four individual n** (R\_𝔐 and R\_𝔪 from the discrete split).

| n | 𝔖(n) | R(n)/n | P | 𝔖(n,P) | R\_𝔐(n)/n | R\_𝔪(n)/n |
|---|---:|---:|---:|---:|---:|---:|
| 38,798,760 = 2³·3·5·7·11·13·17·19 (largest 𝔖 in the block) | 5.7840 | 5.7774 | 10 | 3.6667 | 3.6658 | +2.1116 |
| | | | 100 | 5.2662 | 5.2667 | +0.5107 |
| | | | 1000 | 5.7219 | 5.7179 | +0.0595 |
| 67,108,864 = 2²⁶ (smallest 𝔖) | 1.3203 | 1.3212 | 10 | 1.3472 | 1.3490 | −0.0278 |
| | | | 100 | 1.3176 | 1.3186 | +0.0026 |
| | | | 1000 | 1.3203 | 1.3202 | +0.0010 |
| 34,070,558 (smallest ρ in the block) | 1.3203 | 1.3078 | 10 | 1.3472 | 1.3499 | −0.0421 |
| | | | 100 | 1.3176 | 1.3157 | −0.0079 |
| | | | 1000 | 1.3203 | 1.3153 | −0.0075 |
| 60,119,912 (S01 least-prime record) | 1.3659 | 1.3630 | 10 | 1.3472 | 1.3403 | +0.0228 |
| | | | 100 | 1.3779 | 1.3766 | −0.0136 |
| | | | 1000 | 1.3655 | 1.3623 | +0.0007 |

**Moments on (2²⁵, 2²⁶]:** Σρ² = 34.857 and Σρ⁴ = 2.51×10⁻⁴. The mean of 𝔖 is 1.99999992, and corr(ρ, 𝔖) = −4.0×10⁻⁵.

**Limitations.** The range is tiny compared with 4×10¹⁸. FFT memory grows linearly, so going past about 2²⁷ here needs a segmented convolution. The discrete arcs differ from the continuous ones by discretisation. None of this is evidence about n > 2²⁶.

## G. Literature for this session (grades as in `literature/sources.yaml`)

| Ref | Source | Used for | Grade |
|---|---|---|---|
| G1 | D. R. Johnston, T. Trudgian, "An update on the Linnik–Goldbach problem", arXiv 2605.17825, §1.3 | C* = 8 (classical), 7.8342 (Chen 1978), 7.8209 (Wu 2004) | LOCATED (search snippet, 2027-01-02) |
| G2 | J. Wu, "Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2", arXiv 0709.3764 (*Acta Arith.* 2008); and Wu, arXiv 0705.1652 | D(N) ≤ 7.8209 Θ(N); Selberg's 1949 constant 16; the parity remark | LOCATED (search snippets) |
| G3 | Lean FRO and Mathlib Initiative certification of Alpöge's RH proof (21 Nov 2026); arXiv 2609.16048 §6.2 (GRH statements covered by the same verification); W. D. Banks, arXiv 2612.09198 (expository account) | GRH status | LOCATED (news and arXiv search results, 2027-01-02) |
| G4 | R. C. Vaughan, *The Hardy–Littlewood Method*, 2nd ed., Cambridge 1997 | B1; the check of Lemma S2.1 | UNVERIFIED (from memory) |
| G5 | M. B. Nathanson, *Additive Number Theory: The Classical Bases*, GTM 164, Springer 1996 (Shnirel'man–Goldbach theorem) | B4 | UNVERIFIED (from memory) |
| G6 | B. Green, T. Tao, "Linear equations in primes", *Ann. of Math.* 171 (2010); with Green–Tao–Ziegler (2012) and Green–Tao (2012) | D4(ii) | UNVERIFIED (from memory) |
| G7 | G. H. Hardy, J. E. Littlewood, *Partitio Numerorum III*, *Acta Math.* 44 (1923) | the prediction 𝔖(n)n | UNVERIFIED (via S01) |

## H. Status classification

| Item | Status |
|---|---|
| Lemma S2.1 (uniform major arcs at P = N^{1/5}) | Conditional result (GRH); sketch, not yet checked against a source |
| Lemma S2.2 (singular-series tail ≤ C d(n)(n/φ(n))/P) | Proven lemma (elementary; known type) |
| Lemma S2.3 (MAR⁻ ⟺ quantitative Goldbach) | Conditional result (GRH), via S2.1; in S01's own formulation, an identity |
| Lemma S2.4 (moment criteria) | Proven lemma (folklore) |
| M4 (Σ over dyadic blocks of ρ⁴ < 1 for large N) | Unverified conjecture (numerically true up to 2²⁶) |
| Lemma S2.5 (positive proportion) | Established (Schnirelmann's method) |
| C4–C9 and tables F1–F3 | Computational observation |
| "std of the error ≈ √n (log n)^{1.5}" and the moment heuristics in D4 | Heuristic |
| Routes T2, T3, T4, T5 as proofs of Goldbach | Failed approach (failure points in the attempt log) |
| Binary Goldbach | Unverified conjecture (open) |

## I. Next research objective (single)

**The obstacle is unchanged, but now stated exactly.** It is a pointwise lower bound R(n) ≥ δ𝔖(n)n. Equivalently, under GRH, it is MAR⁻ at level N^{1/5}; it would also follow from the fourth-moment bound M4.

**Next task (small and checkable):** audit Lemma S2.1 line by line against a textbook treatment (Vaughan 1997 [G4], or Davenport's *Multiplicative Number Theory*). Then either upgrade it to a checked lemma or record the gap. S01's reduction and this session's equivalence both rest on it. The size fits around JEE preparation. Optional after that: extend the F1 table past 2²⁷ with a segmented convolution, and track whether Σρ⁴ keeps falling like (log N)^{4c}/N.
