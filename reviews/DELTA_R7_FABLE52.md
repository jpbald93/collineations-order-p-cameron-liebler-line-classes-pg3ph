**Verdict: minor revision** — the r7 changes resolve the r6 findings I could check against the text, but the new CP-SAT wording introduces one false statement, and two small wording issues remain.

**F1 (moderate, new in r7) — Section 1.4 and Table 2 caption.** The new sentences say every submitted CP-SAT model returned INFEASIBLE, which contradicts the paper's own type (2, 2) survivor counts.
- Section 1.4 reads "in the fresh runs no call did, so every submitted model was decided INFEASIBLE"; the caption reads "every submitted model returned INFEASIBLE".
- Table 2 reports non-zero type (2, 2) survivors: 21 / 17 at q = 9, 20 / 18 at q = 27, 10 / 10 at q = 81, 10 at q = 243, and others. Section 7 defines a survivor as a parameter for which the test can be satisfied, so each of these had a feasible model.
- "No UNKNOWN" implies only that every submitted model was decided, not that it was infeasible.
- Suggested fix: "every submitted model was decided (FEASIBLE for the survivors, INFEASIBLE for the rejected parameters); no call returned UNKNOWN".
- The Section 7 text and the `test_22c` bullet ("rejection is an INFEASIBLE verdict on the submitted model … none did") are correct as they stand.

**F2 (minor, residual) — Section 10.2(f).** The sentence "`mktables.py` rebuilt Tables 1 and 2 and the survivor lists from the fresh logs" still attributes Table 1 to the logs. The title block, Section 1.4 and Data and code now say Table 1 comes from the `u4_values` enumeration, not from a log. Reword to "rebuilt Table 2 and the survivor lists from the fresh logs and Table 1 from the enumeration `u4_values`".

**F3 (minor, new in r7) — Section 11.** The stated search window (16:27–16:30 UTC, three minutes) sits awkwardly beside the listed coverage: full text of the survey, 33 arXiv records, 68 OpenAlex works plus keyword queries, and "every cross-reference checked against its numbered statements". Say whether the window is query execution only, with the reading and cross-reference checking done in earlier scouts or afterwards. As written, the timestamps invite doubt about the gate rather than supporting it.

Checked and found resolved:
- **Abstract:** the elation-group wording is now "a full group of elations E(C, H) of order q".
- **Section 6, type (4):** I re-derived the whole elimination and it is correct. That covers y = (x − u)/q, A + B = q(u − y), the u = 0 case, the u = q case with w = q − y, |D| ≤ w and 2 ≤ w ≤ q. I also spot-checked it against Table 1 at q = 121 and against the q = 5 and q = 13 values in the Checks paragraph.
- **Section 7 bullets:** the spreads bullet (δ and ρ_i, no W), the coupled (3, 1) bullet (threshold, bounds, `fix`/`orb`) and the coupled (4) bullet are internally consistent and follow from the cited results.
- **Section 10.1:** the counts add up (25 + 2 = 27, 20 + 7 = 27) and the witness sums 60 and 480 are correct for q = 3, x = 5.
- **Section 10.2(d):** the definitions of eq1, eq2, E, Φ, Dk and Dt make the sign form equivalent to Theorem 4.1.
- **Section 10.3 and Table 2 caption:** the Theorem 5.3(a) row is plain, the p = 3 caveat is on the Corollary 5.5 row, and the caption says "(used for actual classes)".
- **Provenance:** the title block, Section 1.4 and Data and code agree on where Tables 1 and 2 come from.
- **Remark 7.3 and list counts:** the closed forms reproduce the listed values for q = 27, 81 and 243, and the q = 9 list lengths match Table 2.