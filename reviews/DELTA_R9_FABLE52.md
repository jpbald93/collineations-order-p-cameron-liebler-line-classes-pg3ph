**Verdict: accept** — the three r9 changes resolve the r8 findings and I found no new error or regression in the revised text.

No remaining findings.

Checked:
- **Astra r8 F1 (witness status).** Section 1.4, the Table 2 caption and the Section 7 `test_22c` bullet now agree with each other and with the general Section 7 paragraph: a witness is status OPTIMAL or FEASIBLE, rejection is INFEASIBLE, and UNKNOWN raises (basic) or marks undecided (coupled), with none occurring.
- **Astra r8 F2 (spread-set rule).** The `test_22c` and `test_4c` bullets now state the `line_options` threshold rule (exact when cnt ≤ 7, or cnt·R ≤ 60 and R ≤ 12; bounds otherwise). This matches the coupled (3, 1) bullet and the "spreads" sentence of the Table 2 caption.
- **Fable 5.2 r8 F1 (optional, enumeration domain).** Section 10.2(f) now gives the `u4_values` domain as proper prime powers q = p^h ≤ 1400 with p ≥ 5, matching Theorem 1.1 and Table 1. I recounted the domain: 14 values, which is the 5 non-empty rows plus the 9 empty ones listed.
- **Regression spot-checks.** By hand, Theorem 1.1(b) allows 4114 and 10528 at q = 121 and nothing at q = 25 or q = 49, as Table 1 states. The `test_4c` orbit-sum bookkeeping is also unchanged and consistent with Propositions 3.2 and 3.4.