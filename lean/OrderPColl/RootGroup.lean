import Mathlib.Tactic

/-!
# Invariant subspaces of `exp(aN)` (Lemma 5.1)

Let `N` be a nilpotent endomorphism of a vector space over a field `K` of characteristic `≠ 2, 3`
(in the paper `K = GF(q)`, `q` odd, and `p ≥ 5` when `N³ ≠ 0`, so `2, 6` are invertible), and let
`a ≠ 0`. Then the subspaces invariant under `exp(aN) = 1 + aN + (a²/2)N² + (a³/6)N³` are exactly
the `N`-invariant subspaces. The proof uses that `exp(aN) − 1 = aN(1 + (a/2)N + (a²/6)N²)` and
`aN = log(1 + D) = D − D²/2 + D³/3` with `D = exp(aN) − 1` (mod `N⁴ = 0`), so each of `N` and
`exp(aN)` is a linear combination of powers of the other.
-/

namespace OrderPColl

variable {K M : Type*} [Field K] [AddCommGroup M] [Module K M]

/-- `exp(aN) = 1 + aN + (a²/2)N² + (a³/6)N³`. -/
noncomputable def expN (a : K) (N : Module.End K M) : Module.End K M :=
  1 + a • N + (a ^ 2 / 2) • (N ^ 2) + (a ^ 3 / 6) • (N ^ 3)

lemma pow_eq_zero_of_four (N : Module.End K M) (hN : N ^ 4 = 0) {k : ℕ} (hk : 4 ≤ k) :
    N ^ k = 0 := by
  obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le hk
  rw [pow_add, hN, zero_mul]

lemma smul_end_chain (r s t : K) (E : Module.End K M) :
    r • (s • (t • E)) = (r * s * t) • E := by
  rw [Algebra.smul_def, Algebra.smul_def, Algebra.smul_def, Algebra.smul_def]
  rw [← mul_assoc, ← mul_assoc, ← map_mul, ← map_mul]

