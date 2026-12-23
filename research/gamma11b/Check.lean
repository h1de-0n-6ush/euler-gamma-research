import Mathlib

namespace Gamma11B

open Finset

/-- Telescoping: the compressed coefficients a_{qj}=P_j-P_{j-1} sum to the
last prefix value. -/
theorem telescope (P : ℕ → ℤ) (t : ℕ) (h0 : P 0 = 0) :
    ∑ j ∈ Finset.range t, (P (j+1) - P j) = P t := by
  rw [Finset.sum_range_sub P t, h0, sub_zero]

/-- Prefix sums of C_2(j)=2*1_{2|j}-1 are 0 or -1. -/
theorem C2_prefix (t : ℕ) :
    ∑ j ∈ Finset.range t, (2 * (if 2 ∣ (j+1) then (1:ℤ) else 0) - 1) = -((t % 2 : ℕ) : ℤ) := by
  induction t with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    by_cases h : 2 ∣ n + 1
    · have hmod : (n+1) % 2 = 0 := Nat.dvd_iff_mod_eq_zero.mp h
      have h1 : (n % 2) = 1 := by omega
      simp [h, hmod, h1]
    · have hmod : (n+1) % 2 = 1 := by omega
      have h1 : (n % 2) = 0 := by omega
      have hnd : ¬ (2 ∣ n+1) := h
      simp [hnd, hmod, h1]

/-- Prefix sums of C_3(j)=3*1_{3|j}-1: exact formula. -/
theorem C3_prefix (t : ℕ) :
    ∑ j ∈ Finset.range t, (3 * (if 3 ∣ (j+1) then (1:ℤ) else 0) - 1)
      = 3 * ((t / 3 : ℕ) : ℤ) - (t : ℤ) := by
  induction t with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    have hdiv : (n + 1) / 3 = n / 3 + if 3 ∣ n + 1 then 1 else 0 := by
      have ha := Nat.div_add_mod (n+1) 3
      have hb := Nat.div_add_mod n 3
      have h3 : (n+1) % 3 < 3 := Nat.mod_lt _ (by decide)
      have h4 : n % 3 < 3 := Nat.mod_lt _ (by decide)
      by_cases h : 3 ∣ n + 1
      · have hm : (n+1) % 3 = 0 := Nat.dvd_iff_mod_eq_zero.mp h
        rw [if_pos h]; omega
      · have hm : (n+1) % 3 ≠ 0 := fun hh => h (Nat.dvd_iff_mod_eq_zero.mpr hh)
        rw [if_neg h]; omega
    rw [hdiv]
    by_cases h : 3 ∣ n + 1 <;> simp [h] <;> ring

end Gamma11B

namespace Gamma11B

open Finset

/-- Telescoping of the rounding deviations. -/
theorem rounding_telescope
    (L : ℝ) (P H : ℕ → ℝ) (t : ℕ)
    (hP0 : P 0 = 0) (hH0 : H 0 = 0)
    (hbound : ∀ j ≤ t, |P j - H j| ≤ L / 2) :
    |∑ j ∈ Finset.range t, ((P (j+1) - P j) - (H (j+1) - H j))| ≤ L / 2 := by
  have hsum : ∑ j ∈ Finset.range t, ((P (j+1) - P j) - (H (j+1) - H j)) = P t - H t := by
    rw [Finset.sum_sub_distrib, Finset.sum_range_sub P t, Finset.sum_range_sub H t, hP0, hH0]
    ring
  rw [hsum]
  simpa using hbound t le_rfl

/-- General compressed prefix bound: if the prefix deviations are at most L/2
and each floor error is at most 1, then the compressed partial sum differs
from the unrounded one by at most (L/2 + t)/D. -/
theorem compressed_prefix_bound
    (D L : ℝ) (hD : 0 < D) (P H f : ℕ → ℝ) (t : ℕ)
    (hP0 : P 0 = 0) (hH0 : H 0 = 0)
    (hbound : ∀ j ≤ t, |P j - H j| ≤ L / 2)
    (hfloor : ∀ j < t, |(H (j+1) - H j) - D * f j| ≤ 1) :
    |∑ j ∈ Finset.range t, ((P (j+1) - P j) / D - f j)| ≤ (L / 2 + (t : ℝ)) / D := by
  have hsplit : ∀ j ∈ Finset.range t,
      ((P (j+1) - P j) / D - f j)
        = ((P (j+1) - P j) - (H (j+1) - H j)) / D
          + ((H (j+1) - H j) - D * f j) / D := by
    intro j hj
    field_simp
    ring
  rw [Finset.sum_congr rfl hsplit, Finset.sum_add_distrib, ← Finset.sum_div, ← Finset.sum_div]
  have hA : |∑ j ∈ Finset.range t, ((P (j+1) - P j) - (H (j+1) - H j))| ≤ L / 2 :=
    rounding_telescope L P H t hP0 hH0 hbound
  have hB : |∑ j ∈ Finset.range t, ((H (j+1) - H j) - D * f j)| ≤ (t : ℝ) := by
    calc |∑ j ∈ Finset.range t, ((H (j+1) - H j) - D * f j)|
        ≤ ∑ j ∈ Finset.range t, |(H (j+1) - H j) - D * f j| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ j ∈ Finset.range t, (1 : ℝ) := by
          apply Finset.sum_le_sum
          intro j hj
          exact hfloor j (Finset.mem_range.mp hj)
      _ = t := by simp
  calc |(∑ j ∈ Finset.range t, ((P (j+1) - P j) - (H (j+1) - H j))) / D
          + (∑ j ∈ Finset.range t, ((H (j+1) - H j) - D * f j)) / D|
      ≤ |(∑ j ∈ Finset.range t, ((P (j+1) - P j) - (H (j+1) - H j))) / D|
          + |(∑ j ∈ Finset.range t, ((H (j+1) - H j) - D * f j)) / D| := abs_add_le _ _
    _ = |∑ j ∈ Finset.range t, ((P (j+1) - P j) - (H (j+1) - H j))| / D
          + |∑ j ∈ Finset.range t, ((H (j+1) - H j) - D * f j)| / D := by
          rw [abs_div, abs_div, abs_of_pos hD]
    _ ≤ (L / 2) / D + (t : ℝ) / D := by
          gcongr
    _ = (L / 2 + (t : ℝ)) / D := by ring

def okBound (L : ℤ) (ps : List ℤ) : Bool :=
  ps.all fun p => decide (-L < 2 * p ∧ 2 * p ≤ L)

def okCong (L : ℤ) (P R : List ℤ) : Bool :=
  (P.zip R).all fun pr => decide (L ∣ (pr.1 - pr.2))

theorem n2_certificate :
    okBound 2 [0, 1, 0, 1, 0, 0, 1] = true ∧
    okCong 2 [-18] [0] = true ∧
    okCong 2 [-17, -27] [1, 1] = true ∧
    okCong 2 [-17, -27, -15, -19] [1, 1, 1, 1] = true ∧
    ((-18) + (-17) + (-10) + (-17) + (-10) + 12 + (-4) : ℤ) = -64 := by
  native_decide

theorem n3_certificate :
    ((-100) + 50 + (-30) + (-99) + (-48) + (-99) + (-48) + 66 + (-24) : ℤ) = -332 := by
  norm_num

end Gamma11B
