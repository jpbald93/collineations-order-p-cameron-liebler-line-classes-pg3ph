# Defect identities and collineations of order p of Cameron–Liebler line classes of PG(3, $p^{h}$), with a Lean 4 arithmetic core

*Final version, 2026-12-21. The prior-art gate is recorded (Section 11); the spread lemma, the finite-sum algebra of the potential and defect identities, the invariant-subspace lemma and the arithmetic cores of the fixed-pencil and congruence statements are formalised in Lean 4 at commit `9c739ed9e7ea650009c3af6866dc6552897f1407`; the supplement was re-run from a fresh unpack: Table 2 and the survivor lists are rebuilt from the fresh logs and Table 1 from the type-(4) enumeration (Section 10).*

## Abstract

For a Cameron–Liebler line class of PG(3, q) with parameter x we prove two exact identities for its integer point and plane potentials: a pencil-defect identity for every flag and line of its pencil, and an elation-defect identity for every flag. When a collineation acts regularly, the defects vanish and the identities become the homogeneity equations behind the classification for q prime; a third pair of identities splits the defect of a pencil between points and planes. For q = $p^{h}$ the identities carry p-adic information: a root group of order $p^{f}$ stabilising the class makes the defect on each $p^{f}$-homogeneous line (and the one-sided defects on the corresponding sets for elations) $p^{2f}$ times a sum of squared differences of q/$p^{f}$ integers with prescribed sum, and the numbers of class lines through the fixed point and in the fixed plane are congruent to x modulo $p^{f}$. We deduce that for every odd q the full root groups of order q of types (2, 1, 1) and (2, 2) stabilise only trivial classes (type (2, 1, 1) is Theorem 4.1 of the companion paper), and that for a non-trivial class those of type (3, 1) force x = (q² + 1)/2 when q ≥ 5 (Remark 4.4 of the companion paper, for prime powers) and those of type (4) force q ≡ 1 (mod 4) and an explicit quadratic condition; since the unipotent radical of any proper parabolic subgroup of PGL(4, q) contains a full group of elations E(C, H) of order q, no such radical stabilises a non-trivial class; a regular unipotent root group of order $p^{f}$ forces x ≡ 0 or 1 (mod $p^{f}$). For proper root groups the identities give a finite local test; evaluated exactly for q ∈ {9, 25, 27, 49, 81} and q = 243, it leaves 10 survivors for type (2, 2) and 69 for type (3, 1) at q = 81, $p^{f}$ = 27. In PG(3, 9) the open parameters 36 and 37 survive every order-3 test.

## 1. Introduction

A Cameron–Liebler line class with parameter x in PG(3, q) is a set L of lines meeting every line spread in exactly x lines; then |L| = x(q² + q + 1) [CL82, Pe91]. The complement of a class with parameter x is a class with parameter q² + 1 − x, and duality preserves x. The *trivial* classes have x ∈ {0, 1, 2, q² − 1, q², q² + 1}; there are no non-trivial classes with 2 < x ≤ q [Me10], and non-trivial classes are known with x = (q² + 1)/2 for all odd q [BD99, CP19], x = (q² − 1)/2 for q ≡ 5, 9 (mod 12) [FMX15, DDMR16] and x = (q + 1)²/3 for q ≡ 2 (mod 3) [FMRXZ21]. We call x *trivial* for the six values above.

In the companion paper [B-coll] we asked which collineations of PG(3, q) can stabilise a non-trivial class. For q prime, a collineation of order q is unipotent of Jordan type (2, 1, 1) (an elation), (2, 2), (3, 1) or (4); for the non-elation types the group it generates acts regularly on the q points other than P of certain lines through a fixed point P and on the q planes other than π through them, while for an elation the action is one-sided, on the points of ℓ \ {C} for lines ℓ through C not contained in H, or dually on the planes other than H through lines j ⊂ H with C ∉ j (Theorem 5.4). In the non-elation, two-sided case the potentials of the class are constant on such a line, and a quadratic identity on the pencil of planes through the line becomes a Diophantine equation that decides the case [B-coll, Lemmas 3.2 and 3.5]. The answer there was that types (2, 1, 1) and (2, 2) do not occur, type (3, 1) forces x = (q² + 1)/2, and type (4) forces q ≡ 1 (mod 4) and one of a few explicit values; the elation statement holds for every odd q [B-coll, Theorem 4.1], and the type (3, 1) statement for every odd prime power q ≥ 5 [B-coll, Remark 4.4].

For q = $p^{h}$ with h ≥ 2 an element of order p generates a group of order p < q, and the regularity is lost: the q points of a line other than P fall into q/p orbits, and the potentials are only constant on each orbit. This paper develops the tools for that situation.

### 1.1 The defect identities and the p-adic results

Let k_P and t_π be the integer potentials of [B-coll] (recalled in Section 2). For a flag (P, π) and a line M with P ∈ M ⊂ π let Δ_k(M) be the sum of (k_R − k_R′)² over the unordered pairs of distinct points R, R′ of M other than P, and Δ_t(M) the sum over the planes through M other than π. We prove (Proposition 3.2) that

```text
(s_P − x)² + (n_π − x)² + (q + 1)(Δ_k(M) + Δ_t(M)) = q² x     if M ∉ L,
```

with a complementary form if M ∈ L; here s_P and n_π count the class lines through P and in π. For a flag (C, H) we prove (Theorem 4.1) the *elation-defect identity*

```text
(q − 1)(s_C − n_H)² + (q + 1)((q − 1)d − q² + x)² − q²(2x² − 2(q² + 1)x + q²(q + 1))
    = ((q² − 1)/q) W,
```

where d = p(C, H) is the number of class lines through C in H, W = Σ_ℓ Δ_k(ℓ) + Σ_j Δ_t(j), ℓ runs over the q² lines through C not in H and j over the q² lines of H not through C. Both identities hold for every class and every flag; no group is involved. When the defects vanish they reduce to [B-coll, Lemma 3.2] and to the equation in the proof of [B-coll, Theorem 4.1]. A third pair of identities (Proposition 3.4) fixes, for every flag, the sum of the point defects and the sum of the plane defects over its pencil separately.

Let N ≠ 0 be a nilpotent 4 × 4 matrix over GF(q) (if N³ ≠ 0 assume p ≥ 5) and A ≤ (GF(q), +) a subgroup of order $p^{f}$ with 1 ≤ f ≤ h. The root group U_A = {exp(λN) : λ ∈ A} has order $p^{f}$, and every non-identity element has the same invariant subspaces as N (Lemma 5.1). If U_A stabilises L and acts semiregularly on the points or planes entering a defect (as in Theorems 5.3 and 5.4), the defects above become $p^{2f}$ times sums of squared differences of m = q/$p^{f}$ orbit values with a prescribed sum, and we get congruences modulo $p^{f}$ (Theorem 5.3). For example, if a group of elations of order $p^{f}$ with centre C and axis H stabilises L, then

```text
s_C ≡ n_H ≡ p(C, H) ≡ x   (mod p^f),
```

and if a regular unipotent root group of order $p^{f}$ stabilises L, then x ≡ 0 or 1 (mod $p^{f}$) (Corollary 5.5).

### 1.2 Full root groups

When A = GF(q) the arguments of [B-coll] go through for every odd prime power. Together with [B-coll, Theorem 4.1] for elations and [B-coll, Remark 4.4] for type (3, 1) this gives the following; the new points for q = $p^{h}$, h ≥ 2, are type (2, 2), the prime-power arithmetic of type (4) with its gcd argument, and the type (2, 2) exclusion in Corollary 1.2 (its parabolic and Sylow consequences follow from the prior elation exclusion alone; Remark 6.2).

**Theorem 1.1.** Let q = $p^{h}$ be odd, let N be nilpotent of Jordan type τ, and suppose that the root group U = {exp(λN) : λ ∈ GF(q)} of order q stabilises a non-trivial Cameron–Liebler line class L with parameter x. Then τ ∉ {(2, 1, 1), (2, 2)}, and

(a) if τ = (3, 1) and q ≥ 5, then x = (q² + 1)/2;

(b) if τ = (4) (so p ≥ 5), then q ≡ 1 (mod 4), and x or q² + 1 − x equals q(q + 1 − w) for an integer 2 ≤ w ≤ q such that q(3q + 2) − (q + w)² = D² for an integer D with |D| ≤ w.

For proper prime powers q = $p^{h}$ ≤ 1400 with p ≥ 5, case (b) leaves values only for q ∈ {121, 125, 169, 625, 841} (Table 1); for q = 25, 49, 289, 343, 361, 529, 961, 1331, 1369 it is impossible. Since every unipotent radical of a proper parabolic subgroup of PGL(4, q) contains a full group of elations, we obtain:

**Corollary 1.2.** Let q be odd. The stabiliser in PGL(4, q) of a non-trivial Cameron–Liebler line class contains no full group of elations E(C, H), no root group of order q of type (2, 2), and no unipotent radical of a proper parabolic subgroup; in particular it contains no Sylow p-subgroup of PGL(4, q).

### 1.3 Proper root groups and the local test

For f < h the identities and congruences give a finite set of necessary conditions on the numbers attached to the fixed flags, which we call the local test (Section 7). It is not a proof technique for general q, but it can be evaluated exactly for given q, f and type. Its results are labelled *reproduced computation* (Section 10). They show a clear pattern: the test is strong for types (2, 2) and (3, 1) when q/$p^{f}$ = 3 (for q = 81 and $p^{f}$ = 27 only 10, respectively 69, of the 3357 a-priori admissible parameters survive; for q = 243 and $p^{f}$ = 81, 51 of 22503 survive for type (3, 1)), much weaker when q/$p^{f}$ ≥ 5, and almost useless for elations of order less than q. For PG(3, 9), where the existence of classes with x ∈ {36, 37} is open [B9, B-coll], both values survive for elations, for type (2, 2) and for type (3, 1); so the question whether such a class can have a collineation of order 3 remains open (Section 8). Two trial orbit-model runs with CP-SAT at q = 9 neither finished nor found a class and are reported as trials only.

### 1.4 What is formalised and what is checked

A Lean 4 module (Lean v4.25.0, Mathlib v4.25.0, commit 9c739ed), in a separate project at a pinned toolchain, formalises the following arithmetic. Lemma 2.3 (the spread bound, its equality case and parity); Lemma 2.2's finite-sum step (a global first moment and a global second moment are hypotheses); Proposition 3.2 (both pencil-defect identities) and Proposition 3.4 (the pencil-sum identities) in finite-sum form with the incidence sums as explicit hypotheses; Theorem 4.1 as the polynomial elimination from the two sum decompositions (its Lean hypotheses, which encode the uses of Lemma 2.2, Proposition 2.1(c), (d) and the flag formula); the congruences of Theorem 5.3(a) and the arithmetic of Corollary 5.5 (including the regular-unipotent alternative x ≡ 0 or 1 (mod $p^{f}$)); Lemma 6.1 in its two arithmetic cores (the "all homogeneous lines outside" branch and the mixed branch); and Lemma 5.1 (the invariant subspaces of exp(λN) over a field of characteristic not 2 or 3; for p = 3 the case N³ = 0 is prose). The finite-sum lemmas take the incidence identities as hypotheses, so the interpretation gap between the incidence model and the algebra is narrowed by the bridges of Section 10 but is not closed; no statement quantifying over collineations or projective spaces is formalised.

