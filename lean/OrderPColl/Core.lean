import Mathlib.Tactic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.ZMod.Basic

/-!
# Defect identities of Cameron–Liebler line classes of PG(3, p^h)

Finite-sum and integer-arithmetic core of the paper *Defect identities and collineations of order p of
Cameron–Liebler line classes of PG(3, p^h)*.

Contents:
  * `spread` and Lemma 2.3 (spread bound, equality case, parity);
  * Lemma 2.2 (global second-moment algebra);
  * Proposition 3.2 (pencil-defect identity);
  * Proposition 3.4 (pencil-sum identities);
  * Theorem 4.1 (elation-defect identity, polynomial elimination);
  * Theorem 5.3 (a),(c),(d) and Corollary 5.5 arithmetic;
  * Lemma 6.1 (fixed-pencil arithmetic);
  * Lemma 5.1 (`OrderPColl.RootGroup`): invariant subspaces of `exp(aN)`.
-/

namespace OrderPColl

open Finset

/-! ## Spreads (Lemma 2.3) -/

/-- The spread `δ(v) = m Σ v_i² − (Σ v_i)²` of `m = card ι` integers. -/
def spread {ι : Type*} [Fintype ι] (v : ι → ℤ) : ℤ :=
  (Fintype.card ι : ℤ) * (∑ i, (v i) ^ 2) - (∑ i, v i) ^ 2

lemma spread_fin {m : ℕ} (v : Fin m → ℤ) :
    spread v = (m : ℤ) * (∑ i, (v i) ^ 2) - (∑ i, v i) ^ 2 := by
  simp [spread]

lemma int_mul_pred_nonneg (z : ℤ) : 0 ≤ z * (z - 1) := by
  rcases lt_or_ge z 0 with h | h
  · exact mul_nonneg_of_nonpos_of_nonpos (le_of_lt h) (by omega)
  · rcases (by omega : z = 0 ∨ 1 ≤ z) with h0 | h1
    · simp [h0]
    · exact mul_nonneg (by omega) (by omega)

lemma int_eq_zero_or_one_of_mul_pred_eq_zero {z : ℤ} (h : z * (z - 1) = 0) :
    z = 0 ∨ z = 1 := by
  rcases mul_eq_zero.mp h with h0 | h0
  · exact Or.inl h0
  · exact Or.inr (by omega)

