# 07 — Research paper assessment (Gate 3)

Prepared 2026-12-30 UTC. Based only on the Gate 1 and Gate 2 findings (`round2_gate1/`, `round2_gate2/`). **No manuscript and no abstract are written here, on purpose.**

## 1. Verdict

**A research paper is not justified now.** No single result in Round 1 is both correct and new enough to carry a paper, and the pieces do not add up to one either. The rest of this file explains why, piece by piece, and states what would change the verdict.

## 2. Piece-by-piece assessment

| Possible paper | What exists | Why it is not enough | Class (06) |
|---|---|---|---|
| **Oracle circuits and barriers (Result A)** | A correct proof (given lemmas L1–L3) that SPACE^{Ã}[O(n)] ⊆ SIZE^A[O(n)], with 4 gates and λ + 4 wires | Chen–Hu–Ren, arXiv:2511.14038 (Nov 2025), Thm 1.5, gives BPE^{Ã} ⊆ SIZE^A[O(n)]. Linear space sits inside E ⊆ BPE in the relativized world too (06 §2). So A appears to be a special case of a recent result by active researchers in exactly this area. The only possible extra is the explicit wire count, and that depends on a size convention not yet checked in their paper. | B (known) |
| **Element Distinctness and columnsort (Result B)** | A proof, conditional on Leighton's theorem, that ED has O_ε(n)-size circuits with n^ε-fan-in oracle gates, so the claimed OpenAI n(log n)^σ bound cannot hold in that model | (i) It is an application of textbook tools: sorting networks, columnsort, the locality notion of Chen et al. 2020. (ii) Its interest depends entirely on an **unrefereed** 111-page AI-written preprint whose proof nobody here has checked. (iii) At the scale that matters most (polylog fan-in) it gives nothing, and Prop. B′ shows the sorting method cannot. (iv) Five weeks after the preprint, experts may already have made the same remark; specialist venues were not searched. At best this is a short **note or blog comment**, not a paper. | D (potential observation) |
| **T2 circuits (grid, 2n − 3, small exact values)** | Correct proofs; C(T2₃) = 4 and C(T2₄) = 7 DRAT-certified | Dunne (1984) gives 2n + o(n); Kulikov et al. (2022) present it and the 29-gate T2₁₂ circuit; Schnorr (1974) gives the 2n − c lower bound. The small values are most likely in Knuth's tables (not checked). | B |
| **Proof-complexity experiments (PHP, XORSAT)** | Reproducible runs | They illustrate known theorems (Haken; Urquhart; Ben-Sasson–Wigderson) and a known observation (geometry ≠ hardness). The satisfiable 3-regular XORSAT runs are not covered by those theorems, and 5 instances per size are too few to support a scaling claim. | A/B |
| **Formal verification** | Two core-Lean files: the grid lemma, a 512-case circuit check, and recurrence bounds | Small, correct, honest about scope. But the arithmetic lemmas do not model circuits or columnsort, and `rr_core` is not the natural-proofs barrier. Not a contribution on its own. | — |

**Forcing these together into one manuscript would be worse, not better.** A reader would see five unrelated small items, none new. That is exactly the "publishable padding" the project set out to avoid.

## 3. What would be required before drafting a paper

Any one of the following, done carefully and checked by an independent person, would be a genuine starting point:

1. **A new result on the polylog-fan-in question (08 Q1).** Either an ED construction of size o(n log n / log log n) with (log n)^{O(1)}-fan-in oracle gates (that is, beating every sorting-network build, Prop. B′), or a lower bound for some explicit, natural restricted version of that model. This is genuinely hard; see 08.
2. **A careful note on the OpenAI ED claim**, written only *after*:
   - (a) reading the preprint's proof sections well enough to state its model precisely;
   - (b) searching ECCC, arXiv and expert blogs from 24 Nov 2026 onwards for the same locality observation;
   - (c) the preprint being checked by others.
   
   Even then this is a **comment-sized** item: a blog post or a short note, ideally with a co-author who works in circuit complexity.
3. **A computer-assisted exact-value table that is not already known.** For example, C(T2₅) or C(T2₆) in B2, certified by DRAT, *if* a literature check (Knuth TAOCP 7.1.2; Kulikov and coauthors' SAT papers) shows those values have not been published. With a Lean proof that the encoding is complete, this could be a small workshop or student-track paper.

In every case, the minimum standard before writing is:
- a precise statement;
- a complete proof checked line by line by someone other than its author (and other than an AI system);
- a documented literature search showing the statement is not already published;
- reproducible code and certificates where computation is used.

## 4. What is publishable *as a portfolio* (not a paper)

The audit itself is valuable for you as a student. It shows:
- reproducing results;
- finding a real bug (the `q <= p` rule) and proving the fix complete;
- certifying UNSAT with DRAT;
- compiling Lean under two versions;
- tracing a citation to its primary source.

That is a good **public GitHub repository** (10) and a good topic for a talk to a school or college maths club. Label it clearly as "an audit and reproduction of known results".

## 5. Things not to do

- Do not post Result B as "a refutation" of the OpenAI result. It is not one: it is a statement about a different, stronger model.
- Do not describe Result A as new.
- Do not submit any of this to a journal or conference before at least one item of §3 exists **and** an independent expert has read it.