/-- The inverse-series identity `N = a⁻¹ • (D − D²/2 + D³/3)`, `D = exp(aN) − 1`, in `End(M)`. -/
theorem expN_log_identity (a : K) (N : Module.End K M) (hN : N ^ 4 = 0)
    (ha : a ≠ 0) (h2 : (2 : K) ≠ 0) (h3 : (3 : K) ≠ 0) :
    N = a⁻¹ • ((expN a N - 1) - ((1 / 2 : K)) • ((expN a N - 1) ^ 2) + ((1 / 3 : K)) • ((expN a N - 1) ^ 3)) := by
  have h6 : (6 : K) ≠ 0 := by
    have : (6 : K) = 2 * 3 := by norm_num
    rw [this]; exact mul_ne_zero h2 h3
  have hD : expN a N - 1 = a • N + (a ^ 2 / 2) • (N ^ 2) + (a ^ 3 / 6) • (N ^ 3) := by
    simp [expN]; abel
  -- square of D
  have hD2 : (expN a N - 1) ^ 2 = a ^ 2 • (N ^ 2) + a ^ 3 • (N ^ 3) := by
    have hpow : (a • N + (a ^ 2 / 2) • (N ^ 2) + (a ^ 3 / 6) • (N ^ 3)) ^ 2
        = (a • N + (a ^ 2 / 2) • (N ^ 2) + (a ^ 3 / 6) • (N ^ 3)) *
          (a • N + (a ^ 2 / 2) • (N ^ 2) + (a ^ 3 / 6) • (N ^ 3)) := by rw [pow_two]
    rw [hD, hpow]
    simp only [add_mul, mul_add, smul_mul_assoc, mul_smul_comm, smul_smul]
    simp only [← pow_succ, ← pow_succ', ← pow_mul, ← pow_add, ← pow_two]
    norm_num
    have hN5 : N ^ 5 = 0 := pow_eq_zero_of_four N hN (by norm_num)
    have hN6 : N ^ 6 = 0 := pow_eq_zero_of_four N hN (by norm_num)
    simp only [hN, hN5, hN6, smul_zero, add_zero, smul_smul]
    rw [add_assoc, ← add_smul]
    have hA : a * a = a ^ 2 := by ring
    have hB : a * (a ^ 2 / 2) + a ^ 2 / 2 * a = a ^ 3 := by field_simp; ring
    rw [hA, hB]
  -- cube of D
  have hD3 : (expN a N - 1) ^ 3 = a ^ 3 • (N ^ 3) := by
    have hpow : (expN a N - 1) ^ 3 = (expN a N - 1) ^ 2 * (expN a N - 1) := by rw [pow_succ]
    rw [hpow, hD2, hD]
    simp only [add_mul, mul_add, smul_mul_assoc, mul_smul_comm, smul_smul]
    simp only [← pow_succ, ← pow_succ', ← pow_mul, ← pow_add, ← pow_two]
    norm_num
    have hN5 : N ^ 5 = 0 := pow_eq_zero_of_four N hN (by norm_num)
    have hN6 : N ^ 6 = 0 := pow_eq_zero_of_four N hN (by norm_num)
    have hN7 : N ^ 7 = 0 := pow_eq_zero_of_four N hN (by norm_num)
    simp only [hN, hN5, hN6, hN7, smul_zero, add_zero, smul_smul]
    have hA : a * a ^ 2 = a ^ 3 := by ring
    rw [hA]
  -- assemble
  rw [hD2, hD3, hD]
  have hcoef1 : a⁻¹ * a = 1 := by field_simp
  have hcoef2 : a⁻¹ * (a ^ 2 / 2) - a⁻¹ * ((1 / 2 : K)) * a ^ 2 = 0 := by
    field_simp; ring
  have hcoef3 : a⁻¹ * (a ^ 3 / 6) - a⁻¹ * (1 / 2) * a ^ 3 + a⁻¹ * (1 / 3) * a ^ 3 = 0 := by
    field_simp; ring
  rw [show a⁻¹ • (a • N + (a ^ 2 / 2) • (N ^ 2) + (a ^ 3 / 6) • (N ^ 3)
        - ((1 / 2 : K)) • (a ^ 2 • (N ^ 2) + a ^ 3 • (N ^ 3)) + ((1 / 3 : K)) • (a ^ 3 • (N ^ 3)))
      = (a⁻¹ * a) • N + (a⁻¹ * (a ^ 2 / 2) - a⁻¹ * ((1 / 2 : K)) * a ^ 2) • (N ^ 2)
        + (a⁻¹ * (a ^ 3 / 6) - a⁻¹ * (1 / 2) * a ^ 3 + a⁻¹ * (1 / 3) * a ^ 3) • (N ^ 3) by
    simp only [smul_add, smul_sub, smul_smul]
    module]
  rw [hcoef1, hcoef2, hcoef3]
  simp

/-- Lemma 5.1: the subspaces invariant under `exp(aN)` are exactly the `N`-invariant subspaces. -/
theorem invariant_subspaces_exp (a : K) (N : Module.End K M) (hN : N ^ 4 = 0)
    (ha : a ≠ 0) (h2 : (2 : K) ≠ 0) (h3 : (3 : K) ≠ 0) (S : Submodule K M) :
    (∀ x ∈ S, expN a N x ∈ S) ↔ (∀ x ∈ S, N x ∈ S) := by
  constructor
  · intro hE x hx
    -- D = exp(aN) − 1 preserves S
    have hD : ∀ y ∈ S, (expN a N - 1) y ∈ S := by
      intro y hy
      have h1 : (expN a N - 1) y = expN a N y - y := by simp
      rw [h1]
      exact S.sub_mem (hE y hy) hy
    have hD2 : ∀ y ∈ S, (((expN a N - 1) ^ 2 : Module.End K M)) y ∈ S := by
      intro y hy
      rw [pow_two]
      exact hD _ (hD y hy)
    have hD3 : ∀ y ∈ S, (((expN a N - 1) ^ 3 : Module.End K M)) y ∈ S := by
      intro y hy
      have : (((expN a N - 1) ^ 3 : Module.End K M)) y
          = (expN a N - 1) ((((expN a N - 1) ^ 2 : Module.End K M)) y) := by
        rw [show (3 : ℕ) = 1 + 2 by norm_num, pow_add]; rfl
      rw [this]
      exact hD _ (hD2 y hy)
    have hlog := expN_log_identity a N hN ha h2 h3
    have hNx : N x = a⁻¹ • (((expN a N - 1) x) - ((1 / 2 : K)) • ((((expN a N - 1) ^ 2 : Module.End K M)) x)
        + ((1 / 3 : K)) • ((((expN a N - 1) ^ 3 : Module.End K M)) x)) := by
      have := congrArg (fun f : Module.End K M => f x) hlog
      simpa [LinearMap.smul_apply, LinearMap.add_apply, LinearMap.sub_apply, smul_add, smul_sub]
        using this
    rw [hNx]
    exact S.smul_mem _ (S.add_mem (S.sub_mem (hD x hx) (S.smul_mem _ (hD2 x hx)))
      (S.smul_mem _ (hD3 x hx)))
  · intro hN x hx
    have hN2 : N (N x) ∈ S := hN _ (hN x hx)
    have hN3 : N (N (N x)) ∈ S := hN _ hN2
    have hEx : expN a N x = x + a • N x + (a ^ 2 / 2) • N (N x) + (a ^ 3 / 6) • N (N (N x)) := by
      simp [expN, pow_succ]
    rw [hEx]
    exact S.add_mem (S.add_mem (S.add_mem hx (S.smul_mem a (hN x hx))) (S.smul_mem _ hN2))
      (S.smul_mem _ hN3)

end OrderPColl