The supplement was re-run from a fresh unpack: the three stored-class identity scripts on the four stored classes (Section 10.2(a)–(c)), the symbolic elimination (d), the basic and coupled tests for every individual test for which Table 2 prints a count (including the coupled q = 243 runs) together with the runs of the checks of Section 7, the table builder with its type-(4) enumeration and its closure, admissibility, Bruen–Drudge and monotonicity assertions, the closed-form check of Remark 7.3, and the two order-3 CP-SAT trial runs. Table 2 and the survivor lists were rebuilt from the fresh logs and Table 1 from the type-(4) enumeration, and all agree with the shipped paper; the records are in the deposit. Labels in this paper are *Lean*, *reproduced computation*, *trial* (a CP-SAT run that stopped at its time limit without a conclusion) and *prose*. No result is labelled *solver proof*: the local test is exact integer arithmetic; the only solver calls are the type (2, 2) multiset feasibility checks of the basic and coupled tests, which use CP-SAT on small integer models with a 60 s limit per call and one worker. A parameter is rejected either by the arithmetic filters (the residue, sum and range conditions) or, when candidate flag data remain, by an INFEASIBLE verdict on the submitted multiset model; a call returning UNKNOWN would raise (basic test) or mark the parameter undecided (coupled test), and in the fresh runs no call did: every submitted model was decided, a witness (status OPTIMAL or FEASIBLE) for the survivors and INFEASIBLE for the rejected parameters. The type (4) coupled test `test_4c` is deterministic integer arithmetic (spread sets and sum checks), not a solver call.

### 1.5 What is not claimed

We claim no classification of classes and no existence or non-existence of a class at q = 9, x ∈ {36, 37}. The local-test survivor lists are necessary conditions, not existence results. Theorem 1.1(a) for q prime powers is [B-coll, Remark 4.4] and Theorem 1.1 for (2, 1, 1) is [B-coll, Theorem 4.1]; Proposition 2.1 is [B-coll, Proposition 2.2]; we claim no priority over these. The defect identities, the p-adic theorem, the local test and the q = 9 order-3 computations are new to our knowledge (Section 11). Groups of order q that are not root groups and collineations of order p outside PGL(4, q) are not treated. Prior art is recorded in Section 11 with its coverage limits.

## 2. Potentials

Throughout, L is a Cameron–Liebler line class of PG(3, q), q odd, with parameter x; χ(ℓ) = [ℓ ∈ L], s_P = |L ∩ star(P)|, n_π = |L ∩ line(π)|, p(P, π) is the number of class lines through P in π for a flag (P, π), and N₀ = q² + q + 1. Penttila's flag formula [Pe91] is s_P + n_π = x + (q + 1)p(P, π). Fix an integer n̂ ≡ n_π (mod q + 1) (the residue does not depend on π), put a = x − n̂, b = n̂ and

```text
k_P = (s_P − a)/(q + 1),     t_π = (n_π − b)/(q + 1).
```

These are integers [B-coll, Section 2]. We use the following facts from [B-coll, Proposition 2.2].

**Proposition 2.1** (*prose; cited from [B-coll, Proposition 2.2]*). (a) p(P, π) = k_P + t_π for every flag. (b) Σ_{P ∈ ℓ} k_P = b + qχ(ℓ) and Σ_{π ⊃ ℓ} t_π = a + qχ(ℓ) for every line ℓ. (c) Σ_{P ∈ π} k_P = (q + 1)b + qt_π and Σ_{π: P ∈ π} t_π = (q + 1)a + qk_P. (d) Σ_{P ∈ π} (k_P + t_π)² = n_π(n_π + q) and Σ_{π: P ∈ π} (k_P + t_π)² = s_P(s_P + q). (e) (Pencil identity) (q + 1)(Σ_{π ⊃ ℓ} t_π² + Σ_{P ∈ ℓ} k_P²) = a(a + q) + b(b + q) + q(q + 1)² χ(ℓ) for every line ℓ.

We also need the global second moments.

**Lemma 2.2** (*Lean: finite-sum algebra, with the two global sums as hypotheses*). Σ_P (s_P − x)² = Σ_π (n_π − x)² = q(q + 1)x(N₀ − x) and Σ_P (s_P − x) = Σ_π (n_π − x) = q(q + 1)x, the sums being over all points and all planes. Consequently

```text
Σ_P k_P² = (qx(N₀ − x) + 2qbx + (q² + 1)b²)/(q + 1),
Σ_π t_π² = (qx(N₀ − x) + 2qax + (q² + 1)a²)/(q + 1).
```

*Proof.* With the weights w_P = (s_P − x)/(q(q + 1)) of [B-coll, Lemma 2.1] we have Σ_P w_P = x and Σ_P w_P² = (|L| − x²)/(q² + q), which give the two sums over points; the sums over planes follow by duality. Then k_P = ((s_P − x) + b)/(q + 1) and there are (q + 1)(q² + 1) points, which gives Σ_P k_P²; similarly t_π = ((n_π − x) + a)/(q + 1). The Lean module proves the second-moment step: for a finite family y_i with Σ y_i = q(q + 1)x and Σ y_i² = q(q + 1)x(N₀ − x) and cardinality (q + 1)(q² + 1), the sum of ((y_i + b)/(q + 1))² obeys the displayed identity. *q.e.d.*

For m integers v₁, …, v_m with sum S we write

```text
δ(v₁, …, v_m) = Σ_{i<j} (v_i − v_j)² = m Σ_i v_i² − S²
```

for their *spread*.

**Lemma 2.3** (*Lean*). Let v₁, …, v_m be integers with sum S and let r be the least non-negative residue of S modulo m. Then δ ≥ r(m − r), with equality if and only if the v_i take only the values ⌊S/m⌋ and ⌈S/m⌉, and δ ≡ (m − 1)S (mod 2). In particular δ = 0 if m = 1, and δ is even if m is odd.

*Proof.* For fixed S, Σ v_i² is minimised by the most balanced choice, which gives r(m − r). Modulo 2, m Σ v_i² − S² ≡ mS − S ≡ (m − 1)S. Write S = m⌊S/m⌋ + r with 0 ≤ r < m and v_i = ⌊S/m⌋ + w_i; then Σ w_i = r and δ = r(m − r) + m Σ w_i(w_i − 1), with w_i(w_i − 1) ≥ 0 for integers w_i, equality iff every w_i ∈ {0, 1}. *q.e.d.*

## 3. The pencil-defect identity

**Definition 3.1** (*prose*). Let (P, π) be a flag and M a line with P ∈ M ⊂ π. The *defects* of M at (P, π) are Δ_k(M) = δ((k_R)_{R ∈ M \ {P}}) and Δ_t(M) = δ((t_σ)_{σ ⊃ M, σ ≠ π}). The line M is *homogeneous* for (P, π) if both defects vanish [B-coll, Definition 3.1].

**Proposition 3.2** (*Lean: both identities as finite-sum algebra with the pencil identity and the line sums as hypotheses*). For every flag (P, π) and every line M with P ∈ M ⊂ π, with s = s_P and n = n_π,

```text
(s − x)² + (n − x)² + (q + 1)(Δ_k(M) + Δ_t(M)) = q² x                 if M ∉ L,
(s − x − q)² + (n − x − q)² + (q + 1)(Δ_k(M) + Δ_t(M)) = q²(q² + 1 − x)   if M ∈ L.
```

*Proof.* Let K = Σ_{R ∈ M \ {P}} k_R = b + qχ(M) − k_P and T = Σ_{σ ⊃ M, σ ≠ π} t_σ = a + qχ(M) − t_π (Proposition 2.1(b)). By the definition of the spread,

```text
Σ_{R ∈ M \ {P}} k_R² = (K² + Δ_k(M))/q,    Σ_{σ ⊃ M, σ ≠ π} t_σ² = (T² + Δ_t(M))/q.
```

Insert these into the pencil identity on M. The terms without Δ are exactly those of the homogeneous case, and there [B-coll, Lemma 3.2] the difference of the two sides of the pencil identity equals 1/q times the difference of the two sides of (s − x)² + (n − x)² = q² x (if M ∉ L; n̂ cancels). The Δ terms contribute (q + 1)(Δ_k + Δ_t)/q to the left side. Multiplying by q gives the first equation. The second is the first for the complementary class, which has parameter q² + 1 − x, counts N₀ − s and N₀ − n, and has potentials −k and −t up to additive constants, so the same defects. *q.e.d.*

**Remark 3.3** (*reproduced computation; the flag inequality is prose*). We checked the identity exactly, over all triples (P, π, M), on a class with x = 5 in PG(3, 3) (2080 triples) and on classes with x = 10, 12, 13 in PG(3, 5) (29016 triples each): 0 violations. Dropping the defects gives the flag inequality [B-coll, Proposition 3.3]; the identity says exactly by how much it fails to be sharp.

The identity of Proposition 3.2 concerns one line of a pencil. Summing over the pencil, and splitting the point and plane sides, gives two further identities.

**Proposition 3.4** (*Lean: finite-sum algebra, with the pencil identity and the incidence sums as hypotheses*). Let (P, π) be a flag, k = k_P, t = t_π, u = p(P, π), s = s_P, n = n_π, and put B = b − k + qt and B′ = a − t + qk. Then, with M running over the q + 1 lines through P in π,

```text
Σ_M Δ_k(M) = q n(n + q) − q u² − (q + 1 − u)B² − u(B + q)²,
Σ_M Δ_t(M) = q s(s + q) − q u² − (q + 1 − u)B′² − u(B′ + q)².
```

*Proof.* The points of π other than P are partitioned by the lines M. On M \ {P} the numbers k_R + t have sum b + qχ(M) − k + qt = B + qχ(M) (Proposition 2.1(b)), so the sum of their squares is ((B + qχ(M))² + Δ_k(M))/q. Summing over M, adding (k + t)² = u² for the point P, and using Proposition 2.1(d) for π gives the first identity, since u of the lines M are class lines. The second is dual, using the partition of the planes through P other than π by their intersection with π. *q.e.d.*

