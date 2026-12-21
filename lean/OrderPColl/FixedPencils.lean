import OrderPColl.Core

/-!
# Fixed-pencil arithmetic (Lemma 6.1)

The two arithmetic cores of Lemma 6.1 (fixed pencils): the "all homogeneous lines outside" branch and
the mixed branch.  The incidence-theoretic inputs (flag formula, homogeneous-line equations, the
congruences `s ≡ n ≡ u ≡ x (mod q)`, and the line-count bounds) are hypotheses here; the lemmas prove
the integer arithmetic that concludes the fixed-pencil statement.
-/

namespace OrderPColl

/-- Lemma 6.1 arithmetic core, "all homogeneous lines outside `L`" branch: with `u ≤ 2` and the
homogeneous-line equation in the reduced form `(u − y)² + D² = 2u + 2qy`, non-trivial `x` is excluded. -/
theorem fixed_pencil_outside_arith {q u x y D : ℤ} (hq : 5 ≤ q) (hu0 : 0 ≤ u) (hu2 : u ≤ 2)
    (hx : x = u + q * y) (hrel : (u - y) ^ 2 + D ^ 2 = 2 * u + 2 * q * y)
    (hD : D ^ 2 ≤ (u + y) ^ 2) :
    x ≤ 2 ∨ q ^ 2 ≤ x := by
  have hsq : (u - y) ^ 2 + D ^ 2 ≤ (u - y) ^ 2 + (u + y) ^ 2 := by
    linarith [hD]
  have hle : 2 * u + 2 * q * y ≤ 2 * u ^ 2 + 2 * y ^ 2 := by
    have h : (u - y) ^ 2 + (u + y) ^ 2 = 2 * u ^ 2 + 2 * y ^ 2 := by ring
    linarith [hrel, hsq, h]
  have hqy : y * (q - y) ≤ 2 := by
    have hu : u ^ 2 - u ≤ 2 := by nlinarith [hu0, hu2]
    nlinarith [hle, hu]
  by_contra hcon
  push_neg at hcon
  obtain ⟨hx3, hxq2⟩ := hcon
  have hy1 : 1 ≤ y := by
    by_contra hy0
    push_neg at hy0
    nlinarith [hx, hx3, hu2, hy0, hq]
  have hyq : y ≤ q - 1 := by
    by_contra hqy0
    push_neg at hqy0
    have h1 : q * y ≥ q ^ 2 := by
      have := mul_le_mul_of_nonneg_left (by omega : q ≤ y) (by omega : (0 : ℤ) ≤ q)
      nlinarith [this]
    nlinarith [hx, hxq2, hu0, h1]
  have hmid : q - 1 ≤ y * (q - y) := by
    have hfac : y * (q - y) - (q - 1) = (y - 1) * (q - 1 - y) := by ring
    have hnn : 0 ≤ (y - 1) * (q - 1 - y) :=
      mul_nonneg (by omega) (by omega)
    linarith [hfac, hnn]
  omega