/-- Lemma 2.3, lower bound. -/
theorem spread_ge {m : ℕ} (hm : 0 < m) (v : Fin m → ℤ) :
    (∑ i, v i) % (m : ℤ) * ((m : ℤ) - (∑ i, v i) % (m : ℤ)) ≤ spread v := by
  set S : ℤ := ∑ i, v i with hSdef
  set q : ℤ := S / (m : ℤ) with hqdef
  set r : ℤ := S % (m : ℤ) with hrdef
  have hmz : (m : ℤ) ≠ 0 := by omega
  have hr0 : 0 ≤ r := Int.emod_nonneg S hmz
  have hrm : r < (m : ℤ) := Int.emod_lt_of_pos S (by omega)
  have hSqr : S = (m : ℤ) * q + r := by
    have := Int.mul_ediv_add_emod S (m : ℤ)
    rw [← hqdef, ← hrdef] at this
    omega
  set w : Fin m → ℤ := fun i => v i - q with hwdef
  have hwsum : ∑ i, w i = r := by
    have h1 : ∑ i, w i = (∑ i, v i) - ∑ _i : Fin m, q := by
      simp [hwdef, Finset.sum_sub_distrib]
    rw [h1]
    simp [Finset.card_univ, Fintype.card_fin]
    omega
  have hsq : ∑ i, (v i) ^ 2 = (m : ℤ) * q ^ 2 + 2 * q * r + ∑ i, (w i) ^ 2 := by
    have hterm : ∀ i, (v i) ^ 2 = q ^ 2 + (2 * q) * w i + (w i) ^ 2 := by
      intro i
      have : v i = q + w i := by simp [hwdef]
      rw [this]; ring
    have hsumq : ∑ _i : Fin m, q ^ 2 = (m : ℤ) * q ^ 2 := by
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    have hsumw : ∑ i, (2 * q) * w i = 2 * q * r := by
      rw [← Finset.mul_sum, hwsum]
    calc ∑ i, (v i) ^ 2 = ∑ i, (q ^ 2 + (2 * q) * w i + (w i) ^ 2) := by
          exact Finset.sum_congr rfl (fun i _ => hterm i)
      _ = ∑ _i : Fin m, q ^ 2 + ∑ i, (2 * q) * w i + ∑ i, (w i) ^ 2 := by
          rw [Finset.sum_add_distrib, Finset.sum_add_distrib]
      _ = (m : ℤ) * q ^ 2 + 2 * q * r + ∑ i, (w i) ^ 2 := by
          rw [hsumq, hsumw]
  have hwid : ∑ i, (w i) ^ 2 = r + ∑ i, w i * (w i - 1) := by
    have : ∀ i, (w i) ^ 2 = w i + w i * (w i - 1) := by intro i; ring
    calc ∑ i, (w i) ^ 2 = ∑ i, (w i + w i * (w i - 1)) := Finset.sum_congr rfl (fun i _ => this i)
      _ = ∑ i, w i + ∑ i, w i * (w i - 1) := Finset.sum_add_distrib
      _ = r + ∑ i, w i * (w i - 1) := by rw [hwsum]
  have hnn : 0 ≤ ∑ i, w i * (w i - 1) :=
    Finset.sum_nonneg (fun i _ => int_mul_pred_nonneg (w i))
  have hsp : spread v = r * ((m : ℤ) - r) + (m : ℤ) * ∑ i, w i * (w i - 1) := by
    rw [spread_fin, hsq, hwid]
    have hS' : (∑ i, v i) = (m : ℤ) * q + r := by rw [← hSdef]; exact hSqr
    rw [hS']
    ring
  rw [hsp]
  nlinarith [mul_nonneg (by omega : (0:ℤ) ≤ (m : ℤ)) hnn]

/-- Lemma 2.3, equality case. -/
theorem spread_eq_iff {m : ℕ} (hm : 0 < m) (v : Fin m → ℤ) :
    spread v = (∑ i, v i) % (m : ℤ) * ((m : ℤ) - (∑ i, v i) % (m : ℤ)) ↔
      ∀ i, v i = (∑ i, v i) / (m : ℤ) ∨ v i = (∑ i, v i) / (m : ℤ) + 1 := by
  set S : ℤ := ∑ i, v i with hSdef
  set q : ℤ := S / (m : ℤ) with hqdef
  set r : ℤ := S % (m : ℤ) with hrdef
  have hmz : (m : ℤ) ≠ 0 := by omega
  have hr0 : 0 ≤ r := Int.emod_nonneg S hmz
  have hrm : r < (m : ℤ) := Int.emod_lt_of_pos S (by omega)
  have hSqr : S = (m : ℤ) * q + r := by
    have := Int.mul_ediv_add_emod S (m : ℤ)
    rw [← hqdef, ← hrdef] at this
    omega
  set w : Fin m → ℤ := fun i => v i - q with hwdef
  have hwsum : ∑ i, w i = r := by
    have h1 : ∑ i, w i = (∑ i, v i) - ∑ _i : Fin m, q := by
      simp [hwdef, Finset.sum_sub_distrib]
    rw [h1]
    simp [Finset.card_univ, Fintype.card_fin]
    omega
  have hsq : ∑ i, (v i) ^ 2 = (m : ℤ) * q ^ 2 + 2 * q * r + ∑ i, (w i) ^ 2 := by
    have hterm : ∀ i, (v i) ^ 2 = q ^ 2 + (2 * q) * w i + (w i) ^ 2 := by
      intro i
      have : v i = q + w i := by simp [hwdef]
      rw [this]; ring
    have hsumq : ∑ _i : Fin m, q ^ 2 = (m : ℤ) * q ^ 2 := by
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    have hsumw : ∑ i, (2 * q) * w i = 2 * q * r := by
      rw [← Finset.mul_sum, hwsum]
    calc ∑ i, (v i) ^ 2 = ∑ i, (q ^ 2 + (2 * q) * w i + (w i) ^ 2) := by
          exact Finset.sum_congr rfl (fun i _ => hterm i)
      _ = ∑ _i : Fin m, q ^ 2 + ∑ i, (2 * q) * w i + ∑ i, (w i) ^ 2 := by
          rw [Finset.sum_add_distrib, Finset.sum_add_distrib]
      _ = (m : ℤ) * q ^ 2 + 2 * q * r + ∑ i, (w i) ^ 2 := by
          rw [hsumq, hsumw]
  have hwid : ∑ i, (w i) ^ 2 = r + ∑ i, w i * (w i - 1) := by
    have : ∀ i, (w i) ^ 2 = w i + w i * (w i - 1) := by intro i; ring
    calc ∑ i, (w i) ^ 2 = ∑ i, (w i + w i * (w i - 1)) := Finset.sum_congr rfl (fun i _ => this i)
      _ = ∑ i, w i + ∑ i, w i * (w i - 1) := Finset.sum_add_distrib
      _ = r + ∑ i, w i * (w i - 1) := by rw [hwsum]
  have hsp : spread v = r * ((m : ℤ) - r) + (m : ℤ) * ∑ i, w i * (w i - 1) := by
    rw [spread_fin, hsq, hwid]
    have hS' : (∑ i, v i) = (m : ℤ) * q + r := by rw [← hSdef]; exact hSqr
    rw [hS']
    ring
  have hnn : ∀ i ∈ (Finset.univ : Finset (Fin m)), 0 ≤ w i * (w i - 1) :=
    fun i _ => int_mul_pred_nonneg (w i)
  constructor
  · intro heq i
    have hsum0 : ∑ j, w j * (w j - 1) = 0 := by
      have h2 : (m : ℤ) * ∑ j, w j * (w j - 1) = 0 := by
        rw [hsp] at heq
        linear_combination heq
      exact (mul_eq_zero.mp h2).resolve_left hmz
    have hi : w i * (w i - 1) = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg hnn).mp hsum0 i (Finset.mem_univ i)
    rcases int_eq_zero_or_one_of_mul_pred_eq_zero hi with h0 | h1
    · left; simp [hwdef] at h0 ⊢; omega
    · right; simp [hwdef] at h1 ⊢; omega
  · intro hbal
    have hterm0 : ∀ i, w i * (w i - 1) = 0 := by
      intro i
      rcases hbal i with h0 | h1
      · have : w i = 0 := by simp [hwdef] at h0 ⊢; omega
        simp [this]
      · have : w i = 1 := by simp [hwdef] at h1 ⊢; omega
        simp [this]
    have hsum0 : ∑ j, w j * (w j - 1) = 0 := Finset.sum_eq_zero (fun i _ => hterm0 i)
    rw [hsp, hsum0]
    ring

/-- Lemma 2.3, parity: `δ ≡ (m − 1) S (mod 2)`. -/
theorem spread_parity {m : ℕ} (v : Fin m → ℤ) :
    (spread v : ZMod 2) = ((m : ZMod 2) - 1) * ((∑ i, v i : ℤ) : ZMod 2) := by
  have hsq : ∀ z : ZMod 2, z ^ 2 = z := by decide
  rw [spread_fin]
  push_cast
  have h1 : ∑ i : Fin m, ((v i : ZMod 2)) ^ 2 = ∑ i : Fin m, ((v i : ZMod 2)) := by
    exact Finset.sum_congr rfl (fun i _ => hsq _)
  rw [h1]
  have hSsq : ((∑ i : Fin m, ((v i : ZMod 2)))) ^ 2 = (∑ i : Fin m, ((v i : ZMod 2))) := hsq _
  rw [hSsq]
  ring

/-- Lemma 2.3, corollaries: `δ = 0` for `m = 1`, and `δ` is even for odd `m`. -/
theorem spread_zero_of_card_one {ι : Type*} [Fintype ι] (hc : Fintype.card ι = 1)
    (v : ι → ℤ) : spread v = 0 := by
  have h : (∑ i, v i) ^ 2 = ∑ i, (v i) ^ 2 := by
    obtain ⟨i0, hi0⟩ := Fintype.card_eq_one_iff.mp hc
    have hsum : ∑ i, v i = v i0 := by
      rw [Finset.sum_eq_single i0]
      · intro b _ hb; exact absurd (hi0 b) hb
      · intro h; exact absurd (Finset.mem_univ i0) h
    have hsq : ∑ i, (v i) ^ 2 = (v i0) ^ 2 := by
      rw [Finset.sum_eq_single i0]
      · intro b _ hb; exact absurd (hi0 b) hb
      · intro h; exact absurd (Finset.mem_univ i0) h
    rw [hsum, hsq]
  simp [spread, hc, h]

theorem spread_mod_two_of_odd {m : ℕ} (hm : Odd m) (v : Fin m → ℤ) :
    spread v % 2 = 0 := by
  have h := spread_parity v
  have h0 : ((m : ZMod 2) - 1) = 0 := by
    obtain ⟨k, hk⟩ := hm
    subst hk
    push_cast
    have h2 : (2 : ZMod 2) = 0 := by decide
    rw [h2]; ring
  rw [h0, zero_mul] at h
  have hd : ((2 : ℤ) ∣ spread v) := (ZMod.intCast_zmod_eq_zero_iff_dvd (spread v) 2).mp h
  omega


/-! ## Finite-sum algebra: moment and defect identities -/

/-- The spread `δ(v) = m Σ v_i² − (Σ v_i)²` over `ℚ`. -/
noncomputable def delta {ι : Type*} [Fintype ι] (v : ι → ℚ) : ℚ :=
  (Fintype.card ι : ℚ) * (∑ i, (v i) ^ 2) - (∑ i, v i) ^ 2

/-- Lemma 2.2, point side: if `y_P = s_P − x` has the two global sums, then the potential squares
satisfy the stated identity. -/
theorem moment_k {ι : Type*} [Fintype ι] (q x b : ℚ) (y : ι → ℚ) (hq1 : q + 1 ≠ 0)
    (hcard : (Fintype.card ι : ℚ) = (q + 1) * (q ^ 2 + 1))
    (h1 : ∑ i, y i = q * (q + 1) * x)
    (h2 : ∑ i, (y i) ^ 2 = q * (q + 1) * x * (q ^ 2 + q + 1 - x)) :
    (q + 1) * ∑ i, ((y i + b) / (q + 1)) ^ 2
      = q * x * (q ^ 2 + q + 1 - x) + 2 * q * b * x + (q ^ 2 + 1) * b ^ 2 := by
  have hsq : ∑ i, ((y i + b) / (q + 1)) ^ 2
      = (∑ i, (y i) ^ 2 + 2 * b * ∑ i, y i + (Fintype.card ι : ℚ) * b ^ 2) / (q + 1) ^ 2 := by
    calc ∑ i, ((y i + b) / (q + 1)) ^ 2
        = ∑ i, ((y i) ^ 2 + 2 * b * y i + b ^ 2) / (q + 1) ^ 2 := by
            apply Finset.sum_congr rfl; intro i _
            field_simp; ring
      _ = (∑ i, ((y i) ^ 2 + 2 * b * y i + b ^ 2)) / (q + 1) ^ 2 := by
            rw [Finset.sum_div]
      _ = (∑ i, (y i) ^ 2 + 2 * b * ∑ i, y i + (Fintype.card ι : ℚ) * b ^ 2) / (q + 1) ^ 2 := by
            congr 1
            rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
            have hc : ∑ _i : ι, b ^ 2 = (Fintype.card ι : ℚ) * b ^ 2 := by
              rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
            rw [hc]
  rw [hsq, h1, h2, hcard]
  field_simp

/-- Lemma 2.2, plane side (same algebra with `y_π = n_π − x`). -/
theorem moment_t {ι : Type*} [Fintype ι] (q x a : ℚ) (y : ι → ℚ) (hq1 : q + 1 ≠ 0)
    (hcard : (Fintype.card ι : ℚ) = (q + 1) * (q ^ 2 + 1))
    (h1 : ∑ i, y i = q * (q + 1) * x)
    (h2 : ∑ i, (y i) ^ 2 = q * (q + 1) * x * (q ^ 2 + q + 1 - x)) :
    (q + 1) * ∑ i, ((y i + a) / (q + 1)) ^ 2
      = q * x * (q ^ 2 + q + 1 - x) + 2 * q * a * x + (q ^ 2 + 1) * a ^ 2 := by
  have hsq : ∑ i, ((y i + a) / (q + 1)) ^ 2
      = (∑ i, (y i) ^ 2 + 2 * a * ∑ i, y i + (Fintype.card ι : ℚ) * a ^ 2) / (q + 1) ^ 2 := by
    calc ∑ i, ((y i + a) / (q + 1)) ^ 2
        = ∑ i, ((y i) ^ 2 + 2 * a * y i + a ^ 2) / (q + 1) ^ 2 := by
            apply Finset.sum_congr rfl; intro i _
            field_simp; ring
      _ = (∑ i, ((y i) ^ 2 + 2 * a * y i + a ^ 2)) / (q + 1) ^ 2 := by
            rw [Finset.sum_div]
      _ = (∑ i, (y i) ^ 2 + 2 * a * ∑ i, y i + (Fintype.card ι : ℚ) * a ^ 2) / (q + 1) ^ 2 := by
            congr 1
            rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
            have hc : ∑ _i : ι, a ^ 2 = (Fintype.card ι : ℚ) * a ^ 2 := by
              rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
            rw [hc]
  rw [hsq, h1, h2, hcard]
  field_simp

/-- Proposition 3.2 (pencil-defect identity), non-class line `c = 0`. -/
theorem pencil_defect_identity_zero
    {R Sig : Type*} [Fintype R] [Fintype Sig]
    (q x a b kP tPi : ℚ) (k : R → ℚ) (t : Sig → ℚ)
    (hcardR : (Fintype.card R : ℚ) = q) (hcardS : (Fintype.card Sig : ℚ) = q)
    (hx : x = a + b)
    (hs : a + (q + 1) * kP = s) (hn : b + (q + 1) * tPi = n)
    (hK : ∑ i, k i = b - kP) (hT : ∑ i, t i = a - tPi)
    (hpen : (q + 1) * (kP ^ 2 + ∑ i, (k i) ^ 2 + tPi ^ 2 + ∑ i, (t i) ^ 2)
      = a * (a + q) + b * (b + q)) :
    (s - x) ^ 2 + (n - x) ^ 2 + (q + 1) * (delta k + delta t) = q ^ 2 * x := by
  subst hs hn hx
  unfold delta
  rw [hcardR, hcardS, hK, hT]
  linear_combination q * hpen

/-- Proposition 3.2 (pencil-defect identity), class line `c = 1`. -/
theorem pencil_defect_identity_one
    {R Sig : Type*} [Fintype R] [Fintype Sig]
    (q x a b kP tPi : ℚ) (k : R → ℚ) (t : Sig → ℚ)
    (hcardR : (Fintype.card R : ℚ) = q) (hcardS : (Fintype.card Sig : ℚ) = q)
    (hx : x = a + b)
    (hs : a + (q + 1) * kP = s) (hn : b + (q + 1) * tPi = n)
    (hK : ∑ i, k i = b + q - kP) (hT : ∑ i, t i = a + q - tPi)
    (hpen : (q + 1) * (kP ^ 2 + ∑ i, (k i) ^ 2 + tPi ^ 2 + ∑ i, (t i) ^ 2)
      = a * (a + q) + b * (b + q) + q * (q + 1) ^ 2) :
    (s - x - q) ^ 2 + (n - x - q) ^ 2 + (q + 1) * (delta k + delta t)
      = q ^ 2 * (q ^ 2 + 1 - x) := by
  subst hs hn hx
  unfold delta
  rw [hcardR, hcardS, hK, hT]
  linear_combination q * hpen

/-- Proposition 3.4, point side: summing the pencil over its `q + 1` lines. -/
theorem pencil_sum_k {M : Type*} [Fintype M]
    (q n u B : ℚ) (chi D : M → ℚ) (hcard : (Fintype.card M : ℚ) = q + 1)
    (hchi : ∀ m, chi m = 0 ∨ chi m = 1) (hsumchi : ∑ m, chi m = u)
    (hkey : q * n * (n + q) = q * u ^ 2 + ∑ m, (B + q * chi m) ^ 2 + ∑ m, D m) :
    ∑ m, D m = q * n * (n + q) - q * u ^ 2 - (q + 1 - u) * B ^ 2 - u * (B + q) ^ 2 := by
  have hchi2 : ∀ m, (chi m) ^ 2 = chi m := by
    intro m; rcases hchi m with h | h <;> simp [h]
  have hsumexp : ∑ m, (B + q * chi m) ^ 2 = (q + 1) * B ^ 2 + (2 * B * q + q ^ 2) * u := by
    have hsplit : ∑ m, (B + q * chi m) ^ 2
        = ∑ m, (B ^ 2 + (2 * B * q + q ^ 2) * chi m) := by
      apply Finset.sum_congr rfl
      intro m _
      linear_combination (q ^ 2) * hchi2 m
    rw [hsplit, Finset.sum_add_distrib, ← Finset.mul_sum]
    have hc : ∑ _m : M, B ^ 2 = (q + 1) * B ^ 2 := by
      rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, hcard]
    rw [hc, hsumchi]
  have hD : ∑ m, D m = q * n * (n + q) - q * u ^ 2 - ∑ m, (B + q * chi m) ^ 2 := by
    linear_combination -hkey
  rw [hD, hsumexp]
  ring

