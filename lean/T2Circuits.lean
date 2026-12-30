/-!
# AI-MATH-LAB / lean / T2Circuits.lean   (new work, 2026-12-30)

Claim IDs: LAB-LEAN-01 (C(T2_4) ≤ 7), LAB-LEAN-02 (C(T2_5) ≤ 10), LAB-LEAN-03 (C(T2_6) ≤ 13).

What this file proves, and what it does NOT prove:
* It defines B2 circuits (every gate is an arbitrary 2-input Boolean function given by its
  4-entry truth table) and their evaluation, and checks by kernel `decide` that two explicit
  circuits, found by the SAT experiment `experiments/2026-12-30_T2_5_exact/`, compute
  T2_n(x) = [x_1 + … + x_n ≥ 2] on every input, and are well-formed (each gate reads earlier nodes).
* That gives FORMALLY VERIFIED **upper bounds** C(T2_4) ≤ 7, C(T2_5) ≤ 10 and C(T2_6) ≤ 13.
* It does NOT prove any lower bound. The lower bounds come from DRAT-checked SAT runs plus a
  hand proof that the encoding is complete (verification_reports/02_round2_gate2/04 §7); those are not formalised here.
* No Mathlib, no `sorry`, no `native_decide`. `#print axioms` output is recorded below by the build log.
-/

/-- A gate reads nodes `a` and `b` (inputs are nodes 0..n-1, gate k is node n+k) and outputs
`f.getD (2*va + vb) false`, i.e. `f = [f(0,0), f(0,1), f(1,0), f(1,1)]`. -/
structure Gate where
  a : Nat
  b : Nat
  f : List Bool

def Gate.apply (g : Gate) (va vb : Bool) : Bool :=
  g.f.getD ((if va then 2 else 0) + (if vb then 1 else 0)) false

/-- Values of all nodes, inputs first. Input i has value bit i of `x`. -/
def nodeVals (n : Nat) (gs : List Gate) (x : Nat) : List Bool :=
  gs.foldl (fun vs g => vs ++ [g.apply (vs.getD g.a false) (vs.getD g.b false)])
    ((List.range n).map (fun i => x.testBit i))

/-- Output = value of the last node. -/
def evalCirc (n : Nat) (gs : List Gate) (x : Nat) : Bool :=
  (nodeVals n gs x).getLastD false

/-- Well-formed: gate k reads only nodes with index < n + k, and every table has 4 entries. -/
def wellFormed (n : Nat) (gs : List Gate) : Bool :=
  (List.range gs.length).all fun k =>
    match gs[k]? with
    | some g => g.a < n + k && g.b < n + k && g.f.length == 4
    | none => false

/-- The target function, defined independently of circuits. -/
def T2 (n x : Nat) : Bool := decide (((List.range n).filter (fun i => x.testBit i)).length ≥ 2)

/-- Convert the SAT driver's format [[j,k],[o01,o10,o11]] (with g(0,0)=0). -/
def G (j k : Nat) (o01 o10 o11 : Bool) : Gate := ⟨j, k, [false, o01, o10, o11]⟩

-- From experiments/2026-12-30_T2_5_exact (n = 4, s = 7 SAT; output not negated)
def c4 : List Gate :=
  [G 0 1 true true false, G 1 2 true true false, G 4 5 true false false, G 2 6 true true false,
   G 4 5 true true true, G 3 8 false false true, G 7 9 true true true]

-- From experiments/2026-12-30_T2_5_exact/T2_5_s10.json (n = 5, s = 10 SAT; output not negated)
def c5 : List Gate :=
  [G 0 1 false false true, G 0 1 true true true, G 2 4 true true true, G 2 4 false false true,
   G 5 8 true true false, G 3 9 true true true, G 7 10 false false true, G 7 10 true true true,
   G 6 12 false false true, G 11 13 true true true]

theorem c4_size : c4.length = 7 := by decide
theorem c4_wf : wellFormed 4 c4 = true := by decide
theorem c4_correct : ∀ x, x < 16 → evalCirc 4 c4 x = T2 4 x := by decide

theorem c5_size : c5.length = 10 := by decide
theorem c5_wf : wellFormed 5 c5 = true := by decide
theorem c5_correct : ∀ x, x < 32 → evalCirc 5 c5 x = T2 5 x := by decide

-- From experiments/2026-12-30_T2_6_exact/T2_6_s13.json (n = 6, s = 13 SAT; output not negated)
def c6 : List Gate :=
  [G 0 1 false false true, G 3 4 true true true, G 3 4 true true false, G 5 7 true true false,
   G 5 8 true true true, G 6 9 true true true, G 2 11 true true false, G 0 12 true false false,
   G 1 13 true false false, G 2 11 true true true, G 10 11 true true false, G 14 15 true true false,
   G 16 17 true true true]

theorem c6_size : c6.length = 13 := by decide
theorem c6_wf : wellFormed 6 c6 = true := by decide
theorem c6_correct : ∀ x, x < 64 → evalCirc 6 c6 x = T2 6 x := by decide

/-- Sanity check that T2 is not trivially true/false (guards against a vacuous definition). -/
theorem T2_sanity : T2 5 0 = false ∧ T2 5 1 = false ∧ T2 5 3 = true ∧ T2 5 31 = true := by decide

#print axioms c4_correct
#print axioms c5_correct
#print axioms c5_wf
#print axioms c6_correct