/-- Lemma 6.1 arithmetic core, mixed branch (both homogeneous-line equations hold). -/
theorem fixed_pencil_mixed_arith {q s n u x : ℤ} (hq : 5 ≤ q) (hodd : Odd q)
    (hs0 : 0 ≤ s) (hsN : s ≤ q ^ 2 + q + 1) (hn0 : 0 ≤ n) (hnN : n ≤ q ^ 2 + q + 1)
    (hu1 : 1 ≤ u) (huq : u ≤ q)
    (hsum : s + n = x + (q + 1) * u)
    (hE0 : (s - x) ^ 2 + (n - x) ^ 2 = q ^ 2 * x)
    (hE1 : (s - x - q) ^ 2 + (n - x - q) ^ 2 = q ^ 2 * (q ^ 2 + 1 - x))
    (hDs : q ∣ s - x) (hDn : q ∣ n - x) :
    x = (q ^ 2 + 1) / 2 ∧ u = (q + 1) / 2 ∧
      ((s = (q + 1) / 2 ∧ n = q ^ 2 + (q + 1) / 2) ∨
       (s = q ^ 2 + (q + 1) / 2 ∧ n = (q + 1) / 2)) := by
  have hq0 : (q : ℤ) ≠ 0 := by omega
  have hq1 : (q : ℤ) + 1 ≠ 0 := by omega
  -- Step 1: subtracting the two equations and using the flag sum.
  have hd : (s - x - q) ^ 2 - (s - x) ^ 2 + ((n - x - q) ^ 2 - (n - x) ^ 2)
      = -2 * q * (s + n - 2 * x) + 2 * q ^ 2 := by ring
  have he : (s - x - q) ^ 2 - (s - x) ^ 2 + ((n - x - q) ^ 2 - (n - x) ^ 2)
      = q ^ 2 * ((q ^ 2 + 1 - x) - x) := by
    linarith [hE1, hE0]
  have h3 : -2 * q * ((x + (q + 1) * u) - 2 * x) + 2 * q ^ 2
      = q ^ 2 * (q ^ 2 + 1 - 2 * x) := by
    rw [hsum] at hd
    rw [← hd, he]
    ring
  have h4 : q * (2 * (q + 1) * x - 2 * (q + 1) * u - q * (q ^ 2 - 1)) = 0 := by
    linear_combination h3
  have h5 : 2 * (q + 1) * x = 2 * (q + 1) * u + q * (q ^ 2 - 1) := by
    have := (mul_eq_zero.mp h4).resolve_left hq0
    linarith [this]
  have hx2eq : 2 * x = 2 * u + q * (q - 1) := by
    have e : 2 * (q + 1) * x - (2 * (q + 1) * u + q * (q ^ 2 - 1))
        = (q + 1) * (2 * x - 2 * u - q * (q - 1)) := by ring
    have hzero : (q + 1) * (2 * x - 2 * u - q * (q - 1)) = 0 := by
      rw [← e, h5]; ring
    have := (mul_eq_zero.mp hzero).resolve_left hq1
    linarith [this]
  obtain ⟨k, hk⟩ := hodd
  have hqk : q = 2 * k + 1 := hk
  have hqm1 : q - 1 = 2 * k := by omega
  have hxpar : x = u + q * k := by
    have h := hx2eq
    rw [hqm1] at h
    have h2 : 2 * (x - u - q * k) = 0 := by linarith
    omega
  have hvdef : q + 1 = 2 * (k + 1) := by omega
  set v : ℤ := u - (k + 1) with hv
  -- D := (s − n)/q
  have hqs : q ∣ s - n := by
    have h1 : q ∣ (s - x) - (n - x) := dvd_sub hDs hDn
    have e : (s - x) - (n - x) = s - n := by ring
    rwa [e] at h1
  obtain ⟨D, hD⟩ := hqs
  -- algebraic identities
  have hspn : s + n = (q ^ 2 + q + 1) + (q + 2) * v := by
    rw [hv, hsum, hxpar, hqk]; ring
  have h2s : 2 * s = (q ^ 2 + q + 1) + (q + 2) * v + q * D := by
    have h1 : 2 * s = (s + n) + (s - n) := by ring
    rw [h1, hspn, hD]
  have h2n : 2 * n = (q ^ 2 + q + 1) + (q + 2) * v - q * D := by
    have h1 : 2 * n = (s + n) - (s - n) := by ring
    rw [h1, hspn, hD]
  have h2x : 2 * x = 2 * v + q ^ 2 + 1 := by
    rw [hv, hxpar, hqk]; ring
  have h2sx : 2 * (s - x) = q * (1 + v + D) := by
    linear_combination h2s - h2x
  have h2nx : 2 * (n - x) = q * (1 + v - D) := by
    linear_combination h2n - h2x
  have hrel : v ^ 2 + D ^ 2 = q ^ 2 := by
    have hq2pos : 0 < q ^ 2 := by nlinarith [hq]
    have hq2ne : q ^ 2 ≠ 0 := by positivity
    have hE4 : (2 * (s - x)) ^ 2 + (2 * (n - x)) ^ 2 = 4 * (q ^ 2 * x) := by
      linear_combination 4 * hE0
    have hE4' : (q * (1 + v + D)) ^ 2 + (q * (1 + v - D)) ^ 2 = 4 * (q ^ 2 * x) := by
      rw [← h2sx, ← h2nx]; exact hE4
    have hr : 4 * (q ^ 2 * x) = 2 * q ^ 2 * (2 * v + q ^ 2 + 1) := by
      linear_combination (2 * q ^ 2) * h2x
    have hE4'' : (q * (1 + v + D)) ^ 2 + (q * (1 + v - D)) ^ 2
        = 2 * q ^ 2 * (2 * v + q ^ 2 + 1) := by
      rw [hr] at hE4'; exact hE4'
    have hred : q ^ 2 * ((1 + v + D) ^ 2 + (1 + v - D) ^ 2) = q ^ 2 * (2 * (2 * v + q ^ 2 + 1)) := by
      linear_combination hE4''
    have hAB : (1 + v + D) ^ 2 + (1 + v - D) ^ 2 = 2 * (2 * v + q ^ 2 + 1) := by
      exact mul_left_cancel₀ hq2ne hred
    have hAB2 : 2 * (v ^ 2 + D ^ 2) + 4 * v + 2 = 2 * (2 * v + q ^ 2 + 1) := by
      linear_combination hAB
    linarith [hAB2]
  -- v = 0
  have hv0 : v = 0 := by
    by_contra hvne
    have hvab1 : 1 ≤ |v| := by
      have := abs_pos.mpr hvne
      linarith
    have hvabsle : |v| ≤ k := by
      rw [abs_le]
      constructor
      · rw [hv]; linarith [hu1, hqk]
      · rw [hv]; linarith [huq, hqk]
    set w : ℤ := |v| with hw
    have hw0 : 0 ≤ w := abs_nonneg v
    have hw1 : 1 ≤ w := hvab1
    have hwk : w ≤ k := hvabsle
    have hw2 : w ^ 2 = v ^ 2 := by rw [hw, sq_abs]
    have hwq : w < q := by linarith [hwk, hqk]
    -- bound q|D| ≤ N0 − (q+2) w
    have hbnd : q * |D| ≤ (q ^ 2 + q + 1) - (q + 2) * w := by
      have hqabs : |q * D| = q * |D| := by
        rw [abs_mul, abs_of_pos (by linarith : (0 : ℤ) < q)]
      rw [← hqabs, ← hD]
      rcases le_total v 0 with hvneg | hvpos
      · -- v ≤ 0, w = −v
        have hwv : w = -v := by rw [hw, abs_of_nonpos hvneg]
        have hle1 : |s - n| ≤ s + n := by
          rw [abs_le]; constructor <;> linarith [hs0, hn0]
        have heq : (q ^ 2 + q + 1) - (q + 2) * w = s + n := by
          rw [hwv]; linear_combination -hspn
        rw [heq]; exact hle1
      · -- v ≥ 0, w = v
        have hwv : w = v := by rw [hw, abs_of_nonneg hvpos]
        have hle1 : |s - n| ≤ (q ^ 2 + q + 1) - (q + 2) * v := by
          rcases le_total n s with hsn' | hsn'
          · have h1 : |s - n| = s - n := abs_of_nonneg (sub_nonneg.mpr hsn')
            rw [h1]
            have hdiff : s - n = 2 * s - (s + n) := by ring
            rw [hdiff, hspn]
            have hs2 : s ≤ q ^ 2 + q + 1 := hsN
            linarith [hs2]
          · have h1 : |s - n| = n - s := by rw [abs_of_nonpos (sub_nonpos.mpr hsn')]; ring
            rw [h1]
            have hdiff : n - s = 2 * n - (s + n) := by ring
            rw [hdiff, hspn]
            have hn2 : n ≤ q ^ 2 + q + 1 := hnN
            linarith [hn2]
        rw [hwv]; exact hle1
    -- q|D| > q² − w²
    have hDabs0 : 0 ≤ |D| := abs_nonneg D
    have hq2w : q ^ 2 - w ^ 2 = D ^ 2 := by rw [hw2]; linarith [hrel]
    have hDq : (q * |D|) ^ 2 = q ^ 2 * (q ^ 2 - w ^ 2) := by
      rw [hq2w]
      calc (q * |D|) ^ 2 = q ^ 2 * |D| ^ 2 := by ring
        _ = q ^ 2 * D ^ 2 := by rw [sq_abs]
    have hwpos : 0 < w ^ 2 := pow_pos (by linarith) 2
    have hw2lt : w ^ 2 < q ^ 2 := by
      have hqpos : 0 < q := by linarith
      have h1 : w * w < q * w := mul_lt_mul_of_pos_right hwq (by linarith)
      have h2 : q * w ≤ q * q := mul_le_mul_of_nonneg_left (by linarith) hqpos.le
      simpa [sq] using lt_of_lt_of_le h1 h2
    have hqQ : 0 < q ^ 2 - w ^ 2 := by linarith
    have hgt : q ^ 2 - w ^ 2 < q * |D| := by
      by_contra hle
      push_neg at hle
      have h0 : 0 ≤ q * |D| := mul_nonneg (by linarith) hDabs0
      have hsqle : (q * |D|) ^ 2 ≤ (q ^ 2 - w ^ 2) ^ 2 := by
        have h := mul_le_mul hle hle h0 hqQ.le
        simpa [sq] using h
      have hle2 : q ^ 2 * (q ^ 2 - w ^ 2) ≤ (q ^ 2 - w ^ 2) ^ 2 := by
        rw [← hDq]; exact hsqle
      have hq2leQ : q ^ 2 ≤ q ^ 2 - w ^ 2 := by
        have h' : q ^ 2 * (q ^ 2 - w ^ 2) ≤ (q ^ 2 - w ^ 2) * (q ^ 2 - w ^ 2) := by
          simpa [sq] using hle2
        exact (mul_le_mul_right hqQ).mp h'
      linarith [hq2leQ, hwpos]
    have hchain : q ^ 2 - w ^ 2 + (q + 2) * w < q ^ 2 + q + 1 := by
      linarith [hgt, hbnd]
    have hge : q ^ 2 + q + 1 ≤ q ^ 2 - w ^ 2 + (q + 2) * w := by
      have hfac : q ^ 2 - w ^ 2 + (q + 2) * w - (q ^ 2 + q + 1) = (w - 1) * (q + 1 - w) := by ring
      have hnn : 0 ≤ (w - 1) * (q + 1 - w) := mul_nonneg (by linarith) (by linarith)
      linarith [hfac, hnn]
    linarith [hchain, hge]
  -- v = 0: conclude
  have hu_eq : u = (q + 1) / 2 := by
    have hv0' : v = 0 := hv0
    rw [hv] at hv0'
    have h2u : 2 * u = q + 1 := by linarith [hv0', hvdef]
    omega
  have hx_eq : x = (q ^ 2 + 1) / 2 := by
    have h2x' : 2 * x = q ^ 2 + 1 := by
      have h := h2x
      rw [hv0] at h
      simpa using h
    omega
  have hD2 : D ^ 2 = q ^ 2 := by rw [hv0] at hrel; simpa using hrel
  have hDpm : D = q ∨ D = -q := by
    have hfac : (D - q) * (D + q) = 0 := by linear_combination hD2
    rcases mul_eq_zero.mp hfac with h | h <;> omega
  have hsn : s + n = q ^ 2 + q + 1 := by
    rw [hv0] at hspn; simpa using hspn
  refine ⟨hx_eq, hu_eq, ?_⟩
  rcases hDpm with hDq | hDneg
  · right
    have hdiff : s - n = q ^ 2 := by rw [hD, hDq]; ring
    constructor
    · have h2 : 2 * s = 2 * q ^ 2 + q + 1 := by linarith [hsn, hdiff]
      rw [hqk] at h2 ⊢; omega
    · have h2 : 2 * n = q + 1 := by linarith [hsn, hdiff]
      rw [hqk] at h2 ⊢; omega
  · left
    have hdiff : s - n = -(q ^ 2) := by rw [hD, hDneg]; ring
    constructor
    · have h2 : 2 * s = q + 1 := by linarith [hsn, hdiff]
      rw [hqk] at h2 ⊢; omega
    · have h2 : 2 * n = 2 * q ^ 2 + q + 1 := by linarith [hsn, hdiff]
      rw [hqk] at h2 ⊢; omega

end OrderPColl