/-- Proposition 3.4, plane side. -/
theorem pencil_sum_t {M : Type*} [Fintype M]
    (q s u B : ℚ) (chi D : M → ℚ) (hcard : (Fintype.card M : ℚ) = q + 1)
    (hchi : ∀ m, chi m = 0 ∨ chi m = 1) (hsumchi : ∑ m, chi m = u)
    (hkey : q * s * (s + q) = q * u ^ 2 + ∑ m, (B + q * chi m) ^ 2 + ∑ m, D m) :
    ∑ m, D m = q * s * (s + q) - q * u ^ 2 - (q + 1 - u) * B ^ 2 - u * (B + q) ^ 2 := by
  exact pencil_sum_k q s u B chi D hcard hchi hsumchi hkey

/-- Theorem 4.1: the polynomial elimination of the elation-defect identity.  `h1` and `h2` are the
two decompositions of `Σ_{R∉H} k_R²` and `Σ_{π∌C} t_π²` obtained in the proof (Lemma 2.2, Prop. 2.1);
the conclusion is the identity in the form `Φ = ((q²−1)/q)(Dk + Dt)`. -/
theorem elation_defect_identity (q x nH d Dk Dt : ℚ) (hq : q ≠ 0) (hq1 : q + 1 ≠ 0)
    (h1 : (q * x * (q ^ 2 + q + 1 - x) + 2 * q * nH * x + (q ^ 2 + 1) * nH ^ 2) / (q + 1)
            - nH * (nH + q)
          = q * (nH - d) ^ 2
            + (x + (q + 1) * d - nH - d) * (2 * (nH - d) + q) + Dk / q)
    (h2 : (q * x * (q ^ 2 + q + 1 - x) + 2 * q * (x - nH) * x + (q ^ 2 + 1) * (x - nH) ^ 2) / (q + 1)
            - ((x + (q + 1) * d - nH) * ((x + (q + 1) * d - nH) + q)
               - 2 * d * ((q + 1) * (x - nH) + q * d) - (q ^ 2 + q + 1) * d ^ 2)
          = q * (x - nH) ^ 2 + (nH - d) * (2 * (x - nH) + q) + Dt / q) :
    (q - 1) * ((x + (q + 1) * d - nH) - nH) ^ 2
        + (q + 1) * ((q - 1) * d - q ^ 2 + x) ^ 2
        - q ^ 2 * (2 * x ^ 2 - 2 * (q ^ 2 + 1) * x + q ^ 2 * (q + 1))
      = (q ^ 2 - 1) / q * (Dk + Dt) := by
  have h := h1
  have h' := h2
  field_simp at h h' ⊢
  linear_combination (q - 1) * h + (q - 1) * h'


