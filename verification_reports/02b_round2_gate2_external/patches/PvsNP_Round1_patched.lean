/-!
# P vs NP attempt log, round 1: Lean 4 formalizations

Core Lean 4 only (no Mathlib). Checked with Lean 4.37.1.
No `sorry`, no `axiom`, no `admit`; `#print axioms` at the end lists what each result uses.

What is formalized:

1. `PvsNP.Abstract.P_eq_NP_iff`: the abstract shape of
   "P = NP if and only if some (any) NP-complete language is in P".
2. `PvsNP.ED.nodup_iff_adjDistinct`: in a sorted list, all entries are distinct iff
   neighbouring entries are distinct. This is the correctness core of the Element
   Distinctness circuit in Result B (sort, then compare neighbours).
3. `PvsNP.ED.injective_iff_groupPairs`: correctness core of the earlier report's
   "pairs of groups" circuit (its Proposition 2).
4. `PvsNP.Columnsort.*`: the counting part of Result B. These cover the columnsort shape
   conditions, the work bound `W τ e ≤ 2^e * 4^(D τ e)`, and the logarithm-free depth bound
   `2^j (e-3) ≤ 3^j (τ-3) → D τ e ≤ j`.

What is NOT formalized (stated honestly):
* Leighton's theorem that columnsort sorts (r ≥ 2(s-1)^2, s ∣ r) is used, not proved here.
  It is tested by computer in `ed_local.py`.
* Circuits, oracle gates and Turing machines are not modelled. Result A, the oracle
  construction, is a pen-and-paper proof only.
-/

namespace PvsNP

/-! ## 1. Abstract "P = NP ↔ complete language ∈ P" -/
namespace Abstract

variable {Lang : Type}

/-- `L` is complete for the class `NP` under the reducibility relation `Red`. -/
def Complete (Red : Lang → Lang → Prop) (NP : Lang → Prop) (L : Lang) : Prop :=
  NP L ∧ ∀ A, NP A → Red A L

/-- If `P ⊆ NP` and `P` is closed downward under `Red`, then for any `NP`-complete `L`,
the classes coincide iff `L ∈ P`. With `Red` = polynomial-time many-one reductions and
`L` = 3-SAT this is the textbook statement "P = NP ↔ 3-SAT ∈ P". -/
theorem P_eq_NP_iff (Red : Lang → Lang → Prop) (P NP : Lang → Prop)
    (hsub : ∀ A, P A → NP A)
    (hclosed : ∀ A B, Red A B → P B → P A)
    (L : Lang) (hL : Complete Red NP L) :
    (∀ A, P A ↔ NP A) ↔ P L := by
  constructor
  · intro h
    exact (h L).mpr hL.1
  · intro hPL A
    exact ⟨hsub A, fun hA => hclosed A L (hL.2 A hA) hPL⟩

end Abstract

/-! ## 2. Element Distinctness correctness cores -/
namespace ED

/-- Neighbouring entries differ. -/
def AdjDistinct : List Nat → Prop
  | [] => True
  | [_] => True
  | a :: b :: t => a ≠ b ∧ AdjDistinct (b :: t)