Summing Proposition 3.2 over the pencil gives the sum of the two identities, so Proposition 3.4 adds one independent equation per flag: it fixes how the total defect of the pencil splits between points and planes. It is useful when the defects of the individual lines have different structure, as in Section 7. We checked both identities at every flag of the four classes of Remark 3.3 (*reproduced computation*, 0 violations on 520 and three times 4836 flags).

## 4. The elation-defect identity

Fix a flag (C, H), so C ∈ H. For each of the q² lines ℓ through C not in H put Δ_k(ℓ) = δ((k_R)_{R ∈ ℓ \ {C}}), and for each of the q² lines j of H not through C put Δ_t(j) = δ((t_σ)_{σ ⊃ j, σ ≠ H}). These are one-sided versions of the defects of Section 3.

**Theorem 4.1** (*Lean: the polynomial elimination from the two decomposition hypotheses*). For every flag (C, H), with d = p(C, H),

```text
(q − 1)(s_C − n_H)² + (q + 1)((q − 1)d − q² + x)² − q²(2x² − 2(q² + 1)x + q²(q + 1))
    = ((q² − 1)/q) W,    W = Σ_l Δ_k(l) + Σ_j Δ_t(j).
```

Equivalently, W = (2q/(q + 1))(q(q + 1)d(d − q) − 2(q + 1)d(n_H − x) + 2n_H(n_H − x) + qx(q² − x)).

*Proof.* Take n̂ = n_H, so b = n_H, a = x − n_H, t_H = 0 and k_C = d (Proposition 2.1(a)). The points off H are partitioned by the lines ℓ through C not in H; on ℓ \ {C} the values of k have sum b + qχ(ℓ) − d. Of these q² lines, ρ := s_C − d are class lines. As in the proof of Proposition 3.2,

```text
Σ_{R ∉ H} k_R² = (1/q) Σ_l ((b − d + qχ(l))² + Δ_k(l))
                = q(b − d)² + ρ(2(b − d) + q) + (1/q) Σ_l Δ_k(l).
```

Dually, the planes not through C are partitioned according to their intersection j with H; on the planes through j other than H the values of t have sum a + qχ(j), and η := n_H − d of the lines j are class lines, so

```text
Σ_{π ∌ C} t_π² = qa² + η(2a + q) + (1/q) Σ_j Δ_t(j).
```

On the other hand Σ_{R ∉ H} k_R² = Σ_P k_P² − Σ_{Q ∈ H} k_Q² with Σ_{Q ∈ H} k_Q² = Σ_{Q ∈ H} p(Q, H)² = n_H(n_H + q) by Proposition 2.1(a), (d), and Σ_{π: C ∉ π} t_π² = Σ_π t_π² − Σ_{π: C ∈ π} t_π² with

```text
Σ_{π ∋ C} t_π² = Σ_{π ∋ C} (d + t_π)² − 2d Σ_{π ∋ C} t_π − N₀d²
               = s_C(s_C + q) − 2d((q + 1)a + qd) − N₀d²
```

by Proposition 2.1(c), (d). Insert Lemma 2.2, add the two resulting equations, and eliminate s_C = x + (q + 1)d − n_H. The result is the stated formula for W; multiplying by (q² − 1)/q gives the first form. (The elimination is a polynomial identity in q, x, n_H, d; the Lean module proves it as a rational-function identity in the two decompositions.) *q.e.d.*

**Remark 4.2** (*reproduced computation; the negativity range is prose*). If all defects vanish, the identity is the equation in the proof of [B-coll, Theorem 4.1], whose right side q²(2x² − 2(q² + 1)x + q²(q + 1)) is negative for (q + 3)/2 ≤ x ≤ q² − (q + 1)/2. In general the theorem expresses the total defect around (C, H) in terms of four numbers. We checked it exactly at every flag of a class with x = 5 in PG(3, 3) and of classes with x = 10, 12, 13 in PG(3, 5): 0 violations on 520 + 3 × 4836 flags, and the symbolic elimination simplifies to zero (the sign form of Section 10.2(d)).

## 5. Root groups and p-adic homogeneity

Let q = $p^{h}$ be odd and N ≠ 0 a nilpotent 4 × 4 matrix over GF(q); if N³ ≠ 0 assume p ≥ 5. For λ ∈ GF(q) put exp(λN) = I + λN + (λ²/2)N² when N³ = 0 (this includes p = 3), and exp(λN) = I + λN + (λ²/2)N² + (λ³/6)N³ when N³ ≠ 0. For an additive subgroup A ≤ GF(q) of order $p^{f}$ with 1 ≤ f ≤ h, U_A = {exp(λN) : λ ∈ A} is a group of order $p^{f}$ (as exp(λN) exp(λ′N) = exp((λ + λ′)N)), whose image in PGL(4, q) we denote by the same symbol. Every element g of order p of PGL(4, q) arises in this way with A = GF(p): a lift of g can be scaled to be unipotent, and then ⟨g⟩ = U_{GF(p)} for N = log g.

**Lemma 5.1** (*Lean: invariant subspaces of exp(λN) over a field with 2, 3 invertible and N⁴ = 0; the characteristic 3, N³ = 0 case is prose*). For λ ≠ 0, the subspaces invariant under exp(λN) are exactly the N-invariant subspaces. Hence U_A acts semiregularly on the points, lines and planes that are not N-invariant.

*Proof.* With T = exp(λN) − I: in the N³ ≠ 0 case T = λN + (λ²/2)N² + (λ³/6)N³, so modulo N⁴ one has T² = λ²N² + λ³N³, T³ = λ³N³ and T − T²/2 + T³/3 = λN (valid when p ≥ 5); when N³ = 0 (including p = 3 for type (3, 1)) the exponential is T = λN + (λ²/2)N² and λN = T − T²/2, using only that 2 is invertible. Conversely T = λN u(N) with u(N) = I + (λ/2)N (plus (λ²/6)N² when N³ ≠ 0) invertible and commuting with N, so exp(λN) and λN are polynomials in one another; hence they have the same invariant subspaces, and if some non-identity element of U_A fixes a subspace, that subspace is N-invariant. The Lean proof formalises the N⁴ = 0 case under 2 and 3 invertible via the inverse-series identity N = λ⁻¹(T − T²/2 + T³/3); the characteristic 3, N³ = 0 case is the prose case above. *q.e.d.*

**Definition 5.2** (*prose*). Let U ≤ PGL(4, q) be a group of order $p^{f}$ and (P, π) a flag fixed by U. A line M with P ∈ M ⊂ π is *$p^{f}$-homogeneous* for (P, π) via U if U fixes M and acts semiregularly on the q points of M other than P and on the q planes through M other than π.

If U stabilises L, then k and t are constant on U-orbits, so on a $p^{f}$-homogeneous line the q values k_R, R ∈ M \ {P}, consist of m = q/$p^{f}$ values κ₁, …, κ_m, each taken $p^{f}$ times, and Δ_k(M) = $p^{2f}$ δ(κ₁, …, κ_m); likewise for t.

**Theorem 5.3** (*Lean: (a) the congruences; (c), (d) are Proposition 3.2 with Δ = $p^{2f}$δ and Lemma 2.3*). Let U of order $p^{f}$ stabilise L, and let M be $p^{f}$-homogeneous for the flag (P, π) via U. Put m = q/$p^{f}$, s = s_P, n = n_π, u = p(P, π) and c = χ(M). Then:

(a) k_P ≡ b and t_π ≡ a (mod $p^{f}$); hence s ≡ n ≡ u ≡ x (mod $p^{f}$).

(b) Δ_k(M) = $p^{2f}$ δ_k and Δ_t(M) = $p^{2f}$ δ_t, where δ_k is the spread of m integers with sum (b + qc − k_P)/$p^{f}$ and δ_t the spread of m integers with sum (a + qc − t_π)/$p^{f}$.

(c) If c = 0, then (s − x)² + (n − x)² + (q + 1)$p^{2f}$(δ_k + δ_t) = q²x; if c = 1, then (s − x − q)² + (n − x − q)² + (q + 1)$p^{2f}$(δ_k + δ_t) = q²(q² + 1 − x).

(d) δ_k ≥ r_k(m − r_k) and δ_t ≥ r_t(m − r_t), where r_k, r_t are the residues modulo m of the two sums in (b), and δ_k, δ_t are even; if m = 1 they vanish and M is homogeneous.

*Proof.* (a) The sum b + qc − k_P of k over M \ {P} is $p^{f}$ times the sum of the orbit values, so k_P ≡ b + qc ≡ b (mod $p^{f}$); likewise t_π ≡ a. Then s = a + (q + 1)k_P ≡ a + b = x, n ≡ x and u = k_P + t_π ≡ x. (b) is the remark before the theorem, (c) is Proposition 3.2 with (b), and (d) is Lemma 2.3, as m is odd. *q.e.d.*

For elations, the lines of Theorem 4.1 play the role of $p^{f}$-homogeneous lines, one side at a time.

**Theorem 5.4** (*prose*). Let U ≤ E(C, H) be a group of elations of order $p^{f}$ with centre C and axis H stabilising L, put m = q/$p^{f}$ and d = p(C, H). Then s_C ≡ n_H ≡ d ≡ x (mod $p^{f}$), and in Theorem 4.1

```text
W = p^{2f} W′,    W′ ≥ q²(r₁(m − r₁) + r₂(m − r₂)),    W′ even,
```

where r₁ and r₂ are the residues of (n_H − d)/$p^{f}$ and (x − n_H)/$p^{f}$ modulo m. If m = 1, then W = 0.

*Proof.* E(C, H) fixes every point of H and every plane through C, and acts regularly on the points other than C of each line through C not in H and on the planes other than H through each line of H not through C; so U acts semiregularly on these sets. With n̂ = n_H as in the proof of Theorem 4.1, the sum of k over ℓ \ {C} is n_H + qχ(ℓ) − d, so d ≡ n_H (mod $p^{f}$), and the sum of t over the planes through a line j ⊂ H, C ∉ j, other than H is x − n_H + qχ(j), so n_H ≡ x. Then s_C = x + (q + 1)d − n_H ≡ x. Each Δ_k(ℓ) is $p^{2f}$ times the spread of m orbit values with sum (n_H − d)/$p^{f}$ + mχ(ℓ), whose residue modulo m is r₁; similarly for Δ_t(j) with r₂; now apply Lemma 2.3 to each of the 2q² terms. *q.e.d.*

**Corollary 5.5** (*Lean: (a) and (d) arithmetic; (b), (c) prose*). Let N be nilpotent of type τ and U_A a root group of order $p^{f}$ stabilising L.

(a) τ = (2, 1, 1), with C = im N and H = ker N: s_C ≡ n_H ≡ p(C, H) ≡ x (mod $p^{f}$). If L is affine with respect to H (that is, n_H = 0), then $p^{f}$ | x.