/-! ## `p`-adic congruences (Theorem 5.3(a), Corollary 5.5 arithmetic) -/

/-- Theorem 5.3(a): if `k_P`'s complement sum `S = b + q c − k_P` is `p^f` times an integer sum and
`p^f ∣ q`, then `k_P ≡ b (mod p^f)`. -/
theorem dvd_of_orbit_sum {p : ℤ} {f : ℕ} {q b c kP S M : ℤ} (hq : p ^ f ∣ q)
    (hS : S = b + q * c - kP) (hM : S = p ^ f * M) : p ^ f ∣ kP - b := by
  have hSd : p ^ f ∣ S := ⟨M, hM⟩
  have hqc : p ^ f ∣ q * c := dvd_mul_of_dvd_left hq c
  have hsub : p ^ f ∣ S - q * c := dvd_sub hSd hqc
  have heq : S - q * c = b - kP := by rw [hS]; ring
  rw [heq] at hsub
  simpa using dvd_neg.mpr hsub

/-- Theorem 5.3(a): the congruences `s ≡ n ≡ u ≡ x (mod p^f)`. -/
theorem padic_congruence {p : ℤ} {f : ℕ} {q a b x kP tPi s n u : ℤ} (hpq : p ^ f ∣ q)
    (hk : p ^ f ∣ kP - b) (ht : p ^ f ∣ tPi - a)
    (hx : x = a + b) (hs : s = a + (q + 1) * kP) (hn : n = b + (q + 1) * tPi)
    (hu : u = kP + tPi) :
    p ^ f ∣ s - x ∧ p ^ f ∣ n - x ∧ p ^ f ∣ u - x := by
  refine ⟨?_, ?_, ?_⟩
  · subst hs hx
    have heq : a + (q + 1) * kP - (a + b) = (kP - b) * (q + 1) + q * b := by ring
    rw [heq]
    exact dvd_add (dvd_mul_of_dvd_left hk (q + 1)) (dvd_mul_of_dvd_left hpq b)
  · subst hn hx
    have heq : b + (q + 1) * tPi - (a + b) = (tPi - a) * (q + 1) + q * a := by ring
    rw [heq]
    exact dvd_add (dvd_mul_of_dvd_left ht (q + 1)) (dvd_mul_of_dvd_left hpq a)
  · subst hu hx
    have heq : kP + tPi - (a + b) = (kP - b) + (tPi - a) := by ring
    rw [heq]
    exact dvd_add hk ht