/-- In a sorted list, duplicates are always neighbours. -/
theorem nodup_iff_adjDistinct : ∀ (l : List Nat), l.Pairwise (· ≤ ·) → (l.Nodup ↔ AdjDistinct l)
  | [], _ => by simp [AdjDistinct]
  | [_], _ => by simp [AdjDistinct]
  | a :: b :: t, hs => by
    have hs' := List.pairwise_cons.mp hs
    have ih := nodup_iff_adjDistinct (b :: t) hs'.2
    constructor
    · intro hnd
      have h1 := List.nodup_cons.mp hnd
      refine ⟨?_, ih.mp h1.2⟩
      intro hab
      apply h1.1
      rw [hab]
      exact List.mem_cons_self
    · intro hadj
      apply List.nodup_cons.mpr
      refine ⟨?_, ih.mpr hadj.2⟩
      intro hmem
      have hab_le : a ≤ b := hs'.1 b List.mem_cons_self
      have hb_min : ∀ x, x ∈ b :: t → b ≤ x := by
        intro x hx
        cases List.mem_cons.mp hx with
        | inl h => rw [h]; exact Nat.le_refl _
        | inr h => exact (List.pairwise_cons.mp hs'.2).1 x h
      exact hadj.1 (Nat.le_antisymm hab_le (hb_min a hmem))

/-- A map is injective iff it is injective on every union of two groups
(for any grouping `g`). -/
theorem injective_iff_groupPairs {α β γ : Type} (f : α → β) (g : α → γ) :
    (∀ a b, f a = f b → a = b) ↔
    (∀ i j : γ, ∀ a b, (g a = i ∨ g a = j) → (g b = i ∨ g b = j) → f a = f b → a = b) := by
  constructor
  · intro h i j a b _ _ hab
    exact h a b hab
  · intro h a b hab
    exact h (g a) (g b) a b (Or.inl rfl) (Or.inr rfl) hab

end ED

/-! ## 3. Columnsort recursion: shape, work and depth (counting part of Result B)

Sorting `2^e` keys: if the size is small (`e ≤ τ` or `e ≤ 3`) use one base sorter. Otherwise
lay the keys out as an `r × s` matrix with `s = 2^a`, `r = 2^(e-a)`, `a = ⌊(e-1)/3⌋`. Then run
columnsort. That is four rounds of column sorts, each recursive. In the fourth round the first and
last columns hold only `r/2` real keys.
`W τ e` = total number of keys passing through base sorters (gates = ℓ · W). -/
namespace Columnsort

/-- Column-count exponent: `s = 2^(a e)`. -/
def a (e : Nat) : Nat := (e - 1) / 3

/-- Columnsort's preconditions, in exponent form, for `e ≥ 4`:
at least two columns, `r ≥ 2 s^2` (which gives Leighton's `r ≥ 2 (s-1)^2`), and `s ∣ r`. -/
theorem shape (e : Nat) (h : 4 ≤ e) :
    1 ≤ a e ∧ 2 * a e + 1 ≤ e - a e ∧ a e ≤ e - a e := by
  unfold a; omega

/-- The exponent shrinks geometrically: `3 (e' - 3) ≤ 2 (e - 3)` with `e' = e - a e`. -/
theorem shrink (e : Nat) (h : 4 ≤ e) : 3 * (e - a e - 3) ≤ 2 * (e - 3) := by
  unfold a; omega

/-- Base case: a single sorter on at most `2^max(τ,3)` keys. -/
def Base (τ e : Nat) : Prop := e ≤ τ ∨ e ≤ 3

instance (τ e : Nat) : Decidable (Base τ e) := by
  unfold Base; infer_instance

/-- Recursion depth. -/
def D (τ e : Nat) : Nat :=
  if h : Base τ e then 0 else 1 + D τ (e - a e)
termination_by e
decreasing_by unfold Base at h; unfold a; omega

/-- Work: keys passing through base sorters when sorting `2^e` keys. -/
def W (τ e : Nat) : Nat :=
  if h : Base τ e then 2 ^ e
  else 3 * 2 ^ a e * W τ (e - a e) + (2 ^ a e - 1) * W τ (e - a e) + 2 * W τ (e - a e - 1)
termination_by e
decreasing_by all_goals (unfold Base at h; unfold a; omega)

theorem D_base {τ e : Nat} (h : Base τ e) : D τ e = 0 := by
  rw [D]; simp [h]

theorem D_step {τ e : Nat} (h : ¬ Base τ e) : D τ e = 1 + D τ (e - a e) := by
  rw [D]; simp [h]

theorem W_base {τ e : Nat} (h : Base τ e) : W τ e = 2 ^ e := by
  rw [W]; simp [h]

theorem W_step {τ e : Nat} (h : ¬ Base τ e) :
    W τ e = 3 * 2 ^ a e * W τ (e - a e) + (2 ^ a e - 1) * W τ (e - a e) + 2 * W τ (e - a e - 1) := by
  rw [W]; simp [h]

/-- Depth is monotone in the size. -/
theorem D_mono (τ : Nat) : ∀ e₂ e₁, e₁ ≤ e₂ → D τ e₁ ≤ D τ e₂ := by
  intro e₂
  induction e₂ using Nat.strongRecOn with
  | _ e₂ ih =>
    intro e₁ h12
    by_cases h1 : Base τ e₁
    · rw [D_base h1]; exact Nat.zero_le _
    · have h2 : ¬ Base τ e₂ := by
        unfold Base at h1 ⊢; omega
      rw [D_step h1, D_step h2]
      have hlt : e₂ - a e₂ < e₂ := by unfold Base at h2; unfold a; omega
      have hle : e₁ - a e₁ ≤ e₂ - a e₂ := by unfold a; omega
      have := ih (e₂ - a e₂) hlt (e₁ - a e₁) hle
      omega

/-- (A - 1) * Y + Y = A * Y for A ≥ 1. -/
theorem pred_mul_add {A Y : Nat} (hA : 1 ≤ A) : (A - 1) * Y + Y = A * Y := by
  have h := Nat.succ_mul (A - 1) Y
  rw [Nat.succ_eq_add_one, Nat.sub_add_cancel hA] at h
  exact h.symm

/-- Work bound: at most `4^D` passes per key. -/
theorem W_le (τ : Nat) : ∀ e, W τ e ≤ 2 ^ e * 4 ^ D τ e := by
  intro e
  induction e using Nat.strongRecOn with
  | _ e ih =>
    by_cases h : Base τ e
    · rw [W_base h, D_base h]; simp
    · rw [W_step h, D_step h]
      have he : 4 ≤ e := by unfold Base at h; omega
      -- names for the pieces
      have hlt1 : e - a e < e := by unfold a; omega
      have hlt2 : e - a e - 1 < e := by unfold a; omega
      have ih1 := ih (e - a e) hlt1
      have ih2 := ih (e - a e - 1) hlt2
      have hmono : D τ (e - a e - 1) ≤ D τ (e - a e) := D_mono τ (e - a e) (e - a e - 1) (by omega)
      have hX : 4 ^ D τ (e - a e - 1) ≤ 4 ^ D τ (e - a e) := Nat.pow_le_pow_right (by decide) hmono
      -- 2^e = 2^(a e) * 2^(e - a e)
      have hsplit : 2 ^ e = 2 ^ a e * 2 ^ (e - a e) := by
        rw [← Nat.pow_add]; congr 1; unfold a; omega
      -- 2^(e - a e) = 2 * 2^(e - a e - 1)
      have hhalf : 2 ^ (e - a e) = 2 * 2 ^ (e - a e - 1) := by
        have : e - a e = (e - a e - 1) + 1 := by unfold a; omega
        rw [this, Nat.pow_succ, Nat.mul_comm]; simp
      have h4 : 4 ^ (1 + D τ (e - a e)) = 4 * 4 ^ D τ (e - a e) := by
        rw [Nat.pow_add, Nat.pow_one]
      -- abbreviations
      generalize hA : 2 ^ a e = A at *
      generalize hP : 2 ^ (e - a e) = P at *
      generalize hQ : 2 ^ (e - a e - 1) = Q at *
      generalize hXd : 4 ^ D τ (e - a e) = X at *
      generalize hX'd : 4 ^ D τ (e - a e - 1) = X' at *
      generalize hW1 : W τ (e - a e) = W1 at *
      generalize hW2 : W τ (e - a e - 1) = W2 at *
      have hA1 : 1 ≤ A := by rw [← hA]; exact Nat.one_le_two_pow
      rw [hsplit, h4]
      -- W2 ≤ Q * X' ≤ Q * X, so 2 * W2 ≤ 2 * Q * X = P * X
      have hW2' : 2 * W2 ≤ P * X := by
        have t1 : W2 ≤ Q * X := Nat.le_trans ih2 (Nat.mul_le_mul_left Q hX)
        have t2 : 2 * W2 ≤ 2 * (Q * X) := Nat.mul_le_mul_left 2 t1
        rw [hhalf, Nat.mul_assoc]; exact t2
      generalize hY : P * X = Y at *
      have b1 : 3 * A * W1 ≤ 3 * A * Y := Nat.mul_le_mul_left (3 * A) ih1
      have b2 : (A - 1) * W1 ≤ (A - 1) * Y := Nat.mul_le_mul_left (A - 1) ih1
      have hsum : 3 * A * W1 + (A - 1) * W1 + 2 * W2 ≤ 3 * A * Y + (A - 1) * Y + Y := by omega
      have hpm : (A - 1) * Y + Y = A * Y := pred_mul_add hA1
      have hr1 : 3 * A * Y = 3 * (A * Y) := Nat.mul_assoc 3 A Y
      have hgoal : A * P * (4 * X) = 4 * (A * Y) := by
        rw [← hY]; ac_rfl
      rw [hgoal]
      omega

/-- Depth bound with no logarithms: `2^j (e-3) ≤ 3^j (τ-3)` forces depth `≤ j`.
(So `D ≤ ⌈log_{3/2}((e-3)/(τ-3))⌉`.) -/
theorem D_le (τ : Nat) : ∀ j e, 2 ^ j * (e - 3) ≤ 3 ^ j * (τ - 3) → D τ e ≤ j := by
  intro j
  induction j with
  | zero =>
    intro e h
    simp at h
    have hb : Base τ e := by unfold Base; omega
    rw [D_base hb]; exact Nat.le_refl 0
  | succ j ih =>
    intro e h
    by_cases hb : Base τ e
    · rw [D_base hb]; exact Nat.zero_le _
    · rw [D_step hb]
      have he : 4 ≤ e := by unfold Base at hb; omega
      have hs := shrink e he
      have k1 : 2 ^ j * (3 * (e - a e - 3)) ≤ 2 ^ j * (2 * (e - 3)) := Nat.mul_le_mul_left _ hs
      have k2 : 2 ^ j * (3 * (e - a e - 3)) = 3 * (2 ^ j * (e - a e - 3)) := by ac_rfl
      have k3 : 2 ^ j * (2 * (e - 3)) = 2 ^ (j + 1) * (e - 3) := by
        rw [Nat.pow_succ]; ac_rfl
      have k4 : 3 ^ (j + 1) * (τ - 3) = 3 * (3 ^ j * (τ - 3)) := by
        rw [Nat.pow_succ]; ac_rfl
      rw [k2, k3] at k1
      rw [k4] at h
      have k5 : 3 * (2 ^ j * (e - a e - 3)) ≤ 3 * (3 ^ j * (τ - 3)) := Nat.le_trans k1 h
      have k6 : 2 ^ j * (e - a e - 3) ≤ 3 ^ j * (τ - 3) := Nat.le_of_mul_le_mul_left k5 (by decide)
      have := ih (e - a e) k6
      omega

/-- Result B, counting part: if `2^j (e-3) ≤ 3^j (τ-3)` then the work is at most `2^e · 4^j`.
With ℓ-bit keys the sorting stage uses `ℓ · W ≤ n · 4^j` oracle gates (n = ℓ · 2^e). -/
theorem W_le_of (τ j e : Nat) (h : 2 ^ j * (e - 3) ≤ 3 ^ j * (τ - 3)) : W τ e ≤ 2 ^ e * 4 ^ j :=
  Nat.le_trans (W_le τ e) (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) (D_le τ j e h)))

