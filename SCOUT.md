# SCOUT — PaperOrderPColl

*Defect identities and collineations of order p of Cameron–Liebler line classes of PG(3, p^h)*
(Joshua Bald, Draft v0.2, 21 December 2026, 14 pp)

Scout run: **2026-12-21, 16:27–16:30Z**, by Genspark, for the AFM prior-art gate (Stage 0). Claim sheet
transcribed from `draft.txt` (1045 lines) and `paper/orderp.tex` (636 lines) at 16:27Z before any query was
read. This is a **pre-formalisation** scout: the draft ships no Lean file and this task had written none when
the sheet froze.

## §0 Dated log

| # | time (UTC) | source | query / action | result |
|---|---|---|---|---|
| 1 | 16:25 | package | unpack `order-p-collineations-v0.2.zip` (54 files: paper/ 7, supplement/ 47); hashed all 54 (`records/shipped_unpack_hashes.txt`), draft pdf `ae24acb4…`, tex `39458bf8…` | 24 claim rows C1–C24 catalogued |
| 2 | 16:26 | arXiv API | `all:"Cameron-Liebler"`, submittedDate desc, 100 | 33 records, newest 2608.11993 (Pauli group, false hit); full title list read: no paper on collineations of CL line classes, no p-adic defect identities |
| 3 | 16:27 | arXiv | Ihringer survey 2411.16288v2 (v2 2024-11-25; §0 of PaperCLPG3Q/SCOUT.md logged the full-text keyword counts: `unipotent` 0, `collineation` 1 = reference title) | no collineation-restriction or p-adic theorem |
| 4 | 16:28 | OpenAlex | `search=` Cameron-Liebler collineation (79), stabilizer (82), automorphism PG(3,q) (75), unipotent (10), elation (6), homology (93), line class order p (340), p-adic (9); title/abstract landscape (68 works) from the 2026-12-20 scout | only construction/non-existence papers, the author's own 2026 records ([B-aff] 25464395, [B7a] 24810796, [B-sym] 24850931, [B9] 25171313, Singer 24961495), surveys; no order-p collineation theorem |
| 5 | 16:28 | published [B-coll] | `work/publish/clpg3q-repo` @ `1b824b4`: PAPER.md numbered-list read; every draft cross-reference to [B-coll] resolved (Thm 1.1, Lem 2.1, Prop 2.2, Rem 2.3, Def 3.1, Lem 3.2, Prop 3.3, Lem 3.5, Thm 4.1, Thm 4.2, Thm 4.3, Rem 4.4, Thm 4.5, §2, §8) | **B-coll Rem 4.4 already states (3,1) for every odd prime power q≥5**; B-coll Thm 4.1 holds for every odd q → rows C1, C3, C6 are EXISTS-FULL |
| 6 | 16:29 | local companion papers | `AFM/PaperACLcoll/PAPER.md` v12 ([B-aff]), `AFM/PaperAG39B` ([B9]) | [B-aff] affine congruence p \| x is the n_H = 0 shadow of Cor 5.5(a); [B9] leaves x∈{36,37} open |
| 7 | 16:29 | GitHub | repo search `cameron-liebler` → 10 repos (9 author's + DanPalmarin GAP enumeration); code search API 401 | no Lean CL development outside the author's repos |
| 8 | 16:29 | Mathlib @ Lean v4.25.0 | `grep -rilE "cameron.?liebler"`, `liebler` in `~/paperN/.lake/packages/mathlib/Mathlib` | 0 files |
| 9 | 16:30 | web search / earlier scouts | `AFM/PaperCLPG3Q/SCOUT.md` (2026-12-20, 44 rows, arXiv+OpenAlex+web) and `AFM/PaperACLcoll/SCOUT.md` (2026-12-17) reused where they apply | no CL collineation restriction in print; no p-adic potential congruence found |

## §1 Verdict table

See `GATE.md` — one row per claim (C1–C24), same verdicts. Summary: **3 `EXISTS-FULL`** (C1 Thm 1.1
(2,1,1) = [B-coll Thm 4.1]; C3 Thm 1.1 (3,1) prime powers = [B-coll Rem 4.4]; C6 Prop 2.1 = [B-coll
Prop 2.2]), **10 `EXISTS-PARTIAL`** (C4, C7, C8, C9, C11, C12, C14, C15, C16, C20), **7 `NONE-FOUND`**
(C2, C5, C10, C13, C17, C18, C19, C21, C22 — nine counting the computation rows), and two audited
attribution rows (C23, C24). Decision **REFRAME**.

## §2 Competitor sources read in detail

- **[B-coll]** — *Collineations of Cameron–Liebler line classes of PG(3, q)*, public repo
  `jpbald93/collineations-cameron-liebler-line-classes-pg3q` @ `1b824b4` (r9, 2026-12-21). Read: PAPER.md
  §1.1–§1.3 and the numbered statements §2–§9. Relevant: Lem 2.1 (w_P), Prop 2.2 (potentials, pencil identity),
  Rem 2.3 (mod q+1), Def 3.1 (homogeneous), Lem 3.2 (homogeneous equation), Prop 3.3 (flag inequality),
  Lem 3.5 (fixed pencils, **stated for q odd prime**), Thm 4.1 (elation group, **q odd any**), Thm 4.2 ((2,2),
  q prime), Thm 4.3 ((3,1), q prime), Rem 4.4 (**any odd prime power q ≥ 5, U = {I+aN+a²/2 N²}**),
  Thm 4.5 ((4), q prime), §7.2 (q=9: order-3 E(C,H) and U excluded).
- **Ihringer survey** arXiv:2411.16288v2: state of the art on existence/non-existence, prescribed stabilisers
  of constructions; no collineation restriction.
- **[GM14]** Gavrilyuk–Metsch modular equality; **[GM18]** Gavrilyuk–Matkin PG(3,5) classification
  (arXiv:1803.10442); pattern identity in [GMP18] (Gavrilyuk–Matkin–Penttila, DCC 86 (2018)); [Pe91]
  flag formula; [Me10] Metsch 2 < x ≤ q; [BD99] Bruen–Drudge; [CP19], [FMX15], [DDMR16], [FMRXZ21]
  constructions. None restricts collineations of order p for q = p^h.
- **[B-aff]** (`AFM/PaperACLcoll` v12, Zenodo 25464395): affine CL classes; elation congruence p| x with
  n_H = 0; paper explicitly cites it in §1 (draft reference [B-aff]).
- **[B9]** (Zenodo 25171313): q=9 reduction; x∈{36,37} open.
- **[B-sym]** (Zenodo 24850931): two-intersection point-set analogue; different object.

## §3 Published mathematics (not formalisation)

No published paper states defect identities for CL line classes, a p-adic homogeneity theorem, an order-p
collineation theorem for q = p^h, or a local test. The closest published statements are the classical
second-moment/variance bound (Lemma 2.3), the standard linear algebra of exp(aN) (Lemma 5.1), and the
author's own [B-coll] results listed above.

## §4 Gaps of this search

- zbMATH Open / MathSciNet not queryable; OpenAlex + arXiv used (covers the journals, indexes Zenodo).
- GitHub code search unauthenticated (401); repository search used.
- Survey full-text counts carried over from the 2026-12-20 scout on the same v2.
- Construction papers read via survey/abstracts, not full texts.

## §5 What the paper may claim and what it may not

May claim as new: type (2,2) for q = p^h (Thm 1.1), the prime-power gcd argument and Table 1 for type (4),
Corollary 1.2, Props 3.2 and 3.4, Thm 4.1, the p-adic Thms 5.3/5.4 and Cor 5.5, the local test, the §8
computations — subject to the reproduced-computation labels. May not claim: (2,1,1) (=[B-coll Thm 4.1]),
(3,1) for any odd prime power (=[B-coll Rem 4.4]), Proposition 2.1 (=[B-coll Prop 2.2]), the q-prime form of
Thm 1.1/Thm 4.5 or Table 1 prime rows (=[B-coll]), the flag formula or modular congruence. Fix the draft's
Thm 1.1 attribution to cite [B-coll, Rem 4.4] for (3,1) and [B-coll, Thm 4.1] for (2,1,1).