/-- Corollary 5.5(a): an affine class (`n_H = 0`) stabilised by a group of elations of order `p^f`
has `p^f ∣ x`. -/
theorem affine_elation_congruence {p : ℤ} {f : ℕ} {nH x : ℤ} (hn : p ^ f ∣ nH)
    (h : p ^ f ∣ nH - x) : p ^ f ∣ x := by
  have := dvd_sub hn h
  simpa using this

/-- Corollary 5.5(d), arithmetic: a regular unipotent root group of order `p^f` forces
`x ≡ χ(ℓ) (mod p^f)`; with `χ(ℓ) ∈ {0, 1}` this gives `x ≡ 0` or `1 (mod p^f)`. -/
theorem regular_unipotent_congruence {p : ℤ} {f : ℕ} {q x c : ℤ} (hpq : p ^ f ∣ q)
    (hc : c = 0 ∨ c = 1) (hcard : p ^ f ∣ x * (q ^ 2 + q + 1) - c) :
    p ^ f ∣ x ∨ p ^ f ∣ x - 1 := by
  have hqq : p ^ f ∣ q ^ 2 + q := by
    have heq : q ^ 2 + q = q * (q + 1) := by ring
    rw [heq]
    exact dvd_mul_of_dvd_left hpq (q + 1)
  have hxq : p ^ f ∣ x * (q ^ 2 + q) := dvd_mul_of_dvd_right hqq x
  have hxd : p ^ f ∣ x - c := by
    have h := dvd_sub hcard hxq
    convert h using 1
    ring
  rcases hc with rfl | rfl
  · left; simpa using hxd
  · right; simpa using hxd

end OrderPColl