/- Sanity checks against the Python recurrence (`ed_local.py`, part [2]).
Gate 2 patch: the original `#guard` tests ran compiled code (tests, not proofs). They are
now theorems checked by the kernel; `simp` unfolds the well-founded definitions using their
equation lemmas, with no `native_decide`. -/
theorem W_3_5 : W 3 5 = 464 := by simp (config := { decide := true }) [W, a]
theorem W_3_6 : W 3 6 = 3376 := by simp (config := { decide := true }) [W, a]
theorem W_4_8 : W 4 8 = 14176 := by simp (config := { decide := true }) [W, a]
theorem W_6_12 : W 6 12 = 244096 := by simp (config := { decide := true }) [W, a]
theorem D_3_8 : D 3 8 = 4 := by simp (config := { decide := true }) [D, a]

end Columnsort
end PvsNP

-- Gate 2 patch: axioms of every theorem (the original printed 6 of 14)
#print axioms PvsNP.Abstract.P_eq_NP_iff
#print axioms PvsNP.ED.nodup_iff_adjDistinct
#print axioms PvsNP.ED.injective_iff_groupPairs
#print axioms PvsNP.Columnsort.shape
#print axioms PvsNP.Columnsort.shrink
#print axioms PvsNP.Columnsort.D_base
#print axioms PvsNP.Columnsort.D_step
#print axioms PvsNP.Columnsort.W_base
#print axioms PvsNP.Columnsort.W_step
#print axioms PvsNP.Columnsort.D_mono
#print axioms PvsNP.Columnsort.pred_mul_add
#print axioms PvsNP.Columnsort.W_le
#print axioms PvsNP.Columnsort.D_le
#print axioms PvsNP.Columnsort.W_le_of
#print axioms PvsNP.Columnsort.W_3_5
#print axioms PvsNP.Columnsort.W_3_6
#print axioms PvsNP.Columnsort.W_4_8
#print axioms PvsNP.Columnsort.W_6_12
#print axioms PvsNP.Columnsort.D_3_8
