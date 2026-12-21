---
paper: PaperOrderPColl
gate_version: 1
claims_frozen_at: 2026-12-21T16:27:00Z
prior_art_started_at: 2026-12-21T16:27:00Z
prior_art_finished_at: 2026-12-21T16:30:00Z
formalization_started_at: 2026-12-21T16:41:00Z
decision: REFRAME
---

# GATE — Defect identities and collineations of order p of Cameron–Liebler line classes of PG(3, p^h)

**Timing disclosure.** This is a **pre-formalisation** gate for everything this task writes (Lean module, fresh
checks, revised paper). The shipped draft (Draft v0.2, 21 December 2026, 14 pp; `paper/orderp.tex`, sha256
`39458bf8…`) is the author's own text and predates the gate. The claim sheet below was transcribed from
`draft.txt` and `orderp.tex` at `claims_frozen_at` before any query was read; no Lean file for this paper
existed in the workspace before that timestamp and `formalization_started_at` is `null` at freeze time.

**Scope.** One row per numbered statement and per computational record, as the paper states them (with
hypotheses), plus the Lean declaration name planned for the finite-sum/arithmetic core.

## Claim sheet (frozen at `claims_frozen_at`)

| id | claim (hypotheses as the statement has them) | lean name (planned) | relies on |
|----|----------------------------------------------|---------------------|-----------|
| C1 | **Thm 1.1 (2,1,1).** q = p^h odd, U = {exp(aN): a ∈ GF(q)} of order q (type (2,1,1), an elation group E(C,H)) stabilises a non-trivial CL line class L ⇒ contradiction (no such L) | — (cited: [B-coll, Thm 4.1]) | C6 |
| C2 | **Thm 1.1 (2,2).** as above, τ = (2,2), L non-trivial ⇒ contradiction | `type22_full` (prose arithmetic core) | C13, C16 |
| C3 | **Thm 1.1 (3,1).** as above, τ = (3,1), q ≥ 5, L non-trivial ⇒ x = (q²+1)/2 | — (cited: [B-coll, Rem 4.4]) | C16 |
| C4 | **Thm 1.1 (4).** as above, τ = (4), p ≥ 5, L non-trivial ⇒ q ≡ 1 (mod 4) and x or q²+1−x = q(q+1−w), 2 ≤ w ≤ q, q(3q+2)−(q+w)² = D², \|D\| ≤ w | `type4_values` (number-theory part) | C13, C16 |
| C5 | **Cor 1.2.** q odd: stabiliser of non-trivial L in PGL(4,q) contains no full group of elations, no root group of order q of type (2,2), no unipotent radical of a proper parabolic, no Sylow p-subgroup | — (group-theory corollary, prose) | C1–C4 |
| C6 | **Prop 2.1 (a)–(e).** potentials k_P = (s_P−a)/(q+1), t_π = (n_π−b)/(q+1) integers; p(P,π)=k_P+t_π; line/plane/point sums; second moments on flags; pencil identity (q+1)(Σ_{π⊃ℓ}t_π²+Σ_{P∈ℓ}k_P²) = a(a+q)+b(b+q)+q(q+1)²χ(ℓ) | — (cited: [B-coll, Prop 2.2]) | [B-coll] |
| C7 | **Lemma 2.2.** Σ_P(s_P−x)² = Σ_π(n_π−x)² = q(q+1)x(N₀−x); Σ(s_P−x)=Σ(n_π−x)=q(q+1)x; Σ_P k_P² = (qx(N₀−x)+2qbx+(q²+1)b²)/(q+1); Σ_π t_π² = (qx(N₀−x)+2qax+(q²+1)a²)/(q+1) | `moment_k`, `moment_t` (finite-sum algebra) | C6 |
| C8 | **Lemma 2.3.** integers v₁..v_m sum S, r = S mod m least residue ⇒ δ = mΣv_i²−S² ≥ r(m−r), equality iff values differ by ≤1; δ ≡ (m−1)S (mod 2); δ=0 if m=1; δ even if m odd | `spread_ge`, `spread_parity`, `spread_eq_zero` | — |
| C9 | **Prop 3.2.** flag (P,π), line M with P∈M⊂π, Δ_k(M)=δ((k_R)_{R∈M\{P}}), Δ_t(M)=δ((t_σ)_{σ⊃M,σ≠π}): if M∉L, (s−x)²+(n−x)²+(q+1)(Δ_k+Δ_t)=q²x; if M∈L, (s−x−q)²+(n−x−q)²+(q+1)(Δ_k+Δ_t)=q²(q²+1−x) | `pencil_defect_identity` (finite-sum algebra) | C6 |
| C10 | **Prop 3.4.** flag (P,π), k=k_P, t=t_π, u=p(P,π), B=b−k+qt, B′=a−t+qk: Σ_M Δ_k(M) = qn(n+q)−qu²−(q+1−u)B²−u(B+q)²; Σ_M Δ_t(M) = qs(s+q)−qu²−(q+1−u)B′²−u(B′+q)² | `pencil_sum_k`, `pencil_sum_t` (finite-sum algebra) | C6, C9 |
| C11 | **Thm 4.1.** flag (C,H), d=p(C,H), one-sided defects over the q² lines through C not in H and q² lines of H not through C: (q−1)(s_C−n_H)²+(q+1)((q−1)d−q²+x)²−q²(2x²−2(q²+1)x+q²(q+1)) = ((q²−1)/q)W; equivalently W = 2q/(q+1)·(q(q+1)d(d−q)−2(q+1)d(n_H−x)+2n_H(n_H−x)+qx(q²−x)) | `elation_defect_identity` (finite-sum algebra) | C6, C7 |
| C12 | **Lemma 5.1.** N nilpotent 4×4 over GF(q), a ≠ 0, exp(aN)=I+aN+a²/2 N²+a³/6 N³ ⇒ subspaces invariant under exp(aN) are exactly N-invariant; U_A acts semiregularly off N-invariant subspaces | `invariant_subspaces_exp` | — |
| C13 | **Thm 5.3 (a)–(d).** U of order p^f stabilises L, M p^f-homogeneous for (P,π), m=q/p^f: (a) k_P≡b, t_π≡a, s≡n≡u≡x (mod p^f); (b) Δ_k=p^{2f}δ_k, Δ_t=p^{2f}δ_t for spreads of m integers with sums (b+qc−k_P)/p^f, (a+qc−t_π)/p^f; (c) c=0: (s−x)²+(n−x)²+(q+1)p^{2f}(δ_k+δ_t)=q²x, c=1: (s−x−q)²+(n−x−q)²+(q+1)p^{2f}(δ_k+δ_t)=q²(q²+1−x); (d) δ_k ≥ r_k(m−r_k), δ_t ≥ r_t(m−r_t), both even; m=1 ⇒ vanish | `padic_defect_identity`, `padic_congruence` | C8, C9 |
| C14 | **Thm 5.4.** U ≤ E(C,H) order p^f, m=q/p^f, d=p(C,H): s_C≡n_H≡d≡x (mod p^f), W=p^{2f}W′, W′≥q²(r₁(m−r₁)+r₂(m−r₂)), W′ even, r₁,r₂ residues of (n_H−d)/p^f, (x−n_H)/p^f mod m; m=1 ⇒ W=0 | `elation_padic` | C8, C11 |
| C15 | **Cor 5.5 (a)–(d).** root group U_A order p^f: (a) τ=(2,1,1): s_C≡n_H≡p(C,H)≡x (mod p^f); affine (n_H=0) ⇒ p^f \| x; (b) τ=(2,2): s_u≡n_{Π_u}≡p(u,Π_u)≡x (mod p^f), Σ_{u∈ℓ₀}p(u,Π_u)=x+2qχ(ℓ₀); (c) τ=(3,1): s_{P₀}≡n_{π₀}≡p(P₀,π₀)≡x (mod p^f); (d) τ=(4): x≡s_{P₀}≡n_{π₀}≡p(P₀,π₀)≡χ(ℓ) (mod p^f); in particular x≡0 or 1 (mod p^f) | `regular_unipotent_congruence` (d, arithmetic) | C13, C14 |
| C16 | **Lemma 6.1.** q odd, U order q fixes flag (P,π), ≥ h′ of the pencil lines q-homogeneous, h′=q or (h′=q−1, q≥5) ⇒ x trivial, or x=(q²+1)/2, p(P,π)=(q+1)/2, {s_P,n_π}={(q+1)/2, q²+(q+1)/2}, some but not all homogeneous lines in L | `fixed_pencils` (number-theory core) | C6, C13 |
| C17 | **Comp. result 7.1 / Table 2.** survivor counts basic/coupled for q ∈ {9,25,27,49,81}, each type and f, and q=243, p^f=81 counts | — (reproduced computation) | C13–C15 |
| C18 | **Comp. result 7.2.** survivor lists type (2,2) m=3 (q=9,27,81,243) and type (3,1) m=3 (q=27,81,243) | — (reproduced computation) | C17 |
| C19 | **Rem 7.3.** for q=81,243 type (2,2) p^f=q/3 the ten coupled survivors equal the given closed forms in q and are closed under x ↦ q²+1−x; q=27 has ten plus eight | — (checked computation) | C17 |
| C20 | **Comp. result 8.1.** q=9, f=1 coupled survivors for elations, (2,2), (3,1); 36 and 37 survive every type; type (3,1) leaves 12 flag data for x=36, 16 for x=37 (6/8 up to duality) | — (reproduced computation) | C13–C15 |
| C21 | **Rem 3.3 / Rem 4.2 checks.** identities checked at every (P,π,M) on PG(3,3) x=5 (2080 triples) and PG(3,5) x=10,12,13 (29016 each); Thm 4.1 at every flag (520 + 3×4836); Prop 3.4 at every flag | — (reproduced computation) | C7, C9, C10, C11 |
| C22 | **Table 1 / Thm 1.1(b) values.** proper prime powers q = p^h ≤ 1400, p ≥ 5: allowed x only for q ∈ {121,125,169,625,841}, with the listed values; none for q ∈ {25,49,289,343,361,529,961,1331,1369} | `u4_values` (number-theory enumeration) | C4 |
| C23 | **Priority/novelty position.** Thm 1.1 for q=p^h, h≥2 new in type (2,2), gcd argument in type (4), Cor 1.2; local test and §8 new | — (claim about the literature) | all rows |