(b) τ = (2, 2), with ℓ₀ = ker N = im N and Π_R = N⁻¹(R) the preimage under N of the 1-dimensional subspace R ⊂ im N (a projective plane through ℓ₀), for a point R ∈ ℓ₀: for every such R the q lines through R in Π_R other than ℓ₀ are $p^{f}$-homogeneous for (R, Π_R), so s_R ≡ n_{Π_R} ≡ p(R, Π_R) ≡ x (mod $p^{f}$); moreover Σ_{R ∈ ℓ₀} p(R, Π_R) = x + 2qχ(ℓ₀) exactly.

(c) τ = (3, 1), with P₀ = im N² and π₀ = ker N²: the q − 1 lines through P₀ in π₀ other than ker N and im N are $p^{f}$-homogeneous, so s_{P₀} ≡ n_{π₀} ≡ p(P₀, π₀) ≡ x (mod $p^{f}$).

(d) τ = (4), with P₀ = im N³, ℓ = ker N² and π₀ = ker N³: ℓ is $p^{f}$-homogeneous for (P₀, π₀), it is the only line fixed by U_A, and

```text
x ≡ s_{P₀} ≡ n_{π₀} ≡ p(P₀, π₀) ≡ χ(l)   (mod p^f).
```

In particular x ≡ 0 or 1 (mod $p^{f}$).

*Proof.* By Lemma 5.1 the orbit structure of U_A is read off from the N-invariant subspaces, which are determined in the proofs of [B-coll, Theorems 4.2, 4.3 and 4.5]; in each case the stated lines have P (resp. π) as their only N-invariant point (resp. plane through them), so Theorem 5.3(a) applies. (a) is Theorem 5.4. The exact sum in (b) is Proposition 2.1(a), (b) summed over the bijection R ↦ Π_R between the points of ℓ₀ and the planes through it. For (d), every line other than ℓ is not N-invariant, so it lies in a U_A-orbit of length $p^{f}$; hence x(q² + q + 1) = |L| ≡ χ(ℓ) (mod $p^{f}$), and q² + q + 1 ≡ 1. The Lean arithmetic proves: if $p^{f}$ | q, $p^{f}$ | k_P − b and $p^{f}$ | t_π − a then $p^{f}$ divides s − x, n − x, u − x; if $p^{f}$ | n_H and $p^{f}$ | n_H − x then $p^{f}$ | x; and if $p^{f}$ | q, c ∈ {0, 1} and $p^{f}$ | x(q² + q + 1) − c then $p^{f}$ | x or $p^{f}$ | x − 1. *q.e.d.*

**Remark 5.6** (*prose*). In PG(3, 5) there are classes with x = 10 and x = 16 admitting a regular unipotent element [B-coll]; indeed 10 ≡ 0 and 16 ≡ 1 (mod 5). For f = 1, Corollary 5.5(d) says that a class stabilised by a single regular unipotent element of order p has x ≡ 0 or 1 (mod p), in every PG(3, $p^{h}$) with p ≥ 5. In (b) and (c) the congruences put no restriction on x by themselves, because p(R, Π_R) and p(P₀, π₀) are unknown; their force comes from combining them with Theorem 5.3(c), (d), which is what the local test of Section 7 does.

## 6. Full root groups

In this section A = GF(q), so m = 1 and every $p^{f}$-homogeneous line is homogeneous.

**Lemma 6.1** (*Lean: both arithmetic cores; the incidence inputs are hypotheses*). Let U of order q stabilise L and fix a flag (P, π), and suppose that at least h′ of the lines through P in π are q-homogeneous via U, where h′ = q, or h′ = q − 1 and q ≥ 5. Then either x is trivial, or x = (q² + 1)/2, p(P, π) = (q + 1)/2 and {s_P, n_π} = {(q + 1)/2, q² + (q + 1)/2}, and some but not all of the homogeneous lines lie in L.

*Proof.* This is [B-coll, Lemma 3.5], whose proof extends to odd prime powers q. Its proof uses only Lemma 3.2 of [B-coll] (our Proposition 3.2 with zero defects), the congruences s_P ≡ n_π ≡ p(P, π) (mod q) (our Theorem 5.3(a) with $p^{f}$ = q; there they came from orbit lengths, here from a homogeneous line), the bound p(P, π) ≤ q + 1 − h′ when no homogeneous line is a class line, complementation, and arithmetic valid for every odd q; the hypothesis that the other lines through P or in π lie in orbits of length q is used there only to obtain the congruences. The Lean module proves the two arithmetic branches for q ≥ 5 in the reduced form: (i) for the "all homogeneous lines outside" branch, with the homogeneous equation reduced to (u − y)² + D² = 2u + 2qy, u ≤ 2 and the side condition D² ≤ (u + y)² coming from s, n ≥ 0, one gets x ≤ 2 or x ≥ q²; (ii) in the mixed branch, where both homogeneous equations hold with s + n = x + (q + 1)u, 1 ≤ u ≤ q, the count bounds 0 ≤ s, n ≤ N₀ and 0 ≤ s − u, n − u ≤ q² (both differences count class lines outside the common pencil; in particular max(s, n) − u ≤ q²), and q | s − x, n − x, one gets x = (q² + 1)/2, u = (q + 1)/2 and {s, n} = {(q + 1)/2, q² + (q + 1)/2}. With v = u − (q + 1)/2 and D = (s − n)/q the mixed equations give D² + v² = q² and the bounds give |D| ≤ q − |v|, forcing v = 0. In the outside branch y = (x − u)/q and the bound give y(q − y) ≤ u(u − 1), which also covers q = 3, h′ = q (then u ≤ 1); the Lean cores are stated for q ≥ 5. *q.e.d.*

*Proof of Theorem 1.1.* Type (2, 1, 1): U = E(C, H) and [B-coll, Theorem 4.1] holds for every odd q. (In our notation: m = 1 gives W = 0 in Theorem 4.1, and the term q²(2x² − 2(q² + 1)x + q²(q + 1)) of the rearranged equation (Remark 4.2) is negative for (q + 3)/2 ≤ x ≤ q² − (q + 1)/2.)

Type (2, 2): by Corollary 5.5(b) and Lemma 5.1, at every R ∈ ℓ₀ the whole pencil of (R, Π_R) is fixed and q of its lines are homogeneous. If x were non-trivial, Lemma 6.1 would give p(R, Π_R) = (q + 1)/2 for all q + 1 points R, so (q + 1)²/2 = x + 2qχ(ℓ₀) = (q² + 1)/2 + 2qχ(ℓ₀), that is, q = 2qχ(ℓ₀), which is impossible.

Type (3, 1): the N-invariant lines are the q + 1 lines through P₀ in π₀ [B-coll, Theorem 4.3], so the pencil is fixed, and q − 1 of its lines are homogeneous; apply Lemma 6.1 with h′ = q − 1. This also follows from [B-coll, Remark 4.4], which already records the prime-power case.

Type (4): the proof of [B-coll, Theorem 4.5] uses that ℓ is homogeneous, that s_{P₀} ≡ n_{π₀} ≡ χ(ℓ) (mod q), and that p(P₀, π₀) ∈ {χ(ℓ), χ(ℓ) + q}; the first two are Corollary 5.5(d) with $p^{f}$ = q, and the last holds because the q lines through P₀ in π₀ other than ℓ form one U-orbit (on them exp(λN) acts as a translation by λ in a suitable coordinate). After replacing L by its complement if necessary (which preserves the hypotheses and replaces x, s_{P₀}, n_{π₀}, χ(ℓ) by q² + 1 − x, N₀ − s_{P₀}, N₀ − n_{π₀}, 1 − χ(ℓ)), the elimination that follows is arithmetic valid for every odd q, and we print it. With c = χ(ℓ) = 0, A = s_{P₀} − x, B = n_{π₀} − x and A − B = qD, the homogeneous pencil gives A + B = (q + 1)u − x and A² + B² = q²x with u = p(P₀, π₀) ∈ {0, q}. As q | (q + 1)u − x = u + qu − x, put y = (x − u)/q ∈ ℤ (also Corollary 5.5(d)); then A + B = q(u − y) and (u − y)² + D² = 2u + 2qy, while s_{P₀}, n_{π₀} = x + (q/2)(u − y ± D). For u = 0: x = qy, (y − q)² + D² = q² and |D| ≤ y (as s_{P₀}, n_{π₀} = (q/2)(y ± D) ≥ 0); y = 0 gives x = 0, and if y ≠ 0 then D² = y(2q − y) ≤ y² gives y ≥ q, while x = qy ≤ q² + 1 gives y ≤ q, so y = q and x = q². For u = q: x = q(1 + y); put w = q − y, so x = q(q + 1 − w); the relation becomes (q + w)² + D² = q(3q + 2) and s_{P₀}, n_{π₀} = (q/2)(2q + 2 − w ± D); here |D| ≤ w follows from max(s_{P₀}, n_{π₀}) − u ≤ q² (subtracting u = q gives q² − qw/2 + q|D|/2 ≤ q²), and x is non-trivial exactly when 2 ≤ w ≤ q. Finally, gcd(q, 3q + 2) = 1, and if q ≡ 3 (mod 4), then 3q + 2 ≡ 3 (mod 4) has a prime factor ≡ 3 (mod 4) to an odd power, so q(3q + 2) is not a sum of two squares. *q.e.d.*

| q | $p^{h}$ | values of x allowed by Theorem 1.1(b) |
|---:|---|---|
| 121 | 11² | 4114, 10528 |
| 125 | 5³ | 4250, 4500, 5125, 10501, 11126, 11376 |
| 169 | 13² | 8450, 8957, 19605, 20112 |
| 625 | 5⁴ | 105625, 138125, 141250, 249376, 252501, 285001 |
| 841 | 29² | 190066, 192589, 195953, 218660, 232957, 474325, 488622, 511329, 514693, 517216 |

**Table 1** (*reproduced computation; values closed under x ↦ q² + 1 − x*). Proper prime powers q = $p^{h}$ ≤ 1400, p ≥ 5, for which Theorem 1.1(b) allows a parameter, with all allowed values. For q ∈ {25, 49, 289, 343, 361, 529, 961, 1331, 1369} there are none. For q ≤ 1400 prime the values are those of [B-coll, Theorem 1.1].

*Proof of Corollary 1.2.* The first two statements are Theorem 1.1. A proper parabolic subgroup of PGL(4, q) is the stabiliser of a flag of subspaces, and its unipotent radical contains that of the stabiliser of a single point, line or plane of the flag. The unipotent radical of the stabiliser of a point C (resp. plane H) is the group of all elations with centre C (resp. axis H), and that of a line ℓ consists of the matrices [[I, X], [0, I]] in a basis adapted to ℓ, among which those with X = α $e_i e_j^{T}$, α ∈ GF(q), form a group E(C, H). A Sylow p-subgroup is the unipotent radical of a Borel subgroup. *q.e.d.*

