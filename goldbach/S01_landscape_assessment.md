> **Provenance.** Goldbach track, Research Session 1 (S01), 2027-01-02. Produced by an automated research task (Claude, Anthropic) from Arul's research directive ([`DIRECTIVE.md`](DIRECTIVE.md)) and copied here unchanged apart from Markdown escaping. The numbered source list at the end is the one the task returned; the `[n]` marks in the text refer to it.
> "Your computation (earlier in this conversation)" in §F means the chat session that produced this report; that computation is now reproducible from [`experiments/2027-01-02_S01_verify_scan/`](experiments/2027-01-02_S01_verify_scan/).
> **Not reviewed by a human.** The sources were gathered automatically and none has been opened and read for this repository (grade UNVERIFIED in the sense of `literature/sources.yaml`). One exception: the Lean/Mathlib certification of the Riemann Hypothesis (§B3) was spot-checked against news and arXiv search results on 2027-01-02 (grade LOCATED).
> **Corrections:** Session 2 ([`S02_minor_arc_residual.md`](S02_minor_arc_residual.md), §E) qualifies two statements below: the major-arc claim in D1 ("for *every* even n" at Siegel–Walfisz level) and the role of GRH in O6/I.

# The Strong (Binary) Goldbach Conjecture: A Landscape Assessment (Research Session 1, as of 2 January 2027)

No rigorous proof of the strong Goldbach conjecture exists as of January 2027, and I could not build one in this session. Every known method breaks down at one specific, nameable step: the pointwise minor-arc integral in the circle method, or equivalently the parity barrier in sieve theory. So the honest result of this session is a precise map of that gap, not a proof. This is the outcome your directive asks for when the mathematics does not support a proof (principles 7–8 and Section 10).

