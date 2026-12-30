# Padding lemma (new work, 2026-12-30; hand proof, not formalised)

**Status: PROVED (hand proof, elementary). Supports LAB-Q2-02/03.** Needs independent review (10 §5).

**Lemma.** Let f: {0,1}ⁿ → {0,1} with n ≥ 1. If some B2 circuit with s ≥ 1 gates computes f, then some B2 circuit
with exactly s + 2 gates computes f. Hence, if the encoding of `python/circ_gate2.py` is UNSAT at size t, then f has
no circuit of size t − 2, t − 4, … (down to 1).

**Proof.** Let o be the output gate. Add g₁ = AND(o, x₁) and g₂ = OR(g₁, o), and make g₂ the output (keep the same
output-negation flag). For every input, g₂ = (o ∧ x₁) ∨ o = o, so the new circuit computes f with s + 2 gates. ∎

**Why this is enough for the SAT encoding.** The encoding is complete (verification_reports/02_round2_gate2/04 §7):
every B2 circuit of size t computing f can be normalised (negations pushed to the output, degenerate and dead gates
removed, lexicographic order, first gate on x₀, x₁) without increasing its size, so if the CNF for (f, t) is UNSAT
then f has no circuit of size **exactly** t after normalisation. Normalisation can *shrink* a circuit, so we need the
statement "no circuit of size ≤ t". The lemma supplies it: if C(f) = c ≤ t with c ≡ t (mod 2), padding gives a circuit of
size exactly t that is already normalised in the relevant sense — g₁ and g₂ are non-degenerate (AND, OR satisfy g(0,0)=0),
o is used (by g₁ and g₂), every other gate was already used, so nothing is removed. Hence UNSAT at t and at t − 1
excludes every size ≤ t (sizes of each parity). ∎

**Consequence used here.** For T2₆: UNSAT at s = 11 and s = 12, with a 13-gate circuit, gives C(T2₆) = 13.

**Caveat (checked for T2₅).** For T2₅ every size 7, 8, 9 was certified directly, so the lemma is not needed there.
