# Layer 15 — claim by claim against the literature (from the gate)

The gate is `GATE.md` (decision `REFRAME`; claim sheet frozen 2026-12-21T16:27Z, searches 16:27–16:30Z,
formalisation started 16:41Z; 23 rows C1–C23; evidence log `SCOUT.md`, building on the scouts of 20 and
17 December for the survey/OpenAlex landscape). It is a pre-formalisation gate for everything this task
wrote; the shipped draft v0.2 is the author's own text and predates it. This layer carries the gate's
verdicts into every claim of the final text, in printed order. Verdict counts: 3 `EXISTS-FULL` (C1, C3,
C6), 10 `EXISTS-PARTIAL` (C4, C7, C8, C9, C11, C12, C14, C15, C16, C20), 10 `NONE-FOUND` (C2, C5, C10,
C13, C17, C18, C19, C21, C22, C23).

| statement / claim of the paper | gate id and verdict | what the paper may say, and says |
|---|---|---|
| Proposition 2.1(a)–(e) | C6 `EXISTS-FULL`: [B-coll, Proposition 2.2] at `1b824b4` | cited as facts from [B-coll]; §10.3 labels it cited prose; no novelty claim. |
| Theorem 1.1 (2, 1, 1) | C1 `EXISTS-FULL`: [B-coll, Theorem 4.1] (every odd q) | cited ([B-coll, Theorem 4.1]); the paper says the parabolic/Sylow consequences of Corollary 1.2 use this prior exclusion alone. |
| Theorem 1.1 (3, 1) for odd prime powers | C3 `EXISTS-FULL`: [B-coll, Remark 4.4] ("for any odd prime power q ≥ 5 … x = (q²+1)/2") | the paper cites [B-coll, Remark 4.4] in §1.5, §6 and §10.3; §11 lists the row as `EXISTS-FULL`. |
| Theorem 1.1 (2, 2) for q = p^h | C2 `NONE-FOUND`: [B-coll, Theorem 4.2] covers q prime only; no p^h source | claimed as new (one of the gate's allowed new points); §11 says so. |
| Theorem 1.1 (4) and Table 1 (prime powers) | C4 `EXISTS-PARTIAL`: [B-coll, Theorem 4.5] is the q-prime form; the gcd/sum-of-two-squares argument for prime powers new; prime q values [B-coll] | §1.2/§1.5 and §11 state the prime-q form is [B-coll] and claim the prime-power arithmetic (Table 1) as new; Table 1 caption cites [B-coll] for q prime. |
| Corollary 1.2 | C5 `NONE-FOUND` (standard PGL(4,q) parabolic-radical facts; the type (2,2) exclusion new) | §1.5/§10.3: parabolic and Sylow consequences are immediate from the prior elation exclusion; the type (2,2) exclusion is the separate new assertion. |
| Lemma 2.2 | C7 `EXISTS-PARTIAL`: moments restate [B-coll, Lemma 2.1] / [Pe91] row-space; the k², t² consequence is standard algebra | Lean finite-sum step labelled; §10.3 says "Lean (finite-sum step); global sums prose from [B-coll, Lemma 2.1]"; no first-ness. |
| Lemma 2.3 | C8 `EXISTS-PARTIAL`: classical variance bound and elementary parity | formalised; no first-ness claimed beyond "elementary spreads" in the ten `EXISTS-PARTIAL` group of §11. |
| Proposition 3.2 | C9 `EXISTS-PARTIAL`: homogeneous special case = [B-coll, Lemma 3.2]; the defect/(q+1) terms new | the paper cites [B-coll, Lemma 3.2] for the zero-defect case and claims the defect identity; §11's `NONE-FOUND` group includes "the defect identities". |
| Proposition 3.4 | C10 `NONE-FOUND` (none of the sources) | claimed as new (the defect identities / pencil-splitting identities are in the NONE-FOUND list of §11). |
| Theorem 4.1 | C11 `EXISTS-PARTIAL`: zero-defect case = the equation in the proof of [B-coll, Theorem 4.1]; defect form new | §4 says "when the defects vanish they reduce to … [B-coll, Theorem 4.1]"; §11 lists the defect identities as new. |
| Lemma 5.1 | C12 `EXISTS-PARTIAL`: standard linear algebra (exp(aN) polynomial in N with invertible factor; truncated log) | §11 lists "elementary spreads and linear algebra of Lemmas 2.3 and 5.1" among the `EXISTS-PARTIAL` items; no first-ness; Lean/characteristic-3 prose split labelled. |
| Theorem 5.3 | C13 `NONE-FOUND`: no p-adic orbit/defect theorem in arXiv/OpenAlex/survey/[B-coll]/[B-aff] | claimed as new (the p-adic theorem and congruences in the §11 NONE-FOUND list). |
| Theorem 5.4 | C14 `EXISTS-PARTIAL`: [B-aff] affine elation congruence (n_H = 0 ⇒ p \| x) is the affine shadow; projective p^f version new | §11 lists the affine congruence shadow of [B-aff] in the `EXISTS-PARTIAL` group; the paper cites [B-aff] in §1 (and its affine congruence sense) and claims the projective p^f version. |
| Corollary 5.5 | C15 `EXISTS-PARTIAL`: (a) with n_H = 0 is [B-aff]; f = h type (3,1) [B-coll, Remark 4.4]; regular-unipotent modulus p^f new | the paper's §11 says the p-adic theorem/congruences are new and the affine shadow is [B-aff]; §10.3 labels the Lean arithmetic parts; no first-ness for (a)/(d) beyond the not-found group. |
| Lemma 6.1 | C16 `EXISTS-PARTIAL`: [B-coll, Lemma 3.5] states it for q odd prime; the draft extends to q = p^h with the same proof | §6 says "This is [B-coll, Lemma 3.5], whose proof extends to odd prime powers q"; claims only the prime-power extension. |
| Computational results 7.1, 7.2, Remark 7.3 | C17, C18, C19 `NONE-FOUND`: author's computation; no prior art | reproduced computation, labelled so; §10.2 records the fresh re-run and the log comparison. |
| Computational result 8.1 and §8 | C20 `EXISTS-PARTIAL`: [B-coll, §7.2] excludes order-3 E(C,H) and U at q = 9; proper root group survivors new; [B9] leaves x ∈ {36,37} open | §8 cites [B-coll, §7.2] and [B9]; the order-3 survivor computation is in the NONE-FOUND list (the q = 9 computations); the CP-SAT runs are labelled trials. |
| Remarks 3.3, 4.2 checks | C21 `NONE-FOUND`: checked identities are new records | reproduced computation; the flag inequality and negativity range are prose from [B-coll], as labelled. |
| Table 1 / Theorem 1.1(b) values | C22 `NONE-FOUND`: prime q values are [B-coll, Theorem 1.1]; prime-power rows new | reproduced computation; prime rows cited, prime-power rows new (as stated in §11). |
| §11 "to our knowledge" and novelty position | C23 `NONE-FOUND` audit of C1–C22; `SCOUT.md` §5: novelty may claim only C2, C4, C5, C8, C10, C11, C13, C14, C15, C16, C17–C22; must cite [B-coll] for C1, C3, C6 | §11 states: "Three rows are `EXISTS-FULL`… Ten rows are `EXISTS-PARTIAL`… The remaining ten rows are `NONE-FOUND`… To our knowledge the defect identities, the p-adic homogeneity theorem, the local test and the order-3 computations are new; no priority is claimed over [B-coll], [B-aff], [GM14], [Pe91] or the constructions." Exact match with the gate's allowed wording. |

What the paper may claim (gate decision `REFRAME`): only what is new — type (2,2) for q = p^h, the type (4)
prime-power arithmetic and Table 1, Corollary 1.2, the defect identities, the p-adic theorem and
congruences, the local test and the §8 computations; with [B-coll, Theorem 4.1], [B-coll, Remark 4.4]
and [B-coll, Proposition 2.2] cited, never claimed; no first-ness language. The paper's §11 says exactly
this. Its abstract and §1.5 say "we claim no priority over these" for the [B-coll] inputs, and "new to our
knowledge" for the rest.

Searches actually run (recorded in `GATE.md`/`SCOUT.md`): arXiv API `all:"Cameron-Liebler"` (33
records, newest 2608.11993, titles read); Ihringer survey arXiv:2411.16288v2 (full-text keyword counts
from the 20 Dec scout: `unipotent` 0, no collineation restriction); OpenAlex queries (79 collineation, 82
stabilizer, 75 automorphism PG(3,q), 10 unipotent, 6 elation, 93 homology, 340 line class order p, 9
p-adic; title/abstract landscape 68 works); published [B-coll] at `1b824b4` (theorem list read; every
cross-reference checked); [B-aff] and [B9] texts; GitHub repository search `cameron-liebler` (10 repos,
9 the author's + one GAP enumeration); Mathlib at the pin (`grep -ril cameron|liebler` → 0 files);
general web search.

Coverage limits (repeated from the gate): zbMATH Open / MathSciNet were not queryable (OpenAlex + arXiv
used); GitHub code search required authentication (401) so repository search was used; Mathlib greped for
the object terms only; the survey's full-text keyword counts were carried over from 20 December (same
document, v2 unchanged since 2024-11-25); the reference lists of the four construction papers were read
from the survey and OpenAlex metadata, not full texts. The values of Table 1 are those left open by
Theorem 1.1(b), not an existence assertion.