**Remark 6.2** (*prose*). For q prime, Theorem 1.1 is [B-coll, Theorem 1.1], and for type (3, 1) the prime-power case was noted in [B-coll, Remark 4.4]. The new points for q = $p^{h}$, h ≥ 2, are type (2, 2), the gcd argument in type (4) (the prime-power values in Table 1), and the type (2, 2) exclusion in Corollary 1.2; its parabolic and Sylow consequences follow from the prior elation exclusion [B-coll, Theorem 4.1] alone. Groups of order q that are not root groups are not covered; for example, with q = p², α, β ∈ GF(p), N₁ = E₁₃ and N₂ = E₁₃ + E₂₄ (matrix units), all products N_i N_j vanish and {I + αN₁ + βN₂ : α, β ∈ GF(p)} has order q; the element at (α, β) = (1, 0) has type (2, 1, 1) and the element at (α, β) = (0, 1) has type (2, 2).

## 7. Proper root groups: the local test

Now let f < h, so m = q/$p^{f}$ ≥ p. The orbit values on a $p^{f}$-homogeneous line need no longer be equal, and Theorem 5.3 gives necessary conditions rather than equations. We collect them into a finite test.

**The test.** For given q, f, type τ and x with 3 ≤ x ≤ q² − 2, the test asks for integers n̂ ∈ [0, q] with x(x − 1) + 2n̂(n̂ − x) ≡ 0 (mod q + 1) (the reduction of the pencil identity modulo q + 1, [B-coll, Remark 2.3]; this is weaker than the modular equality x(x − 1)/2 + n(n − x) ≡ 0 (mod q + 1) of [GM14] when q is odd, and the counts 'adm.' in Table 2 are relative to this weaker filter, not to the [GM14] admissibility) and data at the fixed flags as follows. A *flag datum* (s, n, u) satisfies s ≡ a and n ≡ b (mod q + 1), s + n = x + (q + 1)u, 0 ≤ u ≤ min(s, n), u ≤ q + 1, max(s, n) − u ≤ q², and s ≡ n ≡ u ≡ x (mod $p^{f}$). It *passes for c ∈ {0, 1}* if the number E = q²x − (s − x)² − (n − x)² for c = 0, respectively E = q²(q² + 1 − x) − (s − x − q)² − (n − x − q)² for c = 1 (the right-hand side minus the two squared count terms in Theorem 5.3(c)), is a non-negative multiple of (q + 1)$p^{2f}$ and E/((q + 1)$p^{2f}$) = δ_k + δ_t for spreads δ_k, δ_t of m integers with the sums of Theorem 5.3(b), lying in the ranges forced by χ(M) ≤ k_R + t_π = p(R, π) ≤ q + χ(M), χ(M) ≤ k_P + t_σ = p(P, σ) ≤ q + χ(M) and 0 ≤ s_R, n_σ ≤ N₀, for R ∈ M \ {P} and σ ⊃ M, σ ≠ π. For m ≤ 7 the attainable spreads are enumerated exactly; for m > 7 we use Lemma 2.3 (lower bound and parity) and the range.

- Type (3, 1): a flag datum at (P₀, π₀) and a number c′ ∈ [max(0, u − 2), min(q − 1, u)] of $p^{f}$-homogeneous class lines, passing for c = 0 if c′ ≤ q − 2 and for c = 1 if c′ ≥ 1.
- Type (4): c ∈ {0, 1} with x ≡ u ≡ c (mod $p^{f}$) and a flag datum passing for c.
- Type (2, 2): c₀ = χ(ℓ₀) and q + 1 flag data (one for each point R ∈ ℓ₀), written (s_R, n_{Π_R}, u_R) with u_R = p(R, Π_R), each satisfying 0 ≤ u_R − c₀ ≤ q and passing for c = 0 if fewer than q of its $p^{f}$-homogeneous lines are class lines and for c = 1 if at least one is, whose potentials (k_R, t_{Π_R}) satisfy Σ_R k_R = b + qc₀, Σ_R t_{Π_R} = a + qc₀ and the pencil identity on ℓ₀, i.e. (q + 1) Σ_R (k_R² + t_{Π_R}²) = a(a + q) + b(b + q) + q(q + 1)² c₀. The existence of such a multiset of q + 1 data is an integer feasibility problem, which we decide exactly with the CP-SAT solver of OR-Tools.
- Elations: integers d, s, n with s + n = x + (q + 1)d, s ≡ n ≡ d ≡ x (mod $p^{f}$), 0 ≤ d ≤ q + 1, d ≤ min(s, n), max(s, n) − d ≤ q², the residue of n satisfying the condition on n̂, and W from Theorem 4.1 satisfying Theorem 5.4.

**The coupled test.** The basic test uses each line of a fixed pencil separately. The coupled test adds the pencil-sum identities (Proposition 3.4) at the fixed flags, which tie the defects of all lines of the pencil together; for this one needs the structure of the defects on every line of the pencil, not only on the $p^{f}$-homogeneous ones.

- Type (3, 1). Besides the q − 1 $p^{f}$-homogeneous lines, the pencil at (P₀, π₀) contains ker N and im N. Every point R ≠ P₀ of ker N is fixed by U_A, and ker N is the only U_A-invariant line through R, so the other lines through R lie in orbits of length $p^{f}$ and s_R ≡ χ(ker N) (mod $p^{f}$); hence the q values k_R lie in one residue class modulo $p^{f}$, and Δ_k(ker N) is $p^{2f}$ times the spread of q integers. The planes through ker N other than π₀ lie in orbits of length $p^{f}$. (Since gcd(q + 1, $p^{f}$) = 1, s_R ≡ s_{R′} (mod $p^{f}$) gives k_R ≡ k_{R′} (mod $p^{f}$) by k_R = (s_R − a)/(q + 1).) Dually, the points of im N other than P₀ lie in orbits of length $p^{f}$, and every plane σ ⊃ im N with σ ≠ π₀ is fixed, with n_σ ≡ χ(im N) (mod $p^{f}$) (the plane π₀ is excluded; the sum over the q planes other than π₀ is the one entering the defect of im N). The test asks for a choice of Δ_k(M) and Δ_t(M) for each of the q + 1 lines, of these forms and satisfying Proposition 3.2 on each line, whose sums satisfy Proposition 3.4. This is a subset-sum problem, decided exactly with bitsets.
- Type (2, 2). At (R, Π_R) the pencil consists of ℓ₀ and q $p^{f}$-homogeneous lines, and Δ_k(ℓ₀) at this flag is q(Q − k_R²) − (Σ_{R′ ∈ ℓ₀} k_{R′} − k_R)² with Q = Σ_{R′ ∈ ℓ₀} k_{R′}² (dually for t). We add Q as a variable to the CP-SAT model and require, for every flag datum used, that Proposition 3.4 can be satisfied with that Q.
- Type (4). The q lines of the pencil other than ℓ fall into m orbits of length $p^{f}$; the defects are constant on each orbit and even, and Proposition 3.4 becomes the modulo-$p^{f}$ and bound conditions checked by `test_4c` of `coupled2.py`.
- Elations. We found no fixed flag whose pencil carries useful structure, so there is no coupled version.

A parameter *survives* a test if the test can be satisfied. Every condition is necessary, so a class with parameter x stabilised by U_A makes x survive both tests. All arithmetic is exact (Python integers). CP-SAT is used only for the type (2, 2) multiset feasibility checks of the basic and coupled tests (60 s limit per call, one worker); a call returning UNKNOWN raises in the basic test and marks the parameter undecided in the coupled test, and in the fresh runs none did. The predicate actually evaluated for every entry of Table 2 is the one in the scripts `localtest2.py`, `coupled.py` and `coupled2.py` (the same files are in `checks/repro/`); the prose above is a summary of it, and in detail:

- Spreads (`localtest2.py`). For a flag datum with c = χ(M) ∈ {0, 1}, k = k_P, t = t_π, a = x − n̂, b = n̂, the point values k_R are taken in [klo, khi] with klo = c − t raised until a + (q + 1)klo ≥ 0 and khi = q + c − t lowered until a + (q + 1)khi ≤ N₀, and the plane values t_σ in [tlo, thi] with tlo = max(c − k, 0) and thi = q + c − k lowered until b + (q + 1)thi ≤ N₀ (from χ(M) ≤ k_R + t_π ≤ q + χ(M) and 0 ≤ s_R, n_σ ≤ N₀). Write δ = E/((q + 1)$p^{2f}$) for the defect budget left to the line and S₁ = (b + qc − k)/$p^{f}$, S₂ = (a + qc − t)/$p^{f}$ for the two sums. For m ≤ 7 the spreads of the m integers with a given sum in this range are enumerated exactly, and δ is tested as a sum δ_k + δ_t of two enumerated spreads; for m > 7 the basic test requires m·klo ≤ S₁ ≤ m·khi, m·tlo ≤ S₂ ≤ m·thi, δ ≥ ρ₁(m − ρ₁) + ρ₂(m − ρ₂) with ρ_i = S_i mod m, and δ ≡ (m − 1)(S₁ + S₂) (mod 2) — the lower bound and parity of Lemma 2.3 applied to the two spreads separately and summed (there is no upper bound in this branch); the relaxation is a consequence of Lemma 2.3, so the condition stays necessary.
- Coupled type (3, 1) (`coupled.py`, bitset subset-sum search). On the point side of ker N and the plane side of im N the q values lie in one residue class modulo $p^{f}$ (q integers, `fix`); on the plane side of ker N and the point side of im N the values are constant on orbits of length $p^{f}$ (m orbit values, `orb`). A spread of cnt integers in a range [lo, hi] of length R = hi − lo is enumerated exactly when cnt ≤ 7, or when cnt·R ≤ 60 and R ≤ 12, and otherwise replaced by the bounds ρ(cnt − ρ) ≤ δ ≤ (cnt²//4)R², δ ≡ (cnt − 1)S (mod 2) with ρ = S mod cnt (membership in this range); the lower bound and the parity are Lemma 2.3, the upper bound follows by maximising the spread at the interval endpoints. For the q − 1 $p^{f}$-homogeneous lines of the pencil the script computes the point-side and plane-side spread sets separately (`line_options`, each exact or a bounds range as above) and keeps the values δ_k with E/((q + 1)$p^{2f}$) − δ_k in the plane-side set; the subset-sum over the pencil uses bitsets. Each condition is Proposition 3.2 on the lines of the pencil and Proposition 3.4 summed over them.
- Coupled type (2, 2) (`coupled2.py`, `test_22c`): parameters passing the basic test and the arithmetic filters above (residue and range conditions, non-empty candidate data) are submitted to the CP-SAT model over the multiset of q + 1 flag data with the shared Q = Σ_R k_R² as a variable, the spread sets being computed by `line_options` with the threshold rule above (exact when cnt ≤ 7, or cnt·R ≤ 60 and R ≤ 12, bounds otherwise); acceptance is a witness (status OPTIMAL or FEASIBLE) on a submitted model and rejection an INFEASIBLE verdict (UNKNOWN would mark the parameter undecided; none did).
- Coupled type (4) (`coupled2.py`, `test_4c`, deterministic integer arithmetic). For a flag datum with c = χ(ℓ), (u − c)/$p^{f}$ = c₂ ∈ [0, m] and the orbit spread sets of the previous items (computed with the same threshold rule), it requires Δ_k(ℓ)/$p^{2f}$ ∈ Vℓ (candidate orbit spreads returned by `line_options`), e_o = E_o/(q + 1) even where E_o = q²x − (s − x)² − (n − x)² (o = 0) and E_o = q²(q² + 1 − x) − (s − x − q)² − (n − x − q)² (o = 1) is the defect budget of a pencil line from Proposition 3.2, F_K = q n(n + q) − q u² − (q + 1 − u)B² − u(B + q)² = Σ_M Δ_k(M) over the pencil and F_T dual (Proposition 3.4). With one representative M_O per nonfixed orbit, F_K = Δ_k(ℓ) + $p^{f}$ Σ_O Δ_k(M_O), so r = (F_K − Δ_k(ℓ))/$p^{f}$ = Σ_O Δ_k(M_O), and with e_max = c₂e₁ + (m − c₂)e₀ the test requires r ≤ e_max, r ≡ 0 (mod 2), and (F_T − (e_c − Δ_k(ℓ)))/$p^{f}$ + r = e_max. Every condition is a consequence of Proposition 3.2, Theorem 5.3(b), Proposition 3.4 and Lemma 2.3 (evenness).

The range checks (0 ≤ u ≤ q + 1, 0 ≤ u − c₀ ≤ q, 0 ≤ d ≤ q + 1) are those stated above in the test definitions. The coupled test was run for q = 243, $p^{f}$ = 81 for types (2, 2) and (3, 1), and for the listed q and f of Table 2 where a count is printed; elsewhere it is marked n.c.

**Checks** (*reproduced computation*). For q ∈ {5, 7, 11, 13} and f = h = 1 both tests return exactly the parameters of [B-coll, Theorem 1.1]: none for elations and type (2, 2), only (q² + 1)/2 for type (3, 1), and {10, 16} (q = 5), none (q = 7, 11), {52, 65, 105, 118} (q = 13) for type (4). For f = h and q ∈ {9, 25, 27, 49, 81} the tests return exactly what Theorem 1.1 predicts (nothing for elations and (2, 2), only (q² + 1)/2 for (3, 1), nothing for (4) when q ∈ {25, 49}). For type (4) with f = h the basic test returns exactly the values of Table 1 for q = 121 and q = 125. In PG(3, 5), where classes with x = 10 and 16 admitting a regular unipotent element exist [GM18, B-coll], both values survive. The Bruen–Drudge parameter (q² + 1)/2, attained by classes whose stabiliser contains root groups of type (3, 1) [BD99, B-coll], must survive type (3, 1) for every f and both tests for those classes; numerically it is present in every (3, 1) survivor list reported in Table 2. (The stabilisers described in [CP19], [FMX15], [DDMR16], [FMRXZ21] were not checked, those papers being read only through the survey and abstracts.) Every survivor list is closed under x ↦ q² + 1 − x, and for parameters realised by actual classes the subgroup inclusion guarantees nesting; for the computed lists, nesting was verified as a regression check for every adjacent pair of levels for which both lists exist, and the coupled survivors are among the basic ones (the coupled scripts apply the basic test as well, so the coupled predicate includes the basic conditions; the q = 243 coupled lists, where the basic test is marked n.c., are therefore not weaker than a basic run). Finally, the pencil-sum identities used by the coupled test were checked on explicit classes (Section 10.2(c): 0 violations on 520 and three times 4836 flags; Remark 3.3 reports the single-line check of Proposition 3.2).

**Computational result 7.1** (*reproduced computation*). Table 2 gives the number of parameters 3 ≤ x ≤ q² − 2 that survive the basic and the coupled test, for q ∈ {9, 25, 27, 49, 81} and the listed f values (m = 1, 3, 5, 7 or 9; Table 2 lists every row reported), each listed type, and for q = 243, $p^{f}$ = 81 the coupled test for types (2, 2) and (3, 1), together with the number of a-priori admissible parameters (those for which some n̂ satisfies the congruence above).

| q | $p^{f}$ | m | adm. | (2, 1, 1) | (2, 2) | (3, 1) | (4) | spreads |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 9 | 3² | 1 | 45 | 0 | 0 / 0 | 1 / 1 | – | exact |
| 9 | 3¹ | 3 | 45 | 45 | 21 / 17 | 31 / 25 | – | exact |
| 25 | 5² | 1 | 333 | 0 | 0 / 0 | 1 / 1 | 0 / 0 | exact |
| 25 | 5¹ | 5 | 333 | 331 | 181 / 179 | 231 / 213 | 94 / 94 | exact |
| 27 | 3³ | 1 | 387 | 0 | 0 / 0 | 1 / 1 | – | exact |
| 27 | 3² | 3 | 387 | 385 | 20 / 18 | 221 / 117 | – | exact |
| 27 | 3¹ | 9 | 387 | 385 | 215 / 213 | 257 / 249 | – | bounds |
| 49 | 7² | 1 | 669 | 0 | 0 / 0 | 1 / 1 | 0 / 0 | exact |
| 49 | 7¹ | 7 | 669 | 665 | 405 / 403 | 479 / 445 | 138 / 138 | exact |
| 81 | 3⁴ | 1 | 3357 | 0 | 0 / 0 | 1 / 1 | – | exact |
| 81 | 3³ | 3 | 3357 | 3341 | 10 / 10 | 2219 / 69 | – | exact |
| 81 | 3² | 9 | 3357 | 3349 | 2117 / n.c. | 2487 / 2243 | – | bounds |
| 243 | 3⁴ | 3 | 22503 | n.c. | n.c. / 10 | n.c. / 51 | – | exact |

**Table 2** (*reproduced computation; Computational result 7.1*). Survivors of the basic / coupled test; elations have only the basic test. "adm." is the number of x ∈ [3, q² − 2] satisfying the congruence on n̂; a dash means the type does not occur (p = 3 for type (4)); in a cell a / b, n.c. before the slash means the basic test was not run and n.c. after the slash that the coupled test was not run. "spreads" gives the basic-test rule for the m orbit values: enumerated exactly when m ≤ 7 and replaced by the bounds of Lemma 2.3 otherwise; the coupled tests use the threshold of Section 7 for every spread set (exact when cnt ≤ 7, or cnt·R ≤ 60 with R ≤ 12, and bounds otherwise, for both the m orbit values and the q values in a residue class). The rows f = h agree with Theorem 1.1. In the p = 3 rows the characteristic-3 case of Lemma 5.1 (used for actual classes) is the prose case. The counts are for the scripted filters: the [Me10] exclusion (2 < x ≤ q) is not applied and the filter is the congruence of Section 7, not the full [GM14] congruence. For type (2, 2) the basic and coupled counts are solver-decided: a parameter that passes the arithmetic filters is submitted to CP-SAT on the integer multiset model, and every submitted model was decided (a witness, status OPTIMAL or FEASIBLE, for the survivors; INFEASIBLE for the rejected parameters; 60 s limit per call, one worker; no call returned UNKNOWN in the fresh runs); the type (4) coupled test is deterministic integer arithmetic.

**Computational result 7.2** (*reproduced computation*). The survivors of the coupled test for type (2, 2) with m = 3 are:

- q = 9, $p^{f}$ = 3: 21, 22, 25, 30, 32, 36, 37, 40, 41, 42, 45, 46, 50, 52, 57, 60, 61;
- q = 27, $p^{f}$ = 9: 225, 226, 274, 280, 288, 289, 336, 337, 349, 381, 393, 394, 441, 442, 450, 456, 504, 505;
- q = 81, $p^{f}$ = 27: 2133, 2134, 2296, 2952, 2953, 3609, 3610, 4266, 4428, 4429;
- q = 243, $p^{f}$ = 81 (10 values): 19521, 19522, 20008, 26352, 26353, 32697, 32698, 39042, 39528, 39529.

For type (3, 1) with m = 3 and q ∈ {27, 81, 243} they are:

- q = 27, $p^{f}$ = 9 (117 values): 58, 98, 101, 112, 113, 114, 120, 121, 128, 136, 141, 146, 153, 154, 157, 160, 162, 168, 169, 170, 176, 178, 181, 184, 185, 202, 209, 210, 213, 216, 217, 218, 224, 225, 226, 232, 233, 234, 237, 240, 265, 266, 269, 280, 281, 282, 288, 289, 296, 304, 314, 321, 322, 325, 330, 336, 338, 357, 365, 373, 392, 394, 400, 405, 408, 409, 416, 426, 434, 441, 442, 448, 449, 450, 461, 464, 465, 490, 493, 496, 497, 498, 504, 505, 506, 512, 513, 514, 517, 520, 521, 528, 545, 546, 549, 552, 554, 560, 561, 562, 568, 570, 573, 576, 577, 584, 589, 594, 602, 609, 610, 616, 617, 618, 629, 632, 672;
- q = 81, $p^{f}$ = 27 (69 values): 164, 805, 1044, 1068, 1149, 1230, 1232, 1418, 1629, 1657, 1789, 1970, 2110, 2132, 2133, 2134, 2296, 2297, 2298, 2320, 2401, 2484, 2534, 2613, 2641, 2693, 2721, 2773, 2801, 2937, 3012, 3176, 3198, 3200, 3281, 3362, 3364, 3386, 3550, 3625, 3761, 3789, 3841, 3869, 3921, 3949, 4028, 4078, 4161, 4242, 4264, 4265, 4266, 4428, 4429, 4430, 4452, 4592, 4773, 4905, 4933, 5144, 5330, 5332, 5413, 5494, 5518, 5757, 6398;
- q = 243, $p^{f}$ = 81 (51 values): 488, 5248, 5490, 8393, 9762, 10005, 10248, 10250, 15008, 15250, 19034, 19520, 19521, 19522, 20008, 20009, 20010, 21621, 24280, 24522, 24768, 25010, 27913, 29280, 29282, 29525, 29768, 29770, 31137, 34040, 34282, 34528, 34770, 37429, 39040, 39041, 39042, 39528, 39529, 39530, 40016, 43800, 44042, 48800, 48802, 49045, 49288, 50657, 53560, 53802, 58562.

**Remark 7.3** (*reproduced computation*). For q = 81 and q = 243 (type (2, 2), $p^{f}$ = q/3) the ten survivors of the coupled test are given by the same expressions in q. With A₀ = (q − 3)/3, B₀ = (q − q/9)/2, C₀ = (q + q/9 − 2)/2 and D₀ = 2q/3 they are

```text
(q + 1)A₀ + 1, (q + 1)A₀ + 2, (q + 1)(A₀ + 2), (q + 1)B₀, (q + 1)B₀ + 1,
(q + 1)C₀ + 1, (q + 1)C₀ + 2, (q + 1)(D₀ − 2) + 2, (q + 1)D₀, (q + 1)D₀ + 1,
```

which are closed under x ↦ q² + 1 − x and all congruent to 0, 1 or 2 modulo q + 1. For q = 27 these ten values survive together with eight others. We do not know whether the pattern persists for q = $3^{h}$, h ≥ 6, or whether it can be proved.

The pattern in Table 2 has a simple explanation. When m = 3 the attainable spreads of three integers are sparse (they are the numbers 2(α² + αβ + β²)), so the equations of Theorem 5.3(c) are hard to satisfy. For type (2, 2) all q + 1 flags on ℓ₀ carry q $p^{f}$-homogeneous lines each and are tied together by the identities on ℓ₀, so few parameters survive even in the basic test. For type (3, 1) only one flag is constrained, and the coupling of its pencil through Proposition 3.4 is what makes the difference (for q = 81 and $p^{f}$ = 27, from 2219 survivors to 69). With m = 3 the proportion of surviving parameters for type (3, 1) falls quickly: 117 of 387 for q = 27, 69 of 3357 for q = 81 and 51 of 22503 for q = 243. For elations Theorem 5.4 only gives a lower bound on a sum of 2q² spreads, which is rarely restrictive.

## 8. PG(3, 9) and collineations of order 3

In PG(3, 9) the existence of classes with x ∈ {36, 37} is open [B9]; [B-coll] excludes collineations of order 41 for such a class and reports computer searches indicating that it has none of order 7 or 13. [B-coll, §7.2] already excludes the full order-9 elation group E(C, H) and the full group U of order 9 of type (3, 1), to which the condition (81 + 1)/2 = 41 of [B-coll, Remark 4.4] applies, and Theorem 1.1 excludes the full order-9 root group of type (2, 2); this leaves single order-3 elements (the order-3 subgroups) of all three types (2, 1, 1), (2, 2) and (3, 1) open; the present computation is for the root group of order 3 generated by such an element. A collineation of order 3 lies in PGL(4, 9) (as |Gal(GF(9)/GF(3))| = 2) and is unipotent of type (2, 1, 1), (2, 2) or (3, 1); it generates a root group of order 3, so f = 1 and m = 3.

**Computational result 8.1** (*reproduced computation*). For q = 9, f = 1 the survivors (of the coupled test for types (2, 2) and (3, 1)) are

- elations: 5, 6, 7, 10, 11, 12, 15, 16, 17, 20, 21, 22, 25, 26, 27, 30, 31, 32, 35, 36, 37, 40, 41, 42, 45, 46, 47, 50, 51, 52, 55, 56, 57, 60, 61, 62, 65, 66, 67, 70, 71, 72, 75, 76, 77;
- type (2, 2): 21, 22, 25, 30, 32, 36, 37, 40, 41, 42, 45, 46, 50, 52, 57, 60, 61;
- type (3, 1): 16, 17, 20, 21, 22, 25, 26, 30, 32, 36, 37, 40, 41, 42, 45, 46, 50, 52, 56, 57, 60, 61, 62, 65, 66.

In particular 36 and 37 survive for every type. The list for elations also contains 5, 6, 7 and their complements 75, 76, 77, already excluded by [Me10]; the filter is the congruence of Section 7, not the full [GM14] congruence.

So neither test decides whether a class with x ∈ {36, 37} can have a collineation of order 3. For type (3, 1) the coupled test leaves 12 flag data (n̂, s_{P₀}, n_{π₀}) for x = 36 and 16 for x = 37 (6 and 8 up to duality, which swaps s_{P₀} and n_{π₀}). We also tried the exact orbit models of [B-coll, Section 8] for order 3: the model for type (3, 1) has 2494 line orbits, and CP-SAT reached its 300 s limit on a case with x = 41, where a class exists (status UNKNOWN after 302 s), and its 180 s limit on the x = 36 case (n̂, s_{P₀}, n_{π₀}) = (0, 36, 0) (UNKNOWN after 182 s). Both runs are *trials*: they reached their time limit with status UNKNOWN and give no information beyond what is stated. We leave the order-3 question open.

## 9. Remarks and open problems

1. The coupled test uses the pencils of the fixed flags (P₀, π₀) and (R, Π_R). In type (3, 1) the points of ker N and the planes through im N are also fixed, and their pencils carry the same kind of structure; a test that couples all fixed flags could be stronger still, and might decide the cases left in PG(3, 9).
2. For proper groups of elations the test excludes almost nothing. Does some non-trivial class in a PG(3, $p^{h}$), h ≥ 2, admit an elation? By Theorem 5.4 it would satisfy s_C ≡ n_H ≡ x (mod p). (The construction papers [CP19, FMX15, DDMR16, FMRXZ21] were read only through the survey and abstracts, so their stabilisers were not checked against this question.)
3. Groups of order q that are not root groups, and collineations of order p outside PGL(4, q) (field automorphisms when p | h), are not treated here.
4. The values in Table 1 for q ∈ {121, 125, 169, 625, 841} are open in the same sense as x = 65 for q = 13 in [B-coll]: whether a class with that parameter admits a root group of the stated type is undecided by Theorem 1.1(b) (and is not settled by [B-coll] or by the PG(3, 5) classification of [GM18], which concerns other fields).

**Data and code.** The supplementary archive contains the scripts for the local tests (localtest2.py, coupled.py, coupled2.py), the exact checks of Propositions 3.2, 3.4 and Theorem 4.1 on explicit classes (defect_check.py, pencil_sum_check.py, elation_identity_check.py), the computer-algebra verification of the elimination in Theorem 4.1 (sympy_elation.py), the table builder with the type-(4) enumeration of Table 1 (mktables.py), the closed-form check (pattern22.py), and the authoritative fresh logs in `checks/repro/` from which Table 2 and the lists above were generated (Table 1 is produced by the `mktables.py` enumeration `u4_values`, not from a test log; the shipped `lt3_q25.log` and `lt3_q49.log` carry superseded rows not used by `mktables.py`; see `checks/REPRO_NOTES.md`). The Lean project carries the formalised arithmetic core and its verification records.

## 10. Verification

This section records what was formalised in Lean 4, what was reproduced by independent computation, and what is prose or trial. No machine or host name appears; checks were run on a compute host and re-run from fresh copies.

### 10.1 Lean project and gate

The Lean project (Lean v4.25.0, Mathlib v4.25.0, commit `9c739ed9e7ea650009c3af6866dc6552897f1407`; 5 files, 819 lines, 27 declarations) defines `spread` (Lemma 2.3), `delta` (finite sums over ℚ), the finite-sum identities (Lemma 2.2, Propositions 3.2 and 3.4, Theorem 4.1), the congruence lemmas of Theorem 5.3(a) and Corollary 5.5, the fixed-pencil arithmetic cores of Lemma 6.1, and `expN` with the invariant-subspace theorem of Lemma 5.1. The gate prints PASS on its 22 required declarations with standard axioms only, the tamper suite rejects all six planted defects, and every declaration uses only `propext`, `Classical.choice`, `Quot.sound` or no axioms. The battery rows also record what is not clean, as the deposit's `VERIFICATION.md` and battery report show: the contradiction probe probed 25 of the 27 hypothesis sets ok and skipped 2 declarations with no propositional hypotheses (`int_mul_pred_nonneg`, `smul_end_chain`) as no-hyp; the satisfiability layer certified 20 of the 27 statements and recorded 7 unresolved (`moment_k`, `moment_t`, `pencil_defect_identity_zero`, `pencil_defect_identity_one`, `elation_defect_identity`, `fixed_pencil_mixed_arith`, `invariant_subspaces_exp`), all counted in the 27. The hypotheses of the 7 are jointly satisfiable — the first five by the stored classes of Section 10.2(a), (b) (for the class with x = 5 in PG(3, 3), Σ_P(s_P − x) = q(q + 1)x = 60 and Σ_P(s_P − x)² = q(q + 1)x(N₀ − x) = 480, and likewise for planes; the identity checks hold with 0 violations), `fixed_pencil_mixed_arith` by q = 5, x = 13, u = 3, s = 3, n = 28, and `invariant_subspaces_exp` by a single Jordan block over ℚ with λ = 1. One conclusion mutation survives (`fixed_pencil_outside_arith`, the weakening x ≤ 2 to x ≤ 3, benign), and two hypotheses are unused and kept because the paper states them (`hq : q ≠ 0` of `elation_defect_identity`, `hq : 5 ≤ q` of `fixed_pencil_mixed_arith`). The semantic bridges of the two copies of the spread (`spread_cast`, `delta_fin`) and the finite-sum hypotheses are listed in the deposit's layer-10 record; the anchors and the prose-versus-code check are recorded as layers 11–13.

### 10.2 Reproduced computations

The supplement was unpacked fresh and every script was run again from the fresh unpack, without use of the author's logs:

(a) `defect_check.py`: 0 violations on 2080 and on three times 29016 (flag, line) triples of the stored classes of PG(3, 3) (x = 5) and PG(3, 5) (x = 10, 12, 13); (b) `elation_identity_check.py`: 0 violations on 520 and three times 4836 flags, in exact rational arithmetic; (c) `pencil_sum_check.py`: 0 violations on the same 520 and three times 4836 flags; (d) `sympy_elation.py`: with eq1 and eq2 the two decomposition equations of the proof of Theorem 4.1 (left side minus right side, for Σ_{R ∉ H} k_R² and for Σ_{π: C ∉ π} t_π²), E = q(q + 1)(eq1 + eq2), Φ the left side of Theorem 4.1 and Dk, Dt the two defect sums of W = Dk + Dt, the script tests both signs of E(q − 1) = ±(qΦ − (q² − 1)(Dk + Dt)); the sign form E(q − 1) − (qΦ − (q² − 1)(Dk + Dt)) = 0, which is the identity of Theorem 4.1, holds identically (simplifies to 0) and the other is nonzero;

(e) the basic and coupled local tests were re-run for every individual test for which Table 2 prints a count, including the coupled q = 243, $p^{f}$ = 81 runs for types (2, 2) and (3, 1), and also the runs of the checks of Section 7 (q ∈ {5, 7, 11, 13} with f = h = 1, both tests; type (4) with f = h for q = 121 and q = 125), which `run_tables.sh` writes to `lt3_prime.log`, `lt4_q121.log`, `lt4_q125.log` and the `lc*`/`lt*` logs; (f) `mktables.py` rebuilt Table 2 and the survivor lists from the fresh logs and Table 1 from its enumeration `u4_values` over the proper prime powers q = $p^{h}$ ≤ 1400 with p ≥ 5 (the five non-empty rows q ∈ {121, 125, 169, 625, 841} and the nine empty ones), and passed every closure, admissibility, Bruen–Drudge, subset and monotonicity assertion; the rebuilt `tab_counts.tex`, `tab_lists.tex`, `tab_lists31.tex`, `tab_q9.tex`, `tab_u4.tex` are byte-identical to the shipped files, from which Tables 1 and 2 and the lists printed here are taken; (g) `pattern22.py` confirms that the ten closed-form survivors are the whole list for q = 81 and q = 243 and a subset (with eight further survivors) for q = 27; (h) the two CP-SAT trial runs at q = 9 (type (3, 1), x = 41, UNKNOWN after 302 s; x = 36, UNKNOWN after 182 s) again returned UNKNOWN at their limits and are labelled trials (the shipped logs recorded 306 s and 181 s for the same runs). The authoritative logs are the fresh ones in `checks/repro/`; the shipped `lt3_q25.log` and `lt3_q49.log` contain superseded rows not used by `mktables.py`, and the differences are recorded in `checks/REPRO_NOTES.md`. This is a fresh execution of the same scripts, not an independent re-implementation of their predicates; the stored-class identity checks and the symbolic elimination are independent checks of the identities, not of the survivor lists; the two q = 9 orbit-model runs are inconclusive trials of a different model (UNKNOWN), not validations of the local test.

### 10.3 Labels

| item | label |
|---|---|
| Theorem 1.1(a) | prose, cited from [B-coll, Remark 4.4] |
| Theorem 1.1 (2, 1, 1) | prose, cited from [B-coll, Theorem 4.1] |
| Theorem 1.1 (2, 2) | prose, using Lean Lemma 5.1/6.1 arithmetic cores and the Lean congruence lemmas; for p = 3 Lemma 5.1 is prose, and the q = 3, h′ = q case of Lemma 6.1 is prose |
| Theorem 1.1(b), Table 1 | prose + reproduced computation |
| Corollary 1.2 | prose; the parabolic and Sylow consequences use the prior elation exclusion [B-coll, Theorem 4.1] alone (every such radical contains a full elation group), the type (2, 2) exclusion is the separate new assertion |
| Proposition 2.1 | prose, cited from [B-coll, Proposition 2.2] |
| Lemma 2.2 | Lean (finite-sum step); global sums prose from [B-coll, Lemma 2.1] |
| Lemma 2.3 | Lean |
| Definition 3.1 | prose |
| Proposition 3.2 | Lean (finite-sum algebra, incidence sums as hypotheses) |
| Proposition 3.4 | Lean (finite-sum algebra, pencil identity and incidence sums as hypotheses) |
| Theorem 4.1 | Lean (polynomial elimination from the two decomposition hypotheses) |
| Remark 3.3, Remark 4.2 | reproduced computation (checks only; the flag inequality and the negativity range are prose) |
| Lemma 5.1 | Lean over a field with 2, 3 invertible and N⁴ = 0; the p = 3, N³ = 0 case is prose |
| Definition 5.2 | prose |
| Theorem 5.3(a) | Lean congruence arithmetic |
| Theorem 5.3(b), Theorem 5.4, Remark 5.6 | prose |
| Theorem 5.3(c), (d) | consequences of Proposition 3.2 and Lemma 2.3 using the orbit interpretation in (b) (prose) |
| Corollary 5.5(a), (d) arithmetic | Lean; (b), (c) prose; for p = 3 the invariant-subspace input of Lemma 5.1 in the proof is prose |
| Lemma 6.1 | Lean (two arithmetic cores, q ≥ 5); incidence inputs prose; q = 3, h′ = q prose |
| Remark 6.2 | prose |
| Computational results 7.1, 7.2, Remark 7.3, Computational result 8.1 | reproduced computation (the type (2, 2) counts are solver-decided) |
| Section 8 CP-SAT orbit runs | trial |

## 11. Prior art

A prior-art gate was signed before any Lean file for this paper was written — the claim sheet was frozen at 16:27 UTC on 21 December 2026, the searches ran 16:27–16:30 UTC and formalisation started at 16:41 UTC — against a frozen claim sheet of 23 rows (deposit `GATE.md`, `SCOUT.md`). That window is the execution of the gate queries: the full-text keyword counts of the survey and the OpenAlex title/abstract landscape of 68 works are carried over from the scouts of 20 December 2026 and 17 December 2026 (recorded in `SCOUT.md`), and the [B-coll] cross-references were read from the numbered statements of the repository revision at commit 1b824b4. Sources searched: arXiv (`all:"Cameron-Liebler"`, 33 records; Ihringer's survey arXiv:2411.16288v2 full text), OpenAlex (landscape of 68 works plus keyword queries for collineation, stabilizer, automorphism, unipotent, elation, homology, order p, p-adic), the [B-coll] revision (repository commit 1b824b4; every cross-reference checked against its numbered statements), the companion [B-aff] and [B9] papers, GitHub repository search, Mathlib at the pinned toolchain (0 files matching Cameron–Liebler), and earlier scouts of the same series.

Three rows are `EXISTS-FULL`: the (2, 1, 1) case of Theorem 1.1 is [B-coll, Theorem 4.1] (every odd q); the (3, 1) case for every odd prime power q ≥ 5 is [B-coll, Remark 4.4]; and Proposition 2.1 is [B-coll, Proposition 2.2]. Consequently the parabolic and Sylow conclusions of Corollary 1.2 are immediate deductions from the prior elation exclusion [B-coll, Theorem 4.1] alone (every such unipotent radical contains a full group of elations); the type (2, 2) exclusion in Corollary 1.2 is its separate new assertion. Ten rows are `EXISTS-PARTIAL`, grouped as: the q-prime form of Theorem 1.1(b) [B-coll, Theorem 4.5], the moments and homogeneous equation of [B-coll, Lemma 2.1 and Lemma 3.2], the fixed-pencils lemma [B-coll, Lemma 3.5] (stated there for q prime; extended here to odd prime powers with the same proof), the affine congruence shadow of [B-aff], the q = 9 full-group exclusions of [B-coll, §7.2], and the elementary spreads and linear algebra of Lemmas 2.3 and 5.1. The remaining ten rows are `NONE-FOUND`, grouped as: type (2, 2) for q = $p^{h}$; the prime-power type-(4) arithmetic; the type (2, 2) clause of Corollary 1.2; the defect identities; the p-adic theorem and congruences; the local test and its tables; and the q = 9 computations. Coverage limits: zbMATH and MathSciNet were not queryable from the compute host; OpenAlex was used (it indexes the author's Zenodo deposits) and arXiv was searched for manuscripts deposited there; neither is a complete substitute for the two review databases; GitHub code search required authentication, so repository search was used; construction papers were read through the survey and abstracts, not full texts. The values of x in Table 1 are those left open by Theorem 1.1(b) (not excluded by that theorem); whether a class with the prescribed root-group stabiliser exists is undecided in this paper, and no literature-wide existence statement is claimed.

To our knowledge the defect identities, the p-adic homogeneity theorem, the local test and the order-3 computations are new; no priority is claimed over [B-coll], [B-aff], [GM14], [Pe91] or the constructions.

## 12. Acknowledgements and use of AI

A large-language-model AI assistant was used to write the Lean proofs and the Python
checking scripts, to run the prior-art searches, the numerical checks and the verification
battery, and to draft this paper. The research idea, the choice of problem and the
direction of the work were the author's, and the assistant worked under the author's
direction throughout. The author reviewed the paper, checked each numbered statement
against its informal counterpart by hand, and takes responsibility for all content. Every
formalised statement is checked by the Lean kernel; where a numbered result has no Lean
formalisation, the paper says so in its verification section.

## References

- J. Bald, *Collineations of affine Cameron–Liebler line classes, with a Lean 4 arithmetic core*, Zenodo, 2026. [B-aff]
- J. Bald, *Collineations of Cameron–Liebler line classes of PG(3, q)*, 2026; public repository `jpbald93/collineations-cameron-liebler-line-classes-pg3q`, commit 1b824b4. [B-coll]
- J. Bald, *Affine two-intersection sets and the q = 9 Cameron–Liebler classes in PG(n, 9), n ≥ 4*, Zenodo, 2026, doi:10.5281/zenodo.25171313. [B9]
- A. A. Bruen, K. Drudge, *The construction of Cameron–Liebler line classes in PG(3, q)*, Finite Fields Appl. 5 (1999) 35–45.
- P. J. Cameron, R. A. Liebler, *Tactical decompositions and orbits of projective groups*, Linear Algebra Appl. 46 (1982) 91–102.
- A. Cossidente, F. Pavese, *Cameron–Liebler line classes of PG(3, q) admitting PGL(2, q)*, J. Combin. Theory Ser. A (2019); arXiv:1807.09118.
- J. De Beule, J. Demeyer, K. Metsch, M. Rodgers, *A new family of tight sets in Q⁺(5, q)*, Des. Codes Cryptogr. 78 (2016) 655–678.
- T. Feng, K. Momihara, Q. Xiang, *Cameron–Liebler line classes with parameter x = (q² − 1)/2*, J. Combin. Theory Ser. A 133 (2015) 307–338.
- T. Feng, K. Momihara, M. Rodgers, Q. Xiang, H. Zou, *Cameron–Liebler line classes with parameter x = (q + 1)²/3*, Adv. Math. 385 (2021).
- A. L. Gavrilyuk, I. Matkin, *Cameron–Liebler line classes in PG(3, 5)*, J. Combin. Des. 26 (2018); arXiv:1803.10442.
- A. L. Gavrilyuk, K. Metsch, *A modular equality for Cameron–Liebler line classes*, J. Combin. Theory Ser. A 127 (2014) 224–242.
- F. Ihringer, *A Survey of Cameron–Liebler Sets and Low Degree Boolean Functions in Grassmann Graphs*, arXiv:2411.16288.
- K. Metsch, *The non-existence of Cameron–Liebler line classes with parameter 2 < x ≤ q*, Bull. Lond. Math. Soc. 42 (2010) 991–996.
- T. Penttila, *Cameron–Liebler line classes in PG(3, q)*, Geom. Dedicata 37 (1991) 245–252.