## Verdicts

Sources searched 2026-12-21, 16:27–16:30Z (evidence log `SCOUT.md`): arXiv API (`all:"Cameron-Liebler"`, 33
records, newest 2608.11993; full list titles read), Ihringer survey arXiv:2411.16288v2 (full text previously
keyword-searched 2026-12-20: `unipotent` 0, no collineation restriction), OpenAlex (`search=` for
Cameron-Liebler collineation 79, stabilizer 82, automorphism PG(3,q) 75, unipotent 10, elation 6, homology 93,
line class order p 340, p-adic 9; title/abstract landscape 68 works from the 2026-12-20 scout), the published
[B-coll] revision `github.com/jpbald93/collineations-cameron-liebler-line-classes-pg3q` @ `1b824b4`
(`PAPER.md` theorem list read in full; every cross-reference of the draft to [B-coll] checked against it),
the author's own [B-aff] (PaperACLcoll v12) and [B9] (PaperAG39B) paper texts, GitHub repository search
`cameron-liebler` (10 repos: 9 of the author's + one GAP enumeration program), Mathlib at the pinned
toolchain (`grep -ril cameron|liebler` → 0 files), general web search as in PaperCLPG3Q/SCOUT.md §0.

| id | verdict | locator | consequence |
|----|---------|---------|-------------|
| C1 | `EXISTS-FULL` | [B-coll] @ `1b824b4`, `PAPER.md` §4.1, **Theorem 4.1** (q odd, E(C,H) stabilises L ⇒ x trivial) | cite [B-coll, Thm 4.1]; no new claim |
| C2 | `NONE-FOUND` | OpenAlex queries above; [B-coll] Thm 4.2 covers q prime only; no p^h source | new; formalise arithmetic core |
| C3 | `EXISTS-FULL` | [B-coll] @ `1b824b4`, `PAPER.md` §4.3, **Remark 4.4** ("for any odd prime power q ≥ 5 … U = {I+aN+a²/2 N²} … a non-trivial class stabilised by U has x = (q²+1)/2") | cite [B-coll, Rem 4.4]; the draft currently re-proves it without the citation — fix in paper |
| C4 | `EXISTS-PARTIAL` | [B-coll] Thm 4.5 (q prime); gcd/sum-of-two-squares argument for prime powers new; [B-coll] = Thm 1.1 for q prime | cite and state prime-power extension as new |
| C5 | `NONE-FOUND` | none of the sources; standard PGL(4,q) parabolic-radical facts | new corollary |
| C6 | `EXISTS-FULL` | [B-coll] @ `1b824b4`, `PAPER.md` §2, **Proposition 2.2** (a)–(e) | cite; finite-sum core may be restated as instance |
| C7 | `EXISTS-PARTIAL` | moments restate [B-coll Lemma 2.1] / [Pe91] row-space; k²,t² consequence standard algebra | formalise as finite-sum algebra; no first-ness |
| C8 | `EXISTS-PARTIAL` | classical variance bound (Σ(v_i−mean)² minimised by balanced integers); parity identity elementary | formalise; cite as elementary |
| C9 | `EXISTS-PARTIAL` | homogeneous special case = [B-coll Lemma 3.2]; defect/(q+1) terms new | formalise, cite B-coll Lem 3.2 for the zero-defect case |
| C10 | `NONE-FOUND` | none of the sources | new; formalise |
| C11 | `EXISTS-PARTIAL` | zero-defect case = equation in proof of [B-coll Thm 4.1] (PAPER.md §4.1); defect form new | formalise; cite B-coll |
| C12 | `EXISTS-PARTIAL` | standard linear algebra (exp(aN) polynomial in N with invertible factor; truncated log) | formalise; no first-ness |
| C13 | `NONE-FOUND` | no p-adic orbit/defect theorem in arXiv/OpenAlex/survey/[B-coll]/[B-aff] | new; formalise |
| C14 | `EXISTS-PARTIAL` | [B-aff] affine elation congruence (n_H=0 ⇒ p \| x, `AFM/PaperACLcoll` PAPER.md Thm 4.x/Cor 4.2) is the affine shadow; projective p^f version new | formalise; cite [B-aff] |
| C15 | `EXISTS-PARTIAL` | (a) with n_H=0 is [B-aff]; f=h type (3,1) [B-coll Rem 4.4]; regular-unipotent modulus p^f new | formalise part (d); cite |
| C16 | `EXISTS-PARTIAL` | [B-coll] Lemma 3.5 states it for q odd prime; the draft extends to q = p^h with the same proof | cite [B-coll Lem 3.5]; claim only the prime-power extension |
| C17 | `NONE-FOUND` | author's computation (scripts in supplement); no prior art | reproduced computation; label so |
| C18 | `NONE-FOUND` | as C17 | reproduced computation |
| C19 | `NONE-FOUND` | as C17 | checked computation |
| C20 | `EXISTS-PARTIAL` | [B-coll] §7.2/§8 excludes order-3 E(C,H) and U at q=9; proper root group survivors new; [B9] open x∈{36,37} | cite [B-coll §7.2], [B9]; label computation |
| C21 | `NONE-FOUND` | checked identities are new records | reproduced computation |
| C22 | `NONE-FOUND` | prime q values are [B-coll Thm 1.1]; prime-power rows new | reproduced computation; cite prime rows |
| C23 | `NONE-FOUND` | audit of rows C1–C22; SCOUT.md §5 | novelty text may claim only the new points (C2, C4, C5, C8, C10, C11, C13, C14, C15, C16, C17–C22); must cite [B-coll] for C1, C3, C6 |

## Gaps of this search

- zbMATH Open / MathSciNet not queryable from this host (OpenAlex + arXiv cover the same journals; the 2026
  author records are indexed by OpenAlex).
- GitHub code search requires authentication (401); repository search + arXiv/OpenAlex used.
- Mathlib was grep'd for the object terms only; no CL development exists there (0 files).
- The survey 2411.16288v2 full text was keyword-searched on 2026-12-20 (same document, v2 unchanged since
  2024-11-25); its search hit counts are carried over from the PaperCLPG3Q scout.
- Reference lists of the four construction papers were read from the survey and OpenAlex metadata, not
  full texts (same as PaperCLPG3Q).

## Decision

**REFRAME.** Three rows are `EXISTS-FULL` — C1 (Thm 1.1 (2,1,1) = [B-coll, Thm 4.1]), C3 (Thm 1.1 (3,1) for
odd prime powers = [B-coll, Rem 4.4]) and C6 (Prop 2.1 = [B-coll, Prop 2.2]). The paper must cite the published
[B-coll] for all three and claim only what is new: type (2,2) for q = p^h, type (4) prime-power arithmetic and
Table 1, Corollary 1.2, the defect identities, the p-adic theorem/congruences, the local test and the §8
computations. No first-ness language. Formalisation of the finite-sum/arithmetic core may start now.