**TL;DR**
- **Status:** Binary Goldbach remains open. It is verified for every even n ≤ 4×10^18 (Oliveira e Silva–Herzog–Pardi, *Math. Comp.* 2014). It is also known for "almost all" even n: unconditionally, at most O(X^0.709) exceptions up to X (Zhao, arXiv preprint 2025, refining Pintz's X^0.72). Granting the Lean-certified proof of GRH for Dirichlet L-functions announced by Alpöge in November 2026, the classical Hardy–Littlewood/Goldston bound E(X) ≪ X^{1/2}(log X)^3 becomes unconditional. Even so, GRH alone is not known to imply Goldbach for any single large n.
- **The obstacle:** For binary problems, the minor arcs carry L² mass of order N log N. That is larger than the main term 𝔖(n)n, so absolute-value estimates fail, whatever pointwise bound one has. Sieve methods hit Selberg's parity barrier; this is why Chen's theorem (p + P₂, now claimed for every even N ≥ 4 in a 2026 preprint) stops one prime factor short. A 2026 Li–Liu preprint proves Goldbach for all large even N assuming GRH plus a new, unproven spectral "Hypothesis S". It is a conditional result, not a proof.
- **Recommendation:** Do not attempt a full proof. Your next single objective is the one-sided pointwise lower bound for the "minor-arc residual" of R(n): show that R(n) − (major-arc main term) ≥ −(1−δ)𝔖(n)n for all large even n. Together with GRH, this is exactly what a proof needs. Study it rigorously (the reduction) and computationally (extend your 10^8 sieve), and treat every claimed "proof" as a claim until it passes the audit in Section E.

---

## How to read this report (teacher's note)

Think of this like a JEE problem where you first find out *why* the obvious method fails before you try anything else. Three ideas carry the whole report:

1. **Counting with waves (circle method).** Write S(α) = Σ\_{p≤N} (log p) e(pα), where e(x) = e^{2πix}. Orthogonality (∫₀¹ e(kα) dα = 1 if k = 0, else 0) gives R(n) = ∫₀¹ S(α)² e(−nα) dα. This is the weighted count of prime pairs with p + q = n. The trick is to split [0,1] into "major arcs" (α near fractions a/q with small q), where primes behave predictably, and "minor arcs" (everything else).
2. **Sieving (Eratosthenes, upgraded).** Remove multiples of small primes from the set {n − p}. What survives has no small factors, but sieve information alone cannot tell "one large prime factor" from "two large prime factors." That blind spot is the parity problem.[1]
3. **Statistics vs. certainty.** Many methods prove that Goldbach holds for *almost every* n. The conjecture needs *every* n. Passing from "almost all" to "all" is where every approach has failed.

---

## A. Research objective

Session question: which parts of the statement ∀n ∈ 2ℤ, n > 2, ∃p, q ∈ ℙ: n = p + q are already established, which are conditional, and where exactly does each known method fail? The aim is to identify the single most promising, well-posed sub-problem for the next session.

---

## B. Established results (what is actually proven)

I group results by strength. The label "2026 preprint" means not peer-reviewed; Section H assigns a formal status to each.

### B1. Statements about every (or every large) integer, but weaker than binary Goldbach

- **Vinogradov (1937):** Every sufficiently large odd N is a sum of three primes, with r₃(N) ~ 𝔖₃(N)N²/(2 log³N).[2] The threshold was originally ineffective. The proof uses the circle method plus Vinogradov's minor-arc bound for S(α).
- **Helfgott (2013): ternary Goldbach.** Every odd n > 5 is a sum of three primes[3] (arXiv 1205.5252, 1305.2897, 1312.7748).[4] It combines explicit minor- and major-arc estimates valid for all n ≥ 10^27 (arXiv 1312.7748; the earlier arXiv 1305.2897v1 worked from n ≥ 10^30) with the Helfgott–Platt numerical verification to 8.875×10^30 (*Experiment. Math.* 22, 2013).
  - Publication status: the book *The ternary Goldbach problem* was accepted by *Annals of Mathematics Studies* in 2015. Helfgott chose a major rewrite and another round of refereeing, and his publications page still lists it as "to appear."[5][6]
  - In November 2026, *Quanta Magazine* reported that the proof had been formally verified in Lean as of 10 November 2026. That formalization keeps two published finite computations as explicit hypotheses.[7][8]
  - The mathematical community treats it as a theorem.[4]
- **Consequences for even numbers.**
  - Ramaré (*Ann. Sc. Norm. Pisa* 22, 1995): every even integer is a sum of at most 6 primes.[9][10]
  - Helfgott's theorem upgrades this to at most 4.[10] Check: 4 = 2+2, 6 = 3+3, 8 = 3+5; for even n ≥ 10, n − 3 is odd and > 5, hence a sum of three primes, so n = 3 + (three primes).[11]
  - Note the logical direction: strong Goldbach ⇒ weak Goldbach, but *not* conversely.[3] Helfgott's proof says nothing about two primes.[10]
- **Chen (announced in *Kexue Tongbao* 17 (1966), 385–386; full proof *Sci. Sinica* 16, 1973, 157–176).** Every sufficiently large even N can be written N = p + P₂, where P₂ has at most two prime factors.[12][13] Quantitatively, D\_{1,2}(N) ≥ 0.67·C(N)·N/log²N, where C(N) = ∏\_{p>2}(1 − 1/(p−1)²)·∏\_{p|N, p>2}(p−1)/(p−2).
  - The constant 0.67 was raised successively to 0.689 (Halberstam–Richert), 0.754 and 0.81 (Chen), 0.828 (Cai–Lu), 0.836 (Wu, *Acta Arith.* 114, 2004), 0.867 (Cai) and 0.899 (Wu, "Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2", *Acta Arith.* 131, 2008). Runbo Li (arXiv 2405.05727, *Mathematical Reports* 2026) claims D\_{1,2}(N) ≥ 1.9728·C(N)N/log²N, described as "a 119% refinement of Wu's prior record 0.899".
  - For comparison, Hardy–Littlewood predict D\_{1,1}(N) ~ 2C(N)N/log²N for two primes.[14]
  - Original proofs are ineffective (Siegel–Walfisz).[15][16]
- **Explicit Chen.**
  - Yamada (arXiv 1511.03409, unpublished): exp(exp(36)).[17]
  - Bordignon–Johnston–Starichkova corrected and improved this to every even N > exp(exp(32.7)) (*Int. J. Number Theory*, 2025).[18][19] They also show every even N ≥ 4 is p + (product of at most e^{29.3} primes).[20]
  - Bordignon–Starichkova (*Ramanujan J.* 64, 2024): exp(exp(15.85)) under GRH.[21]
  - Johnston–Starichkova: every even N ≥ 4 is p + (at most 395 primes), or 31 under GRH.[18]
- **Chen's theorem for every even N ≥ 4 (2026 preprint).** Li–Shen, arXiv 2612.02559 v2 (Dec 2026), claim every even N ≥ 4 is p + q or p + qr with q < r primes. They do this by pushing the explicit threshold down to the verified range (log(4×10^18) ≈ 42.83),[22][23] and the proof imports the announced Lean proof of GRH. An independent GRH-conditional version (log N ≥ 200) is on GitHub.[24] Status: unrefereed, conditional on accepting the GRH formalization.
- **Between Chen and Goldbach: "Proposition (1+a)" (2026 preprints).**
  - Li–Liu (arXiv 2606.05224): every large even N = p + rq, with r = 1 or prime and r ≤ q^{a−1}. They prove a = 1.9 unconditionally,[12] and a = 1.4 under Elliott–Halberstam. Here a = 2 is Chen's theorem and a = 1 is Goldbach.[12][14]
  - Follow-ups claim 1.748 (Chan, ineffective), 1.70845 (Zhu), and 1.699998 with the first explicit threshold E₇(14000) = a tower of seven 10s (Guo–Li–Luo–Shen–Yan, arXiv 2612.04463). The last paper also claims every even N ≥ 4 satisfies 1+1.9996.[12]
  - Status: these are preprints, but they are serious sieve work.
- **Linnik (1951 under GRH, 1953 unconditional):** every large even N is p₁ + p₂ + (at most K powers of 2).[25][26] Progress on K:

| Bound on K | Unconditional | Under GRH | Status |
|---|---|---|---|
| Heath-Brown–Puchta (2002) | 13 | 7 | published[27] |
| Pintz–Ruzsa (2003) | — | 7 | published[26] |
| Pintz–Ruzsa (*Acta Math. Hungar.*, 2020) | 8 | — | published[28] |
| Johnston–Trudgian (arXiv 2605.17825) | 7 | 6 | preprint; uses Maynard–Pandey–Radziwiłł[29] |
| Huixi Li–Zhixin Liu (arXiv 2610.15784) | 6 | 5 | preprint[30] |

  Powers of 2 are so sparse that this is "Goldbach up to a thin correction." But K = 0 is exactly the conjecture, and none of these methods reach it.[28]

### B2. "Almost all" results for the binary problem (the exceptional set)

Let E(X) = #{even n ≤ X : n is not p + q}.

| Year | Result | Hypothesis | Status |
|---|---|---|---|
| 1924 | E(X) ≪ X^{1/2+ε} (Hardy–Littlewood, *Partitio Numerorum V*) | GRH | published[31][32][33] |
| 1937–38 | E(X) ≪\_A X/(log X)^A (van der Corput, Chudakov, Estermann) | none | published[34][33] |
| 1972 | X·exp(−c√log X) (Vaughan) | none | published |
| 1975 | X^{1−δ}, some δ > 0, ineffective (Montgomery–Vaughan, *Acta Arith.* 27) | none | published[35][36][37] |
| 1989→2010 | δ = 0.05 (Chen–Liu), 0.086 (H. Li), 0.121, i.e. X^0.879 (W. C. Lu) | none | published[34][37] |
| 1992 | X^{1/2}(log X)^3 (Goldston) | GRH | published[38][33] |
| 2018 | X^0.72 (Pintz, arXiv 1804.09084; explicit-formula paper in *Acta Arith.* 210, 2023) | none | preprint, widely cited[31][39] |
| 2025 | X^0.709 (G. Zhao, arXiv 2511.05631) | none | preprint[37] |
| 2026 | X^{7/12+ε} (Pintz–Althöfer, arXiv 2610.15559) | any fixed zero-free half-plane Re s > θ₀ < 1 for all Dirichlet L | preprint[40] |

Notes on the table:
- **Pintz–Althöfer (2026).** The zero-free half-plane they need is supplied by OpenAI's "quasi-Riemann hypothesis" preprint (Re s > 7/8, 30 Sept 2026), or by the Alpöge GRH proof. Their paper also reports unpublished numerics down to exponent 0.684.[40]
- **Earlier exceptional-set exponents in perspective.** The 2026 preprint bound of X^{7/12+ε} would be far below the previously published unconditional exponent.

**Why even E(X) ≪ X^{1/2} is not Goldbach.** An exceptional-set bound says counterexamples are rare. It never says there are none,[41] because the method controls only an average: see the Bessel-inequality derivation in D2.

### B3. The conditional landscape in 2026 (handle with care)

- **GRH for Dirichlet L-functions.**
  - On 20 November 2026, Levent Alpöge released a Lean library of about 17 million lines proving RH and GRH for Dirichlet L-functions.[32][42]
  - On 21 November, the Lean FRO and Mathlib Initiative jointly certified that "both the statement and the proof of the Riemann Hypothesis are correct," checked against Mathlib's own statement with two independent tools.[43][44]
  - Independent kernel re-checks were reported (Sutherland, Rubinstein). Human-readable reconstruction and audit are still in progress.[32][44]
  - My classification: established by formal verification, with human review pending.
  - Consequence if accepted: every "under GRH" result above becomes unconditional.[32] That includes E(X) ≪ X^{1/2}(log X)^3,[38] K = 6 or 5 in Linnik's problem, and explicit Chen above exp(exp(15.85)).
  - **Crucially, no one knows how to derive binary Goldbach from GRH alone.** The Li–Liu authors state this explicitly.[45]
- **Li–Liu, "A conditional proof of the Goldbach conjecture"** (Shandong preprint 13 Nov 2026; Hexagon 2612.01076, 10 Dec 2026).[46][47]
  - Claim: GRH plus "Hypothesis S" gives ≫ 𝔖(N)N/log²N representations, for every sufficiently large even N.[45]
  - Hypothesis S: a certain quaternionic spectral function X\_N(q), built from the eigenvalues of a Hilbert–Schmidt operator T\_N encoding the Goldbach residual, has no zeros in Re q > 1 − η\_N.[45][48]
  - The authors themselves note: "GRH alone already gives a zero-free region for X\_N of the same form. Its width, however, falls short of that required by Hypothesis S."[49][48]
  - Status: conditional result, unrefereed. Hypothesis S is an unverified conjecture that encodes the needed cancellation.
  - An anonymous GitHub note claims the stronger "Hypothesis R" fails numerically at N ≈ 4–9×10^4.[50] That does not logically refute R as stated, since R is only claimed for sufficiently large N.

---

## C. New observations (all labelled; none is a proof)

**O1. An L² obstruction, quantified (standard mathematics, re-derived here).**
- Take major arcs of level P = N^θ. The major arcs then carry about θ·N log N of the total L² mass ∫₀¹|S|² = Σ(log p)² ~ N log N. This follows from ∫\_𝔐|S|² ≈ N·Σ\_{q≤P} μ²(q)/φ(q) ≈ N log P.
- So the minor arcs carry about (1−θ)N log N. That exceeds the main term 𝔖(n)n by a factor of about log N.
- Consequence: any argument that bounds |∫\_𝔪 S² e(−nα)| by ∫\_𝔪 |S|² must fail, *no matter how good the pointwise bound on S is*. The obstruction is L², not L^∞.[32]
- Status: folklore-level fact; my derivation is a heuristic-precision sketch, not a new theorem.

**O2. No local obstruction: Lemma L1 (proven; already known).**
- *Statement.* For every modulus q ≥ 1 and every even n, there exist a, b with gcd(a,q) = gcd(b,q) = 1 and a + b ≡ n (mod q).
- *Proof.*
  - For each prime ℓ | q: if ℓ = 2, choose a ≡ 1 (mod 2); then b = n − a is odd because n is even.
  - If ℓ ≥ 3, the residues to avoid are 0 and n (mod ℓ), at most 2 of ℓ ≥ 3 classes, so a valid a exists mod ℓ.
  - Lift from prime moduli to prime-power moduli (coprimality to ℓ^k depends only on the residue mod ℓ), then combine with the Chinese Remainder Theorem. ∎
- *Tests.* q = 3, n = 6: a = 1, b = 5 ≡ 2 works. q = 15, n = 10: a = 7, b = 3 fails (gcd(3,15) ≠ 1); a = 4, b = 6 fails; a = 2, b = 8 works. No counterexample exists, because of the proof.
- *Literature.* This is equivalent to positivity of the singular series 𝔖(n) for even n.
- *Significance.* Any counterexample to Goldbach would have to be global, not explained by congruences. This is also why congruence-based "proofs" cannot work.

**O3. Density alone cannot prove "every n" (standard example).**
- Let A = {primes ≡ 1 (mod 3)}. It has relative density 1/2 among primes (Dirichlet), yet A + A ⊂ {m ≡ 2 (mod 3)}, so it misses two-thirds of all even numbers.
- Hence any proof must use the *full* prime set in all residue classes. Purely density-based additive combinatorics (Approach C) cannot reach individual n.
- Status: standard, correct.

**O4. A heuristic for the least Goldbach prime (heuristic; my calibration against data).**
- Model: for fixed n, each small prime p gives "n − p prime" with probability about c(n)/log n. So one expects about log n primes to be tried, and the p-th prime is about log n·log log n.
- Taking the worst case over n ≤ X adds a factor of about log X. Prediction: max over n ≤ X of p\_min(n) ≈ C·log²X·log log X.
- At X = 10^8: log²X ≈ 339, log log X ≈ 2.9, giving about 990. This matches your computed worst case, 1093 at n = 60,119,912.
- At X = 4×10^18: log²X ≈ 1834, log log X ≈ 3.76, giving about 6900. Observed: 9781 at n = 3,325,581,707,333,960,528 (Oliveira e Silva–Herzog–Pardi records).[51]
- The order of magnitude fits, but this is a probabilistic model. Primes are not independent random events, so it gives no proof (see E, "independence").

**O5. Your Hardy–Littlewood comparison (computational observation).** Absolute deviations |G(n) − HL(n)|, with √HL(n) for comparison:

| n | deviation | √HL(n) |
|---|---|---|
| 100 | 1 | 2.6 |
| 1000 | 1 | 5.2 |
| 10^4 | 8 | 11.6 |
| 10^5 | 1 | 28.5 |
| 10^6 | 18 | 73.6 |
| 10^7 | 19 | 197 |
| 30,030,000 | 197 | 543 |
| 99,999,998 | 421 | 525 |

  - Every deviation is below √(main term). This is consistent with the conjectured square-root-size error, but it is only eight data points and proves nothing.

**O6. Proposed target (unverified conjecture): the one-sided minor-arc residual bound.**
- Let B(n) := R(n) − 𝔖(n)·J(n), where J(n) is the smooth main-term integral.
- *Hypothesis (MAR⁻):* for some δ > 0 and all large even n, B(n) ≥ −(1−δ)𝔖(n)J(n).
- Under GRH, the major-arc part is asymptotically exact. MAR⁻ would then give R(n) ≥ δ𝔖(n)J(n) > 0 for all large n.
- This is essentially the one-sided "Hypothesis A" in Ugail's December 2026 Research Square preprint,[32] and Li–Liu's Hypothesis S is a spectral sufficient condition for it.
- It is *not* a proof strategy by itself: it is at least as hard as Goldbach for large n. What it offers is the most precise and testable form of the obstacle.[32]

---

## D. Formal derivations

**D1. The circle-method identity.**
- Let S(α) = Σ\_{p≤N} (log p)e(pα). Then R(n) := Σ\_{p+q=n}(log p)(log q) = ∫₀¹ S(α)²e(−nα) dα for n ≤ N.
- Proof: expand S² as a double sum over (p, q), and integrate term by term (finite sums, so no interchange issue). By orthogonality, only pairs with p + q = n survive. ∎
- Split [0,1) = 𝔐 ∪ 𝔪. On 𝔐 (|α − a/q| ≤ P/(qN), q ≤ P), the Siegel–Walfisz theorem (or GRH) gives R\_𝔐(n) = 𝔖(n)n(1 + o(1)) for *every* even n. Here 𝔖(n) = 2C₂∏\_{p|n, p>2}(p−1)/(p−2) is Hardy–Littlewood's singular series (Conjecture A, *Partitio Numerorum III*, *Acta Math.* 44, 1923).

**D2. Ternary succeeds, binary fails: the exact mechanism.**
- *Ternary.* |∫\_𝔪 S³e(−Nα)| ≤ sup\_𝔪|S|·∫₀¹|S|² ≪ (N/(log N)^A)·N log N = o(N²). The main term has size N², so the problem is solved for every large N.[32] The key input is Vinogradov's bound |S(α)| ≪ (Nq^{−1/2} + N^{4/5} + (Nq)^{1/2})(log N)^4 for α near a/q. The N^{4/5} term was improved to N^{19/24} by Maynard–Pandey–Radziwiłł (arXiv 2608.14777, 2026 preprint).[40]
- *Binary.* The analogous bound is |∫\_𝔪 S²e(−nα)| ≤ ∫\_𝔪|S|² ≍ N log N. This does not beat the main term ≍ N, and there is no spare factor of S to take a supremum of (see O1).[32]
- *What one can do instead (exceptional set).* By Bessel's inequality, Σ\_{n≤N}|R\_𝔪(n)|² ≤ ∫\_𝔪|S|⁴ ≤ sup\_𝔪|S|²·∫₀¹|S|² ≪ N³/(log N)^{A}. So the number of n ≤ N with |R\_𝔪(n)| > εN is ≪ N/(log N)^{A}.
- This is the van der Corput–Chudakov–Estermann theorem,[33] and every later exceptional-set result refines this *averaged* estimate.[34] The quantifier is "for all but few n," never "for all n."

**D3. Parity barrier (precise form).**
- Sieve input ("Type I information") consists of the counts |A\_d| = #{a ∈ A : d | a} = g(d)X + r\_d, with Σ\_{d<D}|r\_d| small, for level D up to X^{1−ε}.
- Selberg's example: A± = {n ≤ x : λ(n) = ±1}, where λ is the Liouville function. Both sets have essentially the same Type I data up to level x^{1−ε}, yet A₊ contains no primes.
- Hence any argument using only Type I data returns lower bound 0 for primes in A. This is the "parity problem," as formalized in Friedlander–Iwaniec, *Opera de Cribro* (AMS Colloq. Publ. 57, 2010).[52][53]
- For Goldbach, A = {N − p : p < N}. Sieves give P₂ (Chen, via a "switching" upper-bound sieve), not P₁.
- Breaking parity requires Type II (bilinear) estimates Σ α\_m β\_k 1\_A(mk) in suitable ranges. This is what Friedlander–Iwaniec's asymptotic sieve (*Ann. of Math.* 148, 1998) adds to Bombieri's asymptotic sieve.[1][53]

**D4. Level of distribution.**
- Bombieri–Vinogradov: Σ\_{q≤x^{1/2}/(log x)^B} max\_{(a,q)=1}|π(x;q,a) − li(x)/φ(q)| ≪ x/(log x)^A. This gives "GRH on average" at level 1/2, and it is what makes Chen's theorem work.
- Elliott–Halberstam (conjectured: level 1 − ε) improves sieve outputs: Li–Liu's 1+1.4,[14] bounded gaps of 12 (Maynard).
- But both supply Type I information only, so by D3 neither implies binary Goldbach.[32] A strong independent check: even under EH, the twin-prime conjecture (also a binary, parity-blocked problem) is not known.

---

## Strategy table: Approaches A–E and their exact points of failure

| Approach | Best output achieved | Exact point of failure | Repairable with known tools? |
|---|---|---|---|
| **A. Circle method / exponential sums** | Every large odd N = three primes (Vinogradov); almost all even n (E(X) ≪ X^0.709 unconditional preprint; X^{1/2}(log X)^3 granting GRH) | Pointwise minor-arc integral ∫\_𝔪 S(α)²e(−nα)dα for *fixed* n. Its L² mass ≍ N log N exceeds the main term; no cancellation from e(−nα) is known for individual n | No. Sharper sup-bounds such as N^{19/24} only improve exceptional sets (D2, O1) |
| **B. Sieve methods** (Brun, Selberg, linear, weighted, Chen) | N = p + P₂ (Chen); r ≤ q^{0.7} refinements (2026 preprints); claimed for all N ≥ 4 (preprint) | Selberg parity barrier: Type I data cannot separate Ω(m) odd from Ω(m) even (D3) | Only with Type II input for the sequence N − p. Known parity-breakers (Friedlander–Iwaniec x²+y⁴; Heath-Brown x³+2y³, *Acta Math.* 2001) exploit algebraic norm-form structure that N − p lacks |
| **C. Additive combinatorics** (transference, Gowers norms) | Green–Tao (APs in primes); density versions of ternary results; almost-all binary results | Two-term sums Σf(m)g(n−m) = ∫ f̂ĝ e(−nα) are controlled only by L² norms, not by any Gowers uniformity norm; density arguments are blind to individual n (O3) | No. Linear-equation machinery needs "finite complexity" systems with enough variables; binary Goldbach for a fixed n is outside it |
| **D. Fourier analysis of R(n)** | Exact identity (D1); Parseval/Bessel averages; R(n) = 𝔖(n)n(1+o(1)) *on average* | Proving R(n) > 0 for each n needs the binary correlation Σ Λ(m)Λ(n−m). That is Hardy–Littlewood Conjecture A for k = 2, the problem itself, so the approach is circular | No. Reduces to A |
| **E. Hybrid** (analytic + sieve + computation + structure) | Global Chen (preprint) via explicit threshold plus 4×10^18 check; conditional Goldbach (Li–Liu: GRH + S) | No analytic theorem gives R(n) > 0 for *all* n > N₀, for *any* N₀, so no finite reduction exists. Combining components cannot exceed the strongest component | No, until A or B is fixed; then the Helfgott-style template applies |
| *(F. Spectral/operator, Li–Liu 2026)* | Goldbach for large N, conditional on GRH + Hypothesis S | Hypothesis S: the required spectral zero-free width is not provided by GRH (authors' own statement)[48] | Unknown; too new to assess |

**Finite reduction: what it would take.** Helfgott's template is: (i) an explicit theorem valid for n > N₀, plus (ii) a computation for n ≤ N₀. For binary Goldbach, step (i) does not exist in any form.
- If someone proved an explicit MAR⁻-type bound (O6) with constants, the threshold would have to come down to ≤ 4×10^18. Otherwise the computation would have to be extended, at roughly 782 CPU-years per 4×10^18 at 2012-era speeds.[51]
- For comparison, explicit thresholds currently achievable in this area are exp(exp(32.7)) (Chen, unconditional), exp(exp(15.85)) (Chen, GRH), and E₇(14000) (1+1.70).[12] Only the GRH-powered global-Chen preprint gets down to log N ≈ 42.8.[23]

---

## E. Proof audit (adversarial review of the whole landscape, and of common "proofs")

Checklist from Section 7 of your directive, applied:

- **Quantifier errors.** The most common fatal error. "For almost all n" (Bessel/Parseval, D2) is silently upgraded to "for all n." Every exceptional-set result is of the first kind.
- **Uncontrolled error terms.** This is the typical failure of non-accepted proofs such as K. A. Watanabe, "Definitive Proof of Goldbach's conjecture" (arXiv 1811.02415, math.GM, v7 2025, not withdrawn, not accepted). The pattern: write G(n) = (Hardy–Littlewood main term) + (error), estimate the error "on average" or empirically, then claim G(n) > 1 for n > 622.[54] The error is never bounded rigorously and uniformly in n, and bounding it *is* the open problem.
- **Invalid independence assumptions.** Heuristics like O4 treat "n − p is prime" as independent coin flips. Primes are deterministic, and correlations between them are exactly what Conjecture A asserts.
- **Unproven uniformity.** Siegel–Walfisz holds only for q ≤ (log N)^A, and its constants are ineffective (Siegel zeros).[55] GRH removes this for the major arcs only. It says nothing about pointwise minor-arc cancellation.
- **Circularity.** Any "bound" on Σ\_m Λ(m)Λ(n−m) that uses a pair-correlation input for primes assumes the conclusion.
- **Exceptional sets not eliminated.** An exceptional set with E(X) ≪ X^{θ} for any θ > 0 still allows infinitely many counterexamples.
- **Limit/sum interchange.** The exchange is legitimate in D1 (finite sums), but often abused in arguments with infinite singular series or zero sums where convergence is conditional.
- **The 2026 "AI-era" hazard.** November–December 2026 produced many unrefereed repositories and preprints (GitHub, Hexagon, Zenodo). Examples:
  - a claimed GRH-only proof "via the Li–Liu framework,"[56] which contradicts Li–Liu's own remark that GRH's zero-free width is insufficient;[56][48]
  - claimed exceptional-set exponents of 0.345 and 29/225 built on the Lean GRH.[57][58] These would be dramatic breakthroughs below the square-root barrier, yet there is no arXiv version and no expert endorsement.
  - My audit rule: treat these as claims until there is (a) an arXiv or journal version, (b) identifiable expert scrutiny, and (c) if formal, a statement-matching check against Mathlib definitions, in the style of the RH certification.
- **Audit of this report's own claims.** O4 and O5 are heuristic or numerical. O6 is an open hypothesis. L1 is proven but known. No step here claims Goldbach for even one new n beyond 4×10^18.

**Unresolved logical gaps (the complete list relevant to a proof):**
1. Pointwise lower bound for the binary minor-arc contribution (or an equivalent, e.g. MAR⁻ or Li–Liu's Hypothesis S).
2. Equivalently, parity-breaking Type II estimates for {N − p}.
3. Explicit constants small enough to meet the computational range, which is needed even after gap 1 is closed.
4. Human review of the GRH formalization. This is needed to rely on the GRH-based results, though not for any proof of Goldbach itself.

---

## F. Computational evidence

**Your computation (earlier in this conversation).**
- Method: a numpy Sieve of Eratosthenes up to 10^8, giving a boolean prime table.
  - Time O(N log log N), memory O(N) bytes (O(N) bits if bit-packed).
  - For each even n, scan primes p in increasing order until n − p is prime. The expected cost per n is O(log n) lookups, consistent with O4.
- Result: every even n in [4, 10^8] is a sum of two primes. Zero counterexamples, about 2.5 s. Least Goldbach prime ≤ 1093, with the worst case at n = 60,119,912.
- Exact partition counts G(n) (unordered, p ≤ q) cost O(π(n)) per n. They agree with the Hardy–Littlewood integral prediction (C₂ ≈ 0.6601618) within 0.05–0.4% for n ≥ 10^5 (table in O5). The larger relative gaps at n = 100 (6 vs 7) and 10^4 (127 vs 135) are expected small-number fluctuations.
- Limitation: [4, 10^8] is entirely inside ranges verified decades ago. It is a replication that validates your code, not new coverage, and it proves nothing beyond 10^8.

**Literature computations.**
- Richstein to 4×10^14 (*Math. Comp.* 70, 2001).[59]
- Oliveira e Silva–Herzog–Pardi to 4×10^18 (*Math. Comp.* 83, 2014, 2033–2060).[60][61]
  - In outline: segmented sieving of intervals of 10^12, and for each even n, finding the minimal p with n − p prime.
  - About 781.8 single-core CPU-years; double-checked up to 4×10^17.[51] For comparison, Oliveira e Silva reported to the Number Theory List in 2007 that the verification to 10^18 "took about 320 years of CPU time, including a double-check of the results up to 1e17".
  - Every even number ≤ 4×10^18 has a Goldbach partition using a prime of at most 9781 (OEIS A294186).
  - As the paper's abstract notes, "Using a result of Ramaré and Saouter, it follows that the odd Goldbach conjecture is true up to 8.37·10^26."
- The 2026 GoldbachGPU preprints (arXiv 2603.02621, 2603.07850) re-verify 10^12–10^13 on GPUs.[62] These are engineering contributions, not new range.
- A 2025 preprints.org paper claiming verification "beyond four quintillion" uses non-exhaustive spot checks.[63] It does not extend the verified range.

**What computation can and cannot do.** Computation can only ever confirm a finite range.[61] It becomes part of a proof only after an analytic theorem covers everything above some explicit N₀ (see Section E, gap 3). No such theorem exists for binary Goldbach.

---

## G. Literature: what each key work actually proves (status audit)

| Work | Exact content | Status |
|---|---|---|
| Hardy–Littlewood, *Partitio Numerorum III* (1923) | Conjecture A: asymptotic 𝔖(n)n for ordered, log-weighted pairs | conjecture (open) |
| Hardy–Littlewood, *PN V* (1924) | GRH ⇒ E(X) ≪ X^{1/2+ε} | theorem (conditional on GRH)[33] |
| Vinogradov (1937) | large odd N = three primes | theorem |
| Chen (1966/1973) | large even N = p + P₂; lower bound 0.67 C(N)N/log²N | theorem; constant 0.899 (Wu, *Acta Arith.* 131, 2008); 1.9728 claimed by Runbo Li (2026) |
| Montgomery–Vaughan (*Acta Arith.* 27, 1975) | E(X) ≪ X^{1−δ} | theorem (ineffective δ)[10] |
| W. C. Lu (*J. Number Theory*, 2010) | E(X) ≪ X^0.879 | theorem |
| Goldston (1992) | GRH ⇒ E(X) ≪ X^{1/2} log³X | theorem (conditional) |
| Ramaré (1995) | even n = at most 6 primes | theorem[64] |
| Friedlander–Iwaniec (*Ann. Math.* 1998); Heath-Brown (*Acta Math.* 2001) | infinitely many primes x²+y⁴ and x³+2y³ (parity broken for special sequences) | theorems; do not transfer[65] |
| Oliveira e Silva–Herzog–Pardi (2014) | Goldbach for n ≤ 4×10^18 | computational theorem[66] |
| Helfgott (2013–, book to appear) | odd n > 5 = three primes | accepted theorem; Lean formalization reported Nov 2026 |
| Pintz (arXiv 1804.09084); Zhao (arXiv 2511.05631) | X^0.72; X^0.709 | preprints, credible |
| Bordignon–Johnston–Starichkova (IJNT 2025) | Chen for N > exp(exp(32.7)) | published[15] |
| Maynard–Pandey–Radziwiłł (arXiv 2608.14777) | minor-arc prime sums ≪ N^{19/24+ε} | 2026 preprint[40][67] |
| Pintz–Althöfer (arXiv 2610.15559) | zero-free half-plane ⇒ E(X) ≪ X^{7/12+ε} | 2026 preprint |
| OpenAI QRH (30 Sept 2026) | Dirichlet L zero-free for Re s > 7/8 | preprint; Lean for the ζ case; subsumed by GRH if accepted[68][69] |
| Alpöge (Lean, 20 Nov 2026) | RH and GRH for Dirichlet L-functions | formally certified 21 Nov 2026; human review ongoing[43][44] |
| Li–Liu (arXiv 2606.05224) | Proposition (1+1.9) unconditional | 2026 preprint[70] |
| Li–Liu (Hexagon 2612.01076) | GRH + Hypothesis S ⇒ Goldbach for large N | 2026 preprint, conditional[48][45] |
| Li–Shen (arXiv 2612.02559) | Chen for every even N ≥ 4 | 2026 preprint, uses Lean GRH[71] |
| Watanabe (arXiv 1811.02415) | claimed full proof | not accepted; uncontrolled error term |

---

## H. Research status classification (Section 9H)

| Result / item | Classification |
|---|---|
| Ternary Goldbach (Vinogradov; Helfgott for all n > 5) | Established theorem |
| Chen's theorem (large N); explicit above exp(exp(32.7)) | Established theorem |
| Chen for every even N ≥ 4 (Li–Shen 2026) | Conditional result (unrefereed; relies on the Lean GRH proof) |
| (1+1.9) unconditional; (1+1.70) with explicit threshold | Established theorem (1.9), pending refereeing; 1.70 unrefereed preprint |
| Every even n ≥ 4 = at most 4 primes | Established theorem |
| Linnik K = 8 (published); K = 6 (2026 preprint) | Established theorem; unrefereed preprint |
| E(X) ≪ X^{1−δ}; X^0.879 | Established theorem |
| E(X) ≪ X^0.72 / X^0.709 | Established theorem (preprint-level; credible, not yet refereed) |
| E(X) ≪ X^{1/2}(log X)^3 | Conditional result (GRH); unconditional if the Alpöge formalization is accepted |
| E(X) ≪ X^{7/12+ε} | Conditional result (fixed zero-free half-plane) |
| E(X) ≪ X^{0.345} or X^{29/225} (GitHub claims) | Unverified conjecture (claims) |
| RH and GRH for Dirichlet L-functions (Alpöge, Lean) | Established by formal verification; human review pending |
| Goldbach for large N under GRH + Hypothesis S (Li–Liu) | Conditional result (unrefereed) |
| Hypothesis S; Hypothesis R; MAR⁻ (O6) | Unverified conjecture |
| Lemma L1 (no local obstruction) | Proven lemma (already in literature: 𝔖(n) > 0) |
| O1 (minor-arc L² mass exceeds main term) | Heuristic (folklore-level, derivation sketched) |
| O3 (density arguments cannot give every n) | Established (elementary counterexample) |
| O4 (least Goldbach prime ≈ log²X·log log X) | Heuristic |
| O5 and the 10^8 verification | Computational observation |
| Approaches A, B, C, D, E as routes to a full proof | Failed approach (with known tools), failure points as in the strategy table |
| Strong Goldbach conjecture | Unverified conjecture (open) |
| Watanabe arXiv 1811.02415 and similar | Failed approach (not accepted) |

---

## I. Next research objective (single)

**Objective: the one-sided minor-arc residual problem, MAR⁻.** For all large even n, prove or disprove (numerically probe) that R(n) − 𝔖(n)J(n) ≥ −(1−δ)𝔖(n)J(n).

Why this is the right next step:
- Every route surveyed above fails at exactly this inequality, in one of its disguises: pointwise minor arcs, parity, or Li–Liu's Hypothesis S.
- With GRH now formally verified (pending review), the major-arc side is as good as it can be. What remains is purely the residual.
- It is well-posed, auditable, and testable with your existing code.

Concrete plan (sized for a JEE year):
1. **Rigorous (about 2–3 weeks, light load).** Write out in full the reduction "GRH + MAR⁻ ⇒ Goldbach for n > N₀," with every constant tracked, using Davenport's *Multiplicative Number Theory* and Vaughan's *The Hardy–Littlewood Method*. Identify exactly which GRH consequences are used.
2. **Computational (background runs).** Replace the log-weighted count with R(n) and compute the normalized residual B(n)/(𝔖(n)J(n)) for all even n ≤ 10^8. Then push to 10^9 with a segmented, bit-packed sieve, which costs O(N log log N) time and O(√N) memory per segment. Record its minimum, its distribution, and its correlation with 𝔖(n). A minimum drifting toward −1 would be significant. One staying near 0 is consistent with Conjecture A but proves nothing.
3. **Literature.** Read why Montgomery-style pair-correlation and Goldston's GRH work give only mean-square (averaged) control of the residual, and what Li–Liu's operator T\_N adds. Do not attempt Hypothesis S itself until step 1 is complete.

**Integrity note for the student.** A correct, well-documented null result has real research value. Examples would be a careful reduction, a replicated computation with stated range, or a counterexample to a proposed lemma. A "proof" that merely looks convincing has none. On the current evidence, the honest headline of any write-up is: "Binary Goldbach remains open; here is the precise obstacle, and here is new data on it."

## Sources

As returned by the research task (titles are the site names it recorded). Not opened for this repository; see the provenance note at the top.

- [1] math.harvard.edu — <https://legacy-www.math.harvard.edu/theses/senior/he/he.pdf>
- [2] arxiv — <https://arxiv.org/pdf/math/0209232>
- [3] Wikipedia — <https://en.wikipedia.org/wiki/Goldbach%27s_weak_conjecture>
- [4] Wikipedia — <https://en.wikipedia.org/wiki/Goldbach's_weak_conjecture>
- [5] webusers.imj-prg.fr — <https://webusers.imj-prg.fr/~harald.helfgott/anglais/publications.html>
- [6] webusers.imj-prg.fr — <https://webusers.imj-prg.fr/~harald.helfgott/anglais/book.html>
- [7] quantamagazine — <https://www.quantamagazine.org/updates/transformation/ais-ability-to-autoformalize-proofs-is-changing-math/>
- [8] math — <https://math.observer/breakthroughs/ternary-goldbach-lean-formalization/>
- [9] numdam — <https://www.numdam.org/item/ASNSP_1995_4_22_4_645_0.pdf>
- [10] Wikipedia — <https://en.wikipedia.org/wiki/Goldbach's_conjecture>
- [11] mathworld.wolfram.com — <https://mathworld.wolfram.com/GoldbachConjecture.html>
- [12] arxiv — <https://arxiv.org/pdf/2612.04463>
- [13] arxiv — <https://arxiv.org/pdf/2305.00864>
- [14] arxiv — <https://arxiv.org/pdf/2606.05224>
- [15] researchgate — <https://www.researchgate.net/publication/400257918_NEW_EXPLICIT_AND_ASYMPTOTIC_RESULTS_IN_SIEVE_THEORY>
- [16] researchgate — <https://www.researchgate.net/profile/Matteo-Bordignon>
- [17] arxiv — <https://arxiv.org/pdf/1511.03409>
- [18] Wikipedia — <https://en.m.wikipedia.org/wiki/Landau's_problems>
- [19] arxiv — <https://arxiv.org/pdf/2208.01229>
- [20] arxiv — <https://arxiv.org/pdf/2207.09452>
- [21] Wikipedia — <https://en.wikipedia.org/wiki/Chen's_theorem>
- [22] arxiv — <https://arxiv.org/abs/2612.02559>
- [23] arxiv — <https://arxiv.org/html/2612.02559v2>
- [24] github — <https://github.com/yy5652-hash/chen-1plus2-grh>
- [25] Wikipedia — <https://en.wikipedia.org/wiki/Goldbach%27s_conjecture>
- [26] arxiv — <https://arxiv.org/pdf/2109.13174>
- [27] openresearch-repository.anu.edu.au — <https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/fbcb67f2-ef11-4092-92f9-83399d54693c/content>
- [28] arxiv — <https://arxiv.org/pdf/2306.17769>
- [29] arxiv — <https://arxiv.org/html/2610.15784>
- [30] arxiv — <https://arxiv.org/pdf/2610.15784>
- [31] researchgate — <https://www.researchgate.net/publication/418141013_THE_GOLDBACH_EXCEPTIONAL_SET_UNDER_A_UNIFORM_QUASI-RIEMANN_HYPOTHESIS>
- [32] assets-eu.researchsquare.com — <https://assets-eu.researchsquare.com/files/rs-12017958/v1_covered_9ba8ead7-27ce-4fd1-8f30-712eddbdcaa9.pdf>
- [33] arxiv — <https://arxiv.org/pdf/1804.09084>
- [34] arxiv — <https://arxiv.org/pdf/1809.06920>
- [35] github — <https://github.com/lefttosolve2/open-math-agents/issues/185528>
- [36] eudml — <https://eudml.org/doc/205349>
- [37] arxiv — <https://arxiv.org/html/2511.05631v1>
- [38] kuber — <https://kuber.studio/math/campaigns/goldbach-sqrt/>
- [39] arxiv — <https://arxiv.org/abs/1804.09084>
- [40] arxiv — <https://arxiv.org/pdf/2610.15559>
- [41] huggingface — <https://huggingface.co/datasets/zyli0627/OpenProblemBench/blob/main/problems/ORB-MATH-05/README.md>
- [42] arxiv — <https://arxiv.org/pdf/2609.16048>
- [43] leanprover-community.github.io — <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>
- [44] arxiv — <https://arxiv.org/pdf/2611.38553>
- [45] globalresearchspace — <https://globalresearchspace.com/space?star=W7250295231>
- [46] hexagonmath — <https://hexagonmath.org/2612.01076v1>
- [47] mrc.sdu.edu.cn — <https://mrc.sdu.edu.cn/english/info/1018/1514.htm>
- [48] mrc.sdu.edu.cn — <https://mrc.sdu.edu.cn/__local/6/14/8E/28753731EE31D7635BAF60732C2_0C644604_2CE958.pdf>
- [49] github — <https://github.com/pseudolanguagecompiler/GoldbachConjectureProof>
- [50] github — <https://github.com/tokg-venv/goldbach-liu-structural>
- [51] sweet.ua.pt — <https://sweet.ua.pt/tos/goldbach.html>
- [52] ww2.ams.org — <https://ww2.ams.org/books/coll/057/coll057-endmatter.pdf>
- [53] web.williams.edu — <https://web.williams.edu/Mathematics/sjmiller/public_html/ntrmt11/handouts/primes/FriedlanderIwaniec_Asymptotic%20sieve%20for%20primes.pdf>
- [54] arxiv — <https://arxiv.org/abs/1811.02415>
- [55] arxiv — <https://arxiv.org/pdf/2511.05631>
- [56] github — <https://github.com/laichunwing/Goldbach-under-GRH>
- [57] github — <https://github.com/alpha-squared-labs/Lean-Goldbach>
- [58] github — <https://github.com/ElixirTradingSystem/goldbach-frontier>
- [59] arxiv — <https://arxiv.org/pdf/2304.00024>
- [60] sweet.ua.pt — <https://sweet.ua.pt/tos/bib/4.12.html>
- [61] effortlessmath — <https://www.effortlessmath.com/blog/goldbach-conjecture-explained/>
- [62] arxiv — <https://arxiv.org/pdf/2603.07850>
- [63] preprints — <https://www.preprints.org/manuscript/202503.0949>
- [64] Wikipedia — <https://en.wikipedia.org/wiki/Olivier_Ramare>
- [65] Wikipedia — <https://en.wikipedia.org/wiki/Parity_problem>
- [66] github — <https://github.com/teorth/IEANTN/blob/main/docs/nodes/OliveiraESilva2014-v1.md>
- [67] arxiv — <https://arxiv.org/pdf/2608.14777>
- [68] github — <https://github.com/tomoto0/quasi-riemann-hypothesis-7-8-verification>
- [69] raw.githubusercontent.com — <https://raw.githubusercontent.com/openai/math/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/paper.pdf>
- [70] researchgate — <https://www.researchgate.net/publication/415911534_A_CONDITIONAL_PROOF_OF_GOLDBACH_1_18_VIA_THE_LI-LIU_SIEVE_AND_AN_UNCONDITIONAL_COROLLARY_1_186>
- [71] zenodo — <https://zenodo.org/records/25186663>
