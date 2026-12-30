# 02 — Claim register, revision 2 (delta)

Prepared 2026-12-29, about 22:30 UTC. **Read together with `02_CLAIM_REGISTER.md` (rev 1, preserved unchanged).** This revision:
1. **replaces §2** of rev 1 (the paraphrased placeholders A-01…A-05, B-01…B-03, X-01, X-02) with claims extracted from the actual sources;
2. adds the attempt log's other claims, the experiment claims, and the claims of `PvsNP_Round1.lean`;
3. applies the changes listed in `03_MATHEMATICAL_AUDIT_rev2.md` §5;
4. updates §8 (counts) and §9 (change log).

The labels and common fields are as in rev 1. **Source codes:** AL = attempt log PDF (page given); ED = `ed_local.py`; LN2 = `PvsNP_Round1.lean`; RES = `round1_results.txt`; E1, E2, E2b, E2x = `e1_pigeonhole.py`, `e2_xorsat.py`, `e2b_regular_xorsat.py`, `e2b_extend.py`. **Audit reference:** "03r3 §…" = `03_MATHEMATICAL_AUDIT_rev3.md`.

**Gate 1 rule applied:** no Round 1 program or Lean file was executed. Experiment and Lean-compilation claims are therefore UNVERIFIED (Round 1's report only) until Gate 2, even where `round1_results.txt` reports success.

---

## §2 (replaced): Result A — oracle and linear space

| ID | Exact statement (source) | Assumptions / defs | Support | Depends on | Literature | Status | Problems |
|---|---|---|---|---|---|---|---|
| A-01 | ∃ A ⊆ {0,1}* with SPACE^Ã[O(n)] ⊆ SIZE^A[O(n)], Ã the multilinear extension (AL p.5) | query tape counted; SIZE^A = wire count, oracle gates of any fan-in | Hand proof (AL); reconstruction 03r3 A.5 | A-03…A-06 | Wilson 1985 technique (located); Aaronson 2005 (opened) | **PROVED** (under stated conventions + L1–L3) · INCOMPLETE as written | Missing lemmas L1 (query length ≥ m), L2 (constant adjustment), L3 (AW extension definition) |
| A-02 | Each such language has, for every n ≥ 1, an A-oracle circuit with 4 gates and O(n) wires (λ + 4 wires) (AL p.5) | n ≥ 1; NOT or NAND available | 03r3 A.5 step 5 | A-01 | — | **PROVED** | n = 0 needs a constant without inputs (convention) |
| A-03 | π(i,c,x) has length λ = (c+2)n + i + c + 4 and (i,c,x) can be read back (AL p.5) | i, c ≥ 1 | Independent proof + exhaustive check (3,175 triples) | — | — | **PROVED** | — |
| A-04 | c·max(n,1) < λ, so every query has dimension m < λ (AL p.5) | query tape counted; L1 | 03r3 A.5 steps 2–3 | A-03 | — | **PROVED** (given L1) | L1 unstated |
| A-05 | A is well defined by induction on length; infinite loops are detected by counting configurations (AL p.5) | — | 03r3 A.5 step 4 | A-04, A-06 | — | **PROVED** | Configuration-counting step unnecessary for well-definedness |
| A-06 | Ã_{m,F} is the unique multilinear polynomial agreeing with A on {0,1}^m; multidegree 1, so a valid AW extension oracle (AL p.5) | any field F | 03r3 A.5 step 6 | — | AW 2009 (located, not read) | Uniqueness and dependence on length m: **PROVED**. "Valid AW extension": **UNVERIFIED** (L3) | — |
| A-07 | SPACE^A[O(n)] ⊆ SPACE^Ã[O(n)] (AL p.6) | — | 03r3 A.5 step 7 | — | — | **PROVED** | Query overhead O(log m) + field description not mentioned (harmless) |
| A-08 | Corollary: for every s = ω(n), "SPACE[O(n)] ⊄ SIZE[s(n)]" neither relativizes nor algebrizes (AL p.5) | AW's definition of algebrizing separation | 03r3 A.9 | A-01, A-07, L3 | AW 2009 | **PROVED**, conditional on the AW definition (UNVERIFIED wording) | SIZE[s] must be read "for large n" |
| A-09 | Williams's U_n ∈ SPACE[O(n)]; ED ∈ logarithmic space (AL p.5) | — | Williams note (opened); ED: standard | — | Williams 13 Dec 2026 (unrefereed) | U_n claim: KNOWN as the note's statement, **unrefereed**. ED ∈ L: **PROVED** | — |
| A-10 | Alternating linear time fits in linear space relative to any oracle (AL p.5) | oracle model for ATMs unspecified | — | — | from memory (unrelativized) | **UNVERIFIED** | Depends on how alternating machines query oracles |
| A-11 | Wilson (JCSS 1985) built an oracle relative to which P^NP has (2n + o(n))-size circuits (AL p.6) | — | Aaronson 2005 (opened): "NP and P^NP have linear-size circuits" | — | Wilson, JCSS 31(2) 169–181, DOI 10.1016/0022-0000(85)90040-6 (located) | **KNOWN RESULT** (linear size). The "2n + o(n)" constant is **UNVERIFIED** | — |
| A-12 | Aaronson gave an oracle where PP has linear-size circuits (AL p.6) | — | arXiv:cs/0504048 (opened) | — | — | **KNOWN RESULT** | — |
| A-13 | "Likely folklore; no write-up of this exact linear-space statement found" (AL p.4) | — | — | — | arXiv:2511.14038 is an unread lead | Agree: **known technique; POTENTIALLY NEW not justified** | — |
| A-14 | Result A "answers open question Q2 from the literature review" (AL p.5) | — | — | Missing earlier review | — | **UNVERIFIED** | Q2 is not in the supplied review (manifest rev 2 §4) |

## §2 (replaced): Result B — Element Distinctness and columnsort

| ID | Exact statement (source) | Assumptions / defs | Support | Depends on | Literature | Status | Problems |
|---|---|---|---|---|---|---|---|
| B-01 | Prop. B: m = 2^e, 4 ≤ τ < e: ED(m,ℓ) has oracle circuits with fan-in ≤ 2^τℓ and ≤ n·4^D + 2m gates, D = least j with 2^j(e−3) ≤ 3^j(τ−3) (AL p.7) | arbitrary-function oracle gates; size = gates | 03r3 B.5 | B-07, LN2-shape, W_le, D_le, nodup_iff_adjDistinct | — | **PROVED, conditional on Leighton's theorem (B-07)** · INCOMPLETE as written (general m) | B-g2 (power of two only) |
| B-02 | Size ≤ 4n((e−3)/(τ−3))^γ + 2m, γ = log_{3/2}4 ≈ 3.419 (AL p.7) | as B-01 | 03r3 B.5 step 9; own check (ratio ≤ 0.983, e < 200) | B-01 | — | **PROVED** (given B-01) | — |
| B-03 | Cor. 1: fan-in n^ε, ℓ = O(log n) ⇒ size O(n); constant → about 4(1/ε)^{3.42} (AL p.7) | τ ≥ 4 for large n | 03r3 B.8 | B-02 | — | **PROVED** (given B-01) | — |
| B-04 | Cor. 2: fan-in 2^{(log n)^{1−δ}} ⇒ size ≤ (4+o(1))n(log n)^{3.42δ} (AL p.7) | — | 03r3 B.8 | B-02 | — | **PROVED** (asymptotic) | — |
| B-05 | Cor. 3: an argument proving ED ∉ SIZE[n(log n)^σ] that also works with fan-in n^ε (or 2^{(log n)^{1−δ}}, δ < σ/3.42) oracle gates would prove a false statement (AL p.7) | the claimed bound is for ℓ = O(log n) | 03r3 B.8 | B-03, B-04 | Chen et al. 2020 (opened) | **PROVED** (as a conditional) | ℓ regime of the claimed bound not stated |
| B-06 | Prop. B′: sorter-network implementations with one gate per output bit need ≥ ℓ·log₂(m!)/log₂t gates; ≈ n log n / log log n at polylog fan-in, "far above n(log n)^σ" (AL p.8) | ℓ ≥ log₂ m | Independent proof 03r3 B.8 | — | — | **PROVED** for the method only · INCOMPLETE ("far above" needs σ < 1) | Not a lower bound for ED |
| B-07 | Columnsort (Leighton 1985) sorts an r × s array when s \| r and r ≥ 2(s−1)², in four rounds of column sorts (AL p.7) | — | Assumed; computer-tested by Round 1 | — | Leighton, IEEE Trans. Computers C-34(4), 1985 (**not located**); CLRS 8-7 | **KNOWN RESULT (citation UNVERIFIED)** | Main dependency of Result B |
| B-08 | The chosen s = 2^⌊(e−1)/3⌋ meets Leighton's conditions (AL p.7; LN2 `shape`) | e ≥ 4 | Own proof + check e < 400; Lean statement read | — | — | **PROVED** · Lean compile UNVERIFIED | Exponent-to-(r,s) translation outside Lean |
| B-09 | W ≤ 2^e·4^D; 3(e′−3) ≤ 2(e−3); depth ≤ j when 2^j(e−3) ≤ 3^j(τ−3) (AL p.7; LN2 `W_le`, `shrink`, `D_le`, `W_le_of`) | — | Own proof + check | B-08 | — | **PROVED** · Lean compile UNVERIFIED | "Depth" = recursion depth, not circuit depth |
| B-10 | In a sorted list, equal keys sit next to each other; compare m−1 neighbours and AND (AL p.8; LN2 `nodup_iff_adjDistinct`) | — | Own proof | — | — | **PROVED** · Lean compile UNVERIFIED | — |
| B-11 | "Result B extends the review's Proposition 2 (fan-in n^{1/2+δ}) down to any n^ε" (AL p.8) | — | — | Missing earlier review | — | **UNVERIFIED** | Source missing |
| B-12 | The locality paper's oracle gates range from (log N)^d fan-in (MKtP frontier) to N^ε (MCSP frontier, formula model); Result B reaches the second scale, not the first (AL p.8) | — | Chen et al. (opened) gives N^ε and poly(n) with N = 2^n | — | Chen et al. ITCS 2020 | **Consistent** with the opened source (notation differs) | — |
| B-13 | At n ≈ 10^14 with fan-in n^{1/4} the circuit has about 4,000n gates (AL p.8) | — | RES row e = 40, τ = 5: 4,093 | ED | — | **UNVERIFIED** (Gate 2 run) | Consistent with RES |
| B-14 | Premise: an n(log n)^σ lower bound for ED, "derived from OpenAI's Theorem 2.2" (AL p.8) | — | Williams note (opened) mentions an OpenAI ED bound >O(n(log n)^α), not "Theorem 2.2" | — | news leads unread | **UNVERIFIED** (external, unrefereed) | Label "Theorem 2.2" unsourced |
| B-15 | Result B "partly answers Q1" (AL p.6) | — | — | Missing earlier review | — | **UNVERIFIED** | Source missing |

## New: Routes 1–2 and barrier scorecard (AL pp. 2–4, 9)

| ID | Claim (shortened) | Status (03r3 Part I.C) |
|---|---|---|
| R1-1 | CDCL runs yield resolution refutations of size poly(conflicts, formula) (Beame–Kautz–Sabharwal 2004) | KNOWN (from memory), citation UNVERIFIED |
| R1-2 | Haken 1985: PHP(n) needs 2^{Ω(n)} resolution | KNOWN RESULT (located) |
| R1-3 | Hence resolution-based solvers need exponential time on PHP | PROVED (given R1-1, R1-2), restricted to resolution-based solvers |
| R1-4 | Urquhart 1987; Ben-Sasson–Wigderson 2001 (unsat XOR on expanders) | UNVERIFIED citation |
| R1-5 | MiniSat also blows up on satisfiable XOR systems | UNVERIFIED (experiment, Gate 2) |
| R1-6 | Fiorini et al. 2012/2015; Rothvoss 2014/2017 | UNVERIFIED citation |
| R1-7 | Lower bounds for every proof system ⇒ NP ≠ coNP ⇒ P ≠ NP (Cook–Reckhow) | UNVERIFIED citation (standard) |
| R2-1 | 3-XORSAT clusters at ≈ 0.818, unsat at ≈ 0.918 (MRZ 2003); sharp clustering (IKKM) | UNVERIFIED citation |
| R2-2 | XORSAT ∈ P (Gaussian elimination) | PROVED |
| R2-3 | "Geometry ⇒ hardness" inference is refuted | PROVED (given R2-1) |
| SC-1 | Both 2026 bounds must escape relativization and algebrization (scorecard) | PROVED via A-08 (conditional as A-08), if the 2026 claims are correct |
| SC-2 | Natural proofs: open for both; "not expected to be the binding barrier" | CONJECTURE (opinion) |
| SC-3 | ED bound non-local at fan-in n^ε; open at polylog | PROVED (B-05); open part correctly labelled |
| SC-4 | Williams's self-simulation does not obviously extend to wide oracle gates | CONJECTURE (AL labels it speculative) |
| SC-5 | Only known bridge to P ≠ NP is magnification, needing N^{1+ε} bounds for MCSP variants | UNVERIFIED (consistent with Chen et al. abstract) |
| SC-6 | Subexponential 3-SAT ⇒ only ≈ n√(log n)/log log n bounds via Williams (Q3) | CONJECTURE (AL: speculative, not attempted) |

## New: experiment claims (all UNVERIFIED until Gate 2)

| ID | Claim (RES / AL) | Note |
|---|---|---|
| EXP-R1a | MiniSat conflicts on PHP: 201 (n=5) … 10,712,415 (n=10); budget hit at 30M (n=11) | AL's "≈9× per hole" (geometric mean 8.8×) and "21× from 9 to 10" (20.99×) are consistent with RES |
| EXP-R1b | Glucose: 157 … 1,025,658 (n=5…10); n=11 "not run" | That line is hand-written (manifest rev 2 §6.2) |
| EXP-R2a | Gaussian elimination solves α = 0.9 planted 3-XORSAT up to n = 16,000 (77.5 s) | — |
| EXP-R2b | WalkSAT-style search: 10/10 up to n = 100, 0/10 at 200 and 400; flips ×16.1, ×10.6 per doubling | Matches AL's "10–16×" |
| EXP-R2c | CDCL solves random α = 0.9 XOR instances easily (≤ 118 median conflicts) | Not mentioned in AL's text; consistent with it |
| EXP-R1c | 3-regular planted XORSAT: CDCL median conflicts grow 17 → 745,686 (n = 30…225); Gauss ≤ 4 ms | Output ends at 225 though the script should reach 240 (manifest rev 2 §6.1) |
| EXP-B1 | 0-1 principle, 16 keys, all 65,536 inputs: PASS | — |
| EXP-B2 | Random sorting tests pass for 9 (e, τ) settings; W equals the recurrence | — |
| EXP-B3 | Gate-level ED circuits agree with brute force on 1,600/1,600 inputs | 400 of these (m = 64, ℓ = 4) are forced-answer cases |
| EXP-B4 | Gate count = formula for 4 circuits | — |
| EXP-B5 | Size bound holds for 5 ≤ e < 80, 4 ≤ τ < e, max ratio 0.888 | Checked with ℓ = 1 only |
| EXP-B6 | Large-n table | Rows with τ = 3 exceed fan-in targets and are outside Prop. B |

## New: `PvsNP_Round1.lean` claims (statements read; compilation UNVERIFIED until Gate 2)

| ID | Lean name | Plain statement | Faithfulness note |
|---|---|---|---|
| LN2-01 | `Abstract.P_eq_NP_iff` | If P ⊆ NP and P is closed under Red, then for NP-complete L: (P = NP) ↔ L ∈ P | P, NP, Red are abstract predicates; no machines. AL says so. |
| LN2-02 | `ED.nodup_iff_adjDistinct` | Sorted list of ℕ: Nodup ↔ neighbours differ | Matches B-10 |
| LN2-03 | `ED.injective_iff_groupPairs` | Injective ↔ injective on every union of two groups | Supports the missing "Proposition 2" |
| LN2-04…06 | `shape`, `shrink`, `D_mono` | Exponent inequalities; depth monotone | Matches B-08, B-09 |
| LN2-07…10 | `D_base`, `D_step`, `W_base`, `W_step` | Unfolding equations | — |
| LN2-11 | `pred_mul_add` | (A−1)Y + Y = AY for A ≥ 1 | Arithmetic helper |
| LN2-12…14 | `W_le`, `D_le`, `W_le_of` | Work and depth bounds | Matches B-09 |
| LN2-15 | 5 `#guard` tests (W 3 5 = 464, …, D 3 8 = 4) | Compiled-code tests, not proofs | Auditor's independent recomputation agrees with all 5 values |
| LN2-16 | "14 theorems, no sorry; only standard axioms; two use none" (AL p.9; RES) | 14 theorem declarations counted in the source ✓; no `sorry`, `axiom` or `admit` in the source text ✓ | Axiom and compile claims: **UNVERIFIED** (Gate 2) |

## Applied from 03 rev 2 §5

- **P2-10:** status changed to "PROVED (B2, via monotone ⊆ B2, outside Lean) · FORMALLY VERIFIED (monotone statement only)".
- **P2-10m (new):** C_mon(T2_9) ≤ 21. PROVED · FORMALLY VERIFIED (Lean `t2Circuit9_*`, compiled in this thread).
- **P2-14:** problem added: "Output-gate case and negation propagation not covered in the Doc; closed in 03_rev2 §3."
- **LR-33 / arXiv:2611.30887:** reclassified as an unverified lead; the inference drawn from it is withdrawn.

## §8 (updated counts, rev 1 + rev 2)

| Status | Change in rev 2 | IDs added in rev 2 |
|---|---|---|
| PROVED | +24 | A-01…A-05, A-07, A-08 (conditional), B-01…B-06, B-08…B-10, R1-3, R2-2, R2-3, SC-1, SC-3, P2-10m, plus the ED ∈ L part of A-09 |
| FORMALLY VERIFIED | +1 | P2-10m (`PvsNP_Round1.lean` claims wait for Gate 2) |
| KNOWN RESULT | +4 | A-11 (linear size), A-12, B-07 (citation unverified), R1-2 |
| CONJECTURE | +3 | SC-2, SC-4, SC-6 |
| INCOMPLETE (as written in source) | +3 | A-01 (L1–L3), B-01 (general m), B-06 (σ < 1) |
| UNVERIFIED | +many | A-10, A-14, B-11, B-13…B-15, R1-1, R1-4…R1-7, R2-1, SC-5, all EXP-*, LN2 compile/axioms |
| POTENTIALLY NEW | 0 | Result B's *application* to the 2026 ED claim is at most a potentially new **observation** (category D), conditional on unread leads; not a theorem |
| Removed | X-01, X-02 (resolved into the IDs above) | — |

## §9 change log (rev 2)

- 2026-12-29 22:30 UTC: §2 replaced with source-extracted claims (attempt log PDF, ed_local.py, PvsNP_Round1.lean). Added R1-*, R2-*, SC-*, EXP-*, LN2-*. Applied 03 rev 2 §5. Rev 1 is unchanged on disk.
