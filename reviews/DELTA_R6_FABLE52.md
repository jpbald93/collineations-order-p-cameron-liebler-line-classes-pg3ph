**Verdict: minor revision** — the r6 changes address F1–F5 and F7–F15 in substance, but the newly printed type (4) elimination (F6) has a variable slip, and three small description issues remain or are new.

**F1 (minor, new) — Section 6, proof of Theorem 1.1, type (4).** The printed elimination defines y inconsistently.
- The text says "so x = qy and (u − y)² + D² = 2u + 2qy". That relation holds with y = (x − u)/q, as in Lemma 6.1, i.e. x = u + qy.
- For u = 0 the two definitions agree, so that branch is fine.
- For u = q they do not. With x = qy literally, the homogeneous-pencil relations give (q + 1 − y)² + D² = 2qy, not (q − y)² + D² = 2q + 2qy.
- With x = qy literally, "put w = q − y, so x = q(q + 1 − w)" would give x = q(q − w).
- The final relation (q + w)² + D² = q(3q + 2), the formula x = q(q + 1 − w), the bound |D| ≤ w and Table 1 are all correct under y = (x − u)/q. I checked the 28 printed Table 1 values and the q = 5 and q = 13 values; I did not re-enumerate for completeness beyond q = 121, 25 and 49.
- Fix: write "x = u + qy" (so x = q(y + 1) when u = q). The step "D² = y(2q − y) ≤ y² gives y ≥ q" also needs "or y = 0", since the conclusion x ∈ {0, q²} includes it.

**F2 (minor, remains from F14) — Section 7, "Spreads (`localtest2.py`)" bullet.** The W → δ rename was applied only in the `coupled.py` bullet. The spreads bullet still writes "W = E/((q + 1)p^{2f})", "W ≥ r₁(m − r₁) + r₂(m − r₂)" and "W ≡ (m − 1)(S₁ + S₂)". This collides with W, the total elation defect of Theorems 4.1 and 5.4, and with the r₁, r₂ of Theorem 5.4. Rename it here too.

**F3 (minor, new) — Section 7, "Coupled type (4)" bullet.** The sentence "F_K = … = p^{2f} times the sum of the Δ_k over the pencil" contradicts Proposition 3.4, where F_K is exactly Σ_M Δ_k(M), with no factor.
- The rest of the bullet is consistent with the unnormalised reading: Δ_k(ℓ)/p^{2f} ∈ Vℓ, and r = (F_K − Δ_k(ℓ))/p^f is the sum of Δ_k over orbit representatives, bounded by e_max.
- Delete "p^{2f} times", or say exactly which quantity is normalised.
- The closing list of sources should also name Proposition 3.2, since e_o = Δ_k + Δ_t on each line is used.
- I could not compare this against `coupled2.py` itself; the comment is about the internal consistency of the prose.

**F4 (minor, new) — Section 10.1.** The battery counts do not say where the two unprobed helpers sit. "Of the 27 statements … certified for 20 and … unresolved for 7" already sums to 27, yet `int_mul_pred_nonneg` and `smul_end_chain` are then described as "not probed". Either they are among the 20 (say "trivially satisfiable, counted among the 20") or the split is 18/7/2. State which.

**F5 (minor, new) — Title block and Section 11.** The title block dates the final version 2026-12-21. Section 11 dates the prior-art searches to the same day, while saying the gate was signed before any Lean file was written. If the 21 December date is a refresh of an earlier gate search, say so; otherwise give the original gate date.

Checked and found resolved: F1 (Section 8 wording), F2 (five Table 1 rows in Section 9 item 4), F3 (abstract and Section 11 attributions), F4 and F5 (CP-SAT scope; predicate detail, apart from the two wording points above), F7, F8, F9, F10, F11, F12, F13, F15. I also recomputed the following and found no discrepancy:
- the survivor-list counts and closure under x ↦ q² + 1 − x;
- the Remark 7.3 closed forms for q = 27, 81 and 243;
- Theorem 4.1, by hand on two flags of a point-star (x = 1) class;
- the Section 10.1 instances (60 and 480 for x = 5 in PG(3, 3); q = 5, x = 13, u = 3, s = 3, n = 28);
- the 2494 line orbits in Section 8.