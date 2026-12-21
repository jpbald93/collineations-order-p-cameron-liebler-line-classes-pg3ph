```lean
import Mathlib

open scoped BigOperators

/-- Spread of an integer-valued function on `Fin m`. -/
def spreadInt {m : ℕ} (v : Fin m → ℤ) : ℤ :=
  (m : ℤ) * (∑ i, (v i)^2) - (∑ i, v i)^2

/-- Spread of a rational-valued function on a finite index type `α`. -/
def spreadRat {α : Type*} [Fintype α] (v : α → ℚ) : ℚ :=
  (Fintype.card α : ℚ) * (∑ i, (v i)^2) - (∑ i, v i)^2

-- Lemma 2.2 with b
theorem blind_1 (q x b : ℚ) (hq : q + 1 ≠ 0) (I : Type*) [Fintype I] [DecidableEq I]
    (hI : (Fintype.card I : ℚ) = (q + 1) * (q^2 + 1)) (y : I → ℚ)
    (hy1 : ∑ i, y i = q * (q + 1) * x)
    (hy2 : ∑ i, (y i)^2 = q * (q + 1) * x * (q^2 + q + 1 - x)) :
    (q + 1) * ∑ i, ((y i + b) / (q + 1))^2 =
      q * x * (q^2 + q + 1 - x) + 2 * q * b * x + (q^2 + 1) * b^2 := by sorry

-- Lemma 2.2 with a in place of b
theorem blind_2 (q x a : ℚ) (hq : q + 1 ≠ 0) (I : Type*) [Fintype I] [DecidableEq I]
    (hI : (Fintype.card I : ℚ) = (q + 1) * (q^2 + 1)) (y : I → ℚ)
    (hy1 : ∑ i, y i = q * (q + 1) * x)
    (hy2 : ∑ i, (y i)^2 = q * (q + 1) * x * (q^2 + q + 1 - x)) :
    (q + 1) * ∑ i, ((y i + a) / (q + 1))^2 =
      q * x * (q^2 + q + 1 - x) + 2 * q * a * x + (q^2 + 1) * a^2 := by sorry

-- Lemma 2.3(i) lower bound
theorem blind_3 (m : ℕ) (hm : 0 < m) (v : Fin m → ℤ) (S r : ℤ)
    (hS : S = ∑ i, v i) (hr : r = S % (m : ℤ)) :
    r * ((m : ℤ) - r) ≤ spreadInt v := by sorry

-- Lemma 2.3(ii) equality case
theorem blind_4 (m : ℕ) (hm : 0 < m) (v : Fin m → ℤ) (S r : ℤ)
    (hS : S = ∑ i, v i) (hr : r = S % (m : ℤ)) :
    r * ((m : ℤ) - r) = spreadInt v ↔
      ∀ i, v i = S / (m : ℤ) ∨ v i = S / (m : ℤ) + 1 := by sorry

-- Lemma 2.3(iii) parity
theorem blind_5 (m : ℕ) (hm : 0 < m) (v : Fin m → ℤ) (S : ℤ)
    (hS : S = ∑ i, v i) :
    spreadInt v ≡ ((m : ℤ) - 1) * S [ZMOD 2] := by sorry

-- Lemma 2.3(iv) m = 1
theorem blind_6 (m : ℕ) (hm : m = 1) (v : Fin m → ℤ) :
    spreadInt v = 0 := by sorry

-- Lemma 2.3(v) odd m even
theorem blind_7 (m : ℕ) (hm : 0 < m) (hodd : Odd m) (v : Fin m → ℤ) :
    Even (spreadInt v) := by sorry

-- Proposition 3.2, first (not-in-L) equation
theorem blind_8 (q x a b k_P t_pi s n : ℚ)
    (R Sigma : Type*) [Fintype R] [DecidableEq R] [Fintype Sigma] [DecidableEq Sigma]
    (hR : (Fintype.card R : ℚ) = q) (hSigma : (Fintype.card Sigma : ℚ) = q)
    (k : R → ℚ) (t : Sigma → ℚ)
    (hx : x = a + b) (hs : s = a + (q + 1) * k_P) (hn : n = b + (q + 1) * t_pi)
    (hk : ∑ i, k i = b - k_P) (ht : ∑ i, t i = a - t_pi)
    (hsq : (q + 1) * (k_P^2 + (∑ i, (k i)^2) + t_pi^2 + (∑ i, (t i)^2)) =
      a * (a + q) + b * (b + q)) :
    (s - x)^2 + (n - x)^2 + (q + 1) * (spreadRat k + spreadRat t) = q^2 * x := by sorry

-- Proposition 3.2, second equation
theorem blind_9 (q x a b k_P t_pi s n : ℚ)
    (R Sigma : Type*) [Fintype R] [DecidableEq R] [Fintype Sigma] [DecidableEq Sigma]
    (hR : (Fintype.card R : ℚ) = q) (hSigma : (Fintype.card Sigma : ℚ) = q)
    (k : R → ℚ) (t : Sigma → ℚ)
    (hx : x = a + b) (hs : s = a + (q + 1) * k_P) (hn : n = b + (q + 1) * t_pi)
    (hk : ∑ i, k i = b + q - k_P) (ht : ∑ i, t i = a + q - t_pi)
    (hsq : (q + 1) * (k_P^2 + (∑ i, (k i)^2) + t_pi^2 + (∑ i, (t i)^2)) =
      a * (a + q) + b * (b + q) + q * (q + 1)^2) :
    (s - x - q)^2 + (n - x - q)^2 + (q + 1) * (spreadRat k + spreadRat t) =
      q^2 * (q^2 + 1 - x) := by sorry

-- Proposition 3.4, first identity (n)
theorem blind_10 (q u n B : ℚ) (M : Type*) [Fintype M] [DecidableEq M]
    (hM : (Fintype.card M : ℚ) = q + 1) (chi D : M → ℚ)
    (hchi : ∀ m, chi m = 0 ∨ chi m = 1) (hu : ∑ m, chi m = u)
    (heq : q * n * (n + q) = q * u^2 + (∑ m, (B + q * chi m)^2) + ∑ m, D m) :
    ∑ m, D m = q * n * (n + q) - q * u^2 - (q + 1 - u) * B^2 - u * (B + q)^2 := by sorry

-- Proposition 3.4, second identity (s)
theorem blind_11 (q u s B : ℚ) (M : Type*) [Fintype M] [DecidableEq M]
    (hM : (Fintype.card M : ℚ) = q + 1) (chi D : M → ℚ)
    (hchi : ∀ m, chi m = 0 ∨ chi m = 1) (hu : ∑ m, chi m = u)
    (heq : q * s * (s + q) = q * u^2 + (∑ m, (B + q * chi m)^2) + ∑ m, D m) :
    ∑ m, D m = q * s * (s + q) - q * u^2 - (q + 1 - u) * B^2 - u * (B + q)^2 := by sorry

-- Theorem 4.1 elimination
theorem blind_12 (q x n_H d Dk Dt N0 : ℚ) (hq : q ≠ 0) (hq1 : q + 1 ≠ 0)
    (hN0 : N0 = q^2 + q + 1)
    (heq1 : (q * x * (N0 - x) + 2 * q * n_H * x + (q^2 + 1) * n_H^2) / (q + 1) -
        n_H * (n_H + q) =
      q * (n_H - d)^2 + (x + (q + 1) * d - n_H - d) * (2 * (n_H - d) + q) + Dk / q)
    (heq2 : (q * x * (N0 - x) + 2 * q * (x - n_H) * x + (q^2 + 1) * (x - n_H)^2) / (q + 1) -
        ((x + (q + 1) * d - n_H) * ((x + (q + 1) * d - n_H) + q) -
          2 * d * ((q + 1) * (x - n_H) + q * d) - N0 * d^2) =
      q * (x - n_H)^2 + (n_H - d) * (2 * (x - n_H) + q) + Dt / q) :
    (q - 1) * ((x + (q + 1) * d - n_H) - n_H)^2 +
      (q + 1) * ((q - 1) * d - q^2 + x)^2 -
      q^2 * (2 * x^2 - 2 * (q^2 + 1) * x + q^2 * (q + 1)) =
      (q^2 - 1) / q * (Dk + Dt) := by sorry

-- Theorem 5.3(a) orbit-sum divisibility clause
theorem blind_13 (p q b c k_P b_1 M : ℤ) (f : ℕ)
    (hq : p^f ∣ q) (hb1 : b_1 = b + q * c - k_P) (hM : b_1 = p^f * M) :
    p^f ∣ k_P - b := by sorry

-- Theorem 5.3(a) congruences clause
theorem blind_14 (p q a b k_P t_pi x s n u : ℤ) (f : ℕ)
    (hq : p^f ∣ q) (hk : p^f ∣ k_P - b) (ht : p^f ∣ t_pi - a)
    (hx : x = a + b) (hs : s = a + (q + 1) * k_P)
    (hn : n = b + (q + 1) * t_pi) (hu : u = k_P + t_pi) :
    p^f ∣ s - x ∧ p^f ∣ n - x ∧ p^f ∣ u - x := by sorry

-- Corollary 5.5 arithmetic (i)
theorem blind_15 (p n_H x : ℤ) (f : ℕ)
    (h1 : p^f ∣ n_H) (h2 : p^f ∣ n_H - x) :
    p^f ∣ x := by sorry

-- Corollary 5.5 arithmetic (ii)
theorem blind_16 (p q x c : ℤ) (f : ℕ)
    (hq : p^f ∣ q) (hc : c = 0 ∨ c = 1) (hx : p^f ∣ x * (q^2 + q + 1) - c) :
    p^f ∣ x ∨ p^f ∣ x - 1 := by sorry

/-- Truncated exponential `exp(aN) = 1 + aN + (a^2/2)N^2 + (a^3/6)N^3`. -/
noncomputable def expNilpotent {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
    (a : K) (N : Module.End K V) : Module.End K V :=
  1 + a • N + (a^2 / 2) • (N^2) + (a^3 / 6) • (N^3)

-- Lemma 5.1 invariant subspaces
theorem blind_17 (K V : Type*) [Field K] [AddCommGroup V] [Module K V]
    (h2 : (2 : K) ≠ 0) (h3 : (3 : K) ≠ 0)
    (N : Module.End K V) (hN : N^4 = 0) (a : K) (ha : a ≠ 0) (S : Submodule K V) :
    (∀ x ∈ S, expNilpotent a N x ∈ S) ↔ (∀ x ∈ S, N x ∈ S) := by sorry

-- Lemma 6.1 arithmetic outside branch
theorem blind_18 (q u x y D : ℤ)
    (hq : 5 ≤ q) (hu0 : 0 ≤ u) (hu2 : u ≤ 2)
    (hx : x = u + q * y)
    (heq : (u - y)^2 + D^2 = 2 * u + 2 * q * y)
    (hineq : D^2 ≤ (u + y)^2) :
    x ≤ 2 ∨ q^2 ≤ x := by sorry

-- Lemma 6.1 arithmetic mixed branch
theorem blind_19 (q s n u x : ℤ)
    (hq : 5 ≤ q) (hodd : Odd q)
    (hs0 : 0 ≤ s) (hs1 : s ≤ q^2 + q + 1)
    (hn0 : 0 ≤ n) (hn1 : n ≤ q^2 + q + 1)
    (hu1 : 1 ≤ u) (huq : u ≤ q)
    (hsn : s + n = x + (q + 1) * u)
    (heq1 : (s - x)^2 + (n - x)^2 = q^2 * x)
    (heq2 : (s - x - q)^2 + (n - x - q)^2 = q^2 * (q^2 + 1 - x))
    (hdvd1 : q ∣ s - x) (hdvd2 : q ∣ n - x) :
    x = (q^2 + 1) / 2 ∧ u = (q + 1) / 2 ∧
      ((s = (q + 1) / 2 ∧ n = q^2 + (q + 1) / 2) ∨
       (s = q^2 + (q + 1) / 2 ∧ n = (q + 1) / 2)) := by sorry
```

In `blind_1` through `blind_2` and `blind_8` through `blind_11`, the cardinalities of finite index types are equated to rational expressions (`(q+1)(q^2+1)`, `q`, `q+1`) by coercing `Fintype.card` to `ℚ`. For the spread definition, the text provides the identity $\sum_{i<j}(v_i-v_j)^2 = m\sum_i v_i^2 - S^2$, so the right-hand side is used directly as the definition over `ℤ` (`spreadInt`) and `ℚ` (`spreadRat`), since the latter does not require a linear order on the finite type `R` or `Sigma`. In `blind_3` and `blind_4`, the least non-negative residue $r$ of $S \pmod m$ and the floor $\lfloor S/m \rfloor$ for positive $m$ coincide with Lean's Euclidean integer modulo `S % (m : ℤ)` and division `S / (m : ℤ)`. In `blind_10` and `blind_11`, $D(m)$ is formalized as an arbitrary function `D : M → ℚ` representing the spread of line defects. Finally, in `blind_13` and `blind_14`, the two clauses of Theorem 5.3(a) are ordered to match the requested naming specification (`blind_13` for the orbit-sum divisibility clause and `blind_14` for the congruences clause).