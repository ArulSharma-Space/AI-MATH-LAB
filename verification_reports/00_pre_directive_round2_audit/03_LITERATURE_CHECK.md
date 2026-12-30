# 03 — Literature check

Goal: for each Round 1 result, say what is already known, with references a reader can check, and separate (a) what a source says, (b) what I deduced myself.

**Honesty rules used here.** "Checked" = I opened the source (or its official abstract/listing page) during this audit on 2026-12-29. "From memory" = standard reference I did not re-open; verify before quoting. I did not invent any reference. Where I could not find a source, I say so.

---

## 1. Result A — C(T2_9) ≤ 21 (pattern 3n − 5 fails)

**Checked sources**

- A. Kulikov, N. Slezkin et al., *SAT-based Circuit Local Improvement*, MFCS 2022 (LIPIcs vol. 241, paper 67), arXiv:2102.12579. Checked. They say:
  - the naive circuit for THR²ₙ ("at least two") has size 3n − 5;
  - Dunne's trick (arrange inputs in a table, take row and column ORs) gives 2n + o(n);
  - they show a 29-gate Dunne-style circuit for n = 12 (their Figure 7) versus 31 for the naive one;
  - Dunne is cited as a 1984 PhD thesis, University of Warwick;
  - best known upper bounds: size(THRᵏₙ) ≤ kn + o(n) for 2 ≤ k ≤ 4 (Dunne; also Wegener's book, §6.2).
- I. S. Sergeev, *On the complexity of monotone circuits for threshold symmetric Boolean functions*, Diskretnaya Matematika 32(1) (2020) 81–109. Checked (abstract): the **monotone** complexity of threshold-2 functions is 2n + Θ(√n).

**Comparison.** Round 1's 21-gate circuit is exactly Dunne's construction at n = 9 (3 × 3 grid). That the naive 3n − 5 is not optimal for large n is therefore known since at least 1984. The specific observation "n = 9 is the first n where the plain grid beats 3n − 5" is my own arithmetic (the grid gives 2n + 2r + 2k − 9, equal to 3n − 5 at n = 4, 6, 8, 10 and worse at n = 3, 5, 7), and says nothing about whether *some other* circuit beats 3n − 5 for smaller n.

**Not found.** I did not find a published table of *exact* values C(T2_n) for n = 5…9. Knuth (TAOCP Vol. 4A, §7.1.2, from memory) computed exact costs for all 4-input and many 5-input functions; I have not checked whether T2_5 is listed there. That is worth checking in a library copy.

**Verdict:** KNOWN RESULT. Not novel.

## 2. Result B, upper bound — C(T2_n) ≤ 2n + 4⌈√n⌉ − 9

**Source:** Dunne (1984) via Kulikov et al. (checked, see above): 2n + o(n). Wegener, *The Complexity of Boolean Functions* (Wiley–Teubner 1987), §6.2 Thm 2.3 is cited by Kulikov et al. for the same bound (I have not opened Wegener).

**My deduction:** the explicit form 2n + 2r + 2k − 9 ≤ 2n + 4⌈√n⌉ − 9 (02, B.1). The exact additive constant may differ from Dunne's own statement; I have not seen Dunne's thesis.

**Verdict:** KNOWN RESULT (asymptotically); exact constant is a re-derivation.

## 3. Result B, lower bound — C(T2_n) ≥ 2n − 3

**Source (checked indirectly):** A. Kojevnikov, A. S. Kulikov, *Circuit Complexity and Multiplicative Complexity of Boolean Functions* (CiE 2010; PDF at https://www.lirmm.fr/~ashen/nafit/2010-kulikov.pdf). They state that Schnorr proved a 2n − c lower bound for every function in which fixing any two variables leaves at least three different subfunctions, citing:
- C. P. Schnorr, *Zwei lineare untere Schranken für die Komplexität Boolescher Funktionen*, Computing 13 (1974) 155–171.

T2_n has exactly this property (02, B.2 step 3), so Round 1's proof is Schnorr's argument specialised to T2_n. I have not read Schnorr's paper, so I cannot confirm whether his constant c equals 3.

**Stronger known bounds for related functions (from the same checked source):** Stockmeyer (1977) proved 2.5n − c for certain symmetric functions; the best known bound for any symmetric function is 2.5n − O(1) (Kulikov et al. 2022, checked). I do not know whether a bound above 2n − 3 is known for T2_n specifically in B2.

**Unverified Round 1 remark:** "A 2019 MPI lecture states 2n − 4." No link was given, and I could not find it. Remove it or add a link.

**Verdict:** KNOWN RESULT (special case of Schnorr 1974).

## 4. Result C — the Lean "Razborov–Rudich core"

- A. Razborov, S. Rudich, *Natural Proofs*, J. Comput. Syst. Sci. 55 (1997) 24–35 (from memory).
- The Lean lemma proves only the arithmetic "difference of fractions" step. The real content of Razborov–Rudich (a polynomial-time test for a large, useful property breaks a pseudorandom function family) is not formalised anywhere in this project.
- I am not aware of a published formalisation of the full natural-proofs theorem in any proof assistant; I did not search exhaustively, so treat this as UNVERIFIED.

## 5. The SAT-based method itself

- A. Kojevnikov, A. Kulikov, G. Yaroslavtsev, *Finding efficient circuits using SAT-solvers*, SAT 2009 (from memory). Origin of this style of exact circuit-size encoding, including gate normalisation.
- D. E. Knuth, *The Art of Computer Programming*, Vol. 4A, §7.1.2 (from memory). Exact costs of all 4-input functions (max 7).
- Kulikov et al. 2022 (checked): SAT-based local improvement of circuits; uses the same model.

Round 1's encoding follows this line of work. The ordering-constraint flaw (01, R12) is a bug in Round 1's code, not in these papers.

## 6. Corrections to the literature review (Round 1, pre-Phase-2)

| Round 1 text | Issue | Source |
|---|---|---|
| "drop largeness (Williams' ACC0 proof … is not large)" | Probably wrong way round: Williams (STOC 2013) shows NEXP ⊄ C is equivalent to a *constructive* useful property and argues largeness is the natural part; the weakened condition is constructivity. | R. Williams, *Natural Proofs Versus Derandomization*, arXiv:1212.1891 (checked abstract). |
| Random 3-SAT "almost surely satisfiable below about 4.267" | Threshold value for k = 3 is a prediction, not a theorem. | Ding–Sly–Sun prove it for large k only (from memory). |
| Cook–Levin formalisation: only Isabelle mentioned | A Coq mechanisation also exists. | L. Gäher, F. Kunze, *Mechanising Complexity Theory: The Cook-Levin Theorem in Coq*, ITP 2021 (LIPIcs vol. 193, paper 20) — found in search, title from memory. |
| Complexitylib | Claim confirmed as the library's own claim; repo is now "v1 legacy", active development at `cslib-community/complexitylib`; pinned to Lean v4.35.0-rc3. | https://reservoir.lean-lang.org/@SamuelSchlesinger/complexitylib (checked). |
| Cook–Levin in Isabelle | Confirmed: Frank J. Balbach, AFP, submitted 2023-01-08. | https://isa-afp.org/entries/Cook_Levin.html (checked). |
| 3-SAT 1.307ⁿ | Confirmed. | Hansen, Kaplan, Zamir, Zwick, STOC 2019 (checked listing). |
| "Natural property … equivalent to an efficient algorithm for MCSP on average" | Overstated; there are known links, not an equivalence in that form. | Carmosino–Impagliazzo–Kabanets–Kolokolova, CCC 2016 (from memory). |

## 7. Bottom line

Every Round 1 mathematical result (A, B upper, B lower, C) is either already in the literature or an elementary consequence of it. That is fine for a first round — it shows the workflow works — but none of it is new, and none of it bears on P vs NP.
