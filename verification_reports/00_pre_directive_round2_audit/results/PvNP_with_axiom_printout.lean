/-
  Machine-checked facts for the P vs NP project (core Lean 4, no Mathlib).
  1. Grid lemma behind the 2n + O(sqrt n) circuit for "at least two ones".
  2. A 21-gate fan-in-2 circuit computing T2 on 9 inputs, checked on all 512 inputs.
  3. Razborov-Rudich combinatorial core: a large property that (almost) never holds on
     pseudorandom truth tables gives a distinguisher with advantage >= density - error.
-/

/-! ## 1. Grid lemma -/

/-- "At least two cells of the grid `M` are marked." -/
def AtLeastTwo {α β : Type} (M : α → β → Prop) : Prop :=
  ∃ r₁ c₁ r₂ c₂, (r₁ ≠ r₂ ∨ c₁ ≠ c₂) ∧ M r₁ c₁ ∧ M r₂ c₂

theorem grid_lemma {α β : Type} (M : α → β → Prop) :
    AtLeastTwo M ↔
      (∃ r₁ r₂, r₁ ≠ r₂ ∧ (∃ c, M r₁ c) ∧ (∃ c, M r₂ c)) ∨
      (∃ c₁ c₂, c₁ ≠ c₂ ∧ (∃ r, M r c₁) ∧ (∃ r, M r c₂)) := by
  constructor
  · rintro ⟨r₁, c₁, r₂, c₂, hne, h₁, h₂⟩
    cases hne with
    | inl hr => exact Or.inl ⟨r₁, r₂, hr, ⟨c₁, h₁⟩, ⟨c₂, h₂⟩⟩
    | inr hc => exact Or.inr ⟨c₁, c₂, hc, ⟨r₁, h₁⟩, ⟨r₂, h₂⟩⟩
  · rintro (⟨r₁, r₂, hr, ⟨c₁, h₁⟩, ⟨c₂, h₂⟩⟩ | ⟨c₁, c₂, hc, ⟨r₁, h₁⟩, ⟨r₂, h₂⟩⟩)
    · exact ⟨r₁, c₁, r₂, c₂, Or.inl hr, h₁, h₂⟩
    · exact ⟨r₁, c₁, r₂, c₂, Or.inr hc, h₁, h₂⟩

/-! ## 2. Concrete circuit for T2 on 9 inputs -/

inductive Op | and | or
inductive Node | inp (i : Nat) | gate (j : Nat)
structure Gate where
  op : Op
  a : Node
  b : Node

def Op.eval : Op → Bool → Bool → Bool
  | .and, x, y => x && y
  | .or,  x, y => x || y

/-- Evaluate a circuit on input bits `x`, returning the values of all gates in order. -/
def evalGates (x : Nat) : List Gate → Array Bool → Array Bool
  | [], acc => acc
  | g :: gs, acc =>
    let v : Node → Bool
      | .inp i  => x.testBit i
      | .gate j => acc.getD j false
    evalGates x gs (acc.push (g.op.eval (v g.a) (v g.b)))

def t2Circuit9 : List Gate := [
    ⟨.or, (.inp 0), (.inp 1)⟩,
    ⟨.or, (.gate 0), (.inp 2)⟩,
    ⟨.or, (.inp 3), (.inp 4)⟩,
    ⟨.or, (.gate 2), (.inp 5)⟩,
    ⟨.or, (.inp 6), (.inp 7)⟩,
    ⟨.or, (.gate 4), (.inp 8)⟩,
    ⟨.or, (.inp 0), (.inp 3)⟩,
    ⟨.or, (.gate 6), (.inp 6)⟩,
    ⟨.or, (.inp 1), (.inp 4)⟩,
    ⟨.or, (.gate 8), (.inp 7)⟩,
    ⟨.or, (.inp 2), (.inp 5)⟩,
    ⟨.or, (.gate 10), (.inp 8)⟩,
    ⟨.or, (.gate 1), (.gate 3)⟩,
    ⟨.and, (.gate 1), (.gate 3)⟩,
    ⟨.and, (.gate 12), (.gate 5)⟩,
    ⟨.or, (.gate 13), (.gate 14)⟩,
    ⟨.or, (.gate 7), (.gate 9)⟩,
    ⟨.and, (.gate 7), (.gate 9)⟩,
    ⟨.and, (.gate 16), (.gate 11)⟩,
    ⟨.or, (.gate 17), (.gate 18)⟩,
    ⟨.or, (.gate 15), (.gate 19)⟩]

def popcount (x : Nat) : Nat := (List.range 9).countP (fun i => x.testBit i)

theorem t2Circuit9_size : t2Circuit9.length = 21 := by decide

set_option maxRecDepth 100000 in
/-- The circuit's last gate equals "at least two of x₀..x₈ are 1" on every input. -/
theorem t2Circuit9_correct :
    ∀ x : Fin 512, (evalGates x.val t2Circuit9 #[]).back! = decide (2 ≤ popcount x.val) := by
  decide +kernel

/-! ## 3. Razborov-Rudich combinatorial core -/

/-- Let `all` list every truth table once and `prf` list the truth tables of a
pseudorandom family (one per key). Suppose a property `Γ` is *large*: it holds on at
least a `d/D` fraction of `all`; and *almost useful*: it holds on at most an `e/D`
fraction of `prf`. Then testing `Γ` distinguishes the two lists:
`Pr_all[Γ] - Pr_prf[Γ] ≥ (d - e)/D`, written without division. -/
theorem rr_core {α : Type} (Γ : α → Bool) (all prf : List α) (d e D : Nat)
    (hLarge : d * all.length ≤ all.countP Γ * D)
    (hUseful : prf.countP Γ * D ≤ e * prf.length) :
    prf.countP Γ * all.length * D + d * all.length * prf.length
      ≤ all.countP Γ * prf.length * D + e * prf.length * all.length := by
  have h1 : d * all.length * prf.length ≤ all.countP Γ * D * prf.length :=
    Nat.mul_le_mul_right _ hLarge
  have h2 : prf.countP Γ * D * all.length ≤ e * prf.length * all.length :=
    Nat.mul_le_mul_right _ hUseful
  have e1 : all.countP Γ * D * prf.length = all.countP Γ * prf.length * D := by
    rw [Nat.mul_assoc, Nat.mul_comm D, ← Nat.mul_assoc]
  have e2 : prf.countP Γ * D * all.length = prf.countP Γ * all.length * D := by
    rw [Nat.mul_assoc, Nat.mul_comm D, ← Nat.mul_assoc]
  rw [e1] at h1; rw [e2] at h2
  omega

/-- Exact usefulness (Γ never holds on a pseudorandom table): advantage is at least d/D. -/
theorem rr_core_exact {α : Type} (Γ : α → Bool) (all prf : List α) (d D : Nat)
    (hLarge : d * all.length ≤ all.countP Γ * D)
    (hUseful : ∀ y ∈ prf, Γ y = false) :
    prf.countP Γ = 0 ∧ d * all.length ≤ all.countP Γ * D := by
  refine ⟨?_, hLarge⟩
  rw [List.countP_eq_zero]
  intro y hy; simp [hUseful y hy]

#print axioms grid_lemma
#print axioms t2Circuit9_size
#print axioms t2Circuit9_correct
#print axioms rr_core
#print axioms rr_core_exact
-- sanity: rr_core holds vacuously for empty lists
example (Γ : Nat → Bool) : True := by
  have := rr_core Γ [] [] 5 0 1 (by simp) (by simp); trivial
