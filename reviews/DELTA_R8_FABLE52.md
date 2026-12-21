**Verdict: accept** — the four r8 changes are applied consistently wherever they appear and I found no regression; two optional wording nits remain, neither affecting a result.

I only had the r8 change list, not the r7 report texts, so "resolved" below means the listed change is present and consistent throughout the paper.

**F1 (minor, optional) — Table 2 caption vs Section 7, scope of the coupled spread threshold.** The caption now says "the coupled tests use the threshold of Section 7 for every spread set". Section 7 states that threshold (cnt ≤ 7, or cnt·R ≤ 60 with R ≤ 12) only in the `coupled.py` type (3, 1) item. The `coupled2.py` items do not name a rule: `test_22c` says nothing about spreads, and `test_4c` says only "the orbit spread sets of the previous items". The only printed cell where the two rules could differ is q = 27, $p^{f}$ = 3 (m = 9), type (2, 2) coupled (213). If `coupled2.py` uses the same threshold, say so in the `test_22c` and `test_4c` items; if it inherits the m ≤ 7 rule of `localtest2.py`, restrict the caption to type (3, 1).

**F2 (nit, optional) — Section 1.4, "the only solver calls".** The sentence "the only solver calls are the type (2, 2) multiset feasibility checks" sits in the same paragraph that lists the two order-3 CP-SAT trial runs as re-run. Writing "the only solver calls in the local test" would remove the apparent clash. Section 7 already words it this way ("CP-SAT is used only for…" within the test description).

No other findings remain.

Checked:
- **CP-SAT wording.** Section 1.4, the Section 7 `test_22c` bullet and the Table 2 caption agree with each other and with Section 10.3: FEASIBLE for survivors, INFEASIBLE for rejections, no UNKNOWN.
- **"spreads" column.** The caption agrees with the `localtest2.py` and `coupled.py` items, apart from F1.
- **Section 10.2(f).** It agrees with the front matter, Section 1.4 and the Data and code paragraph: Table 2 and the lists come from the fresh logs, Table 1 from `u4_values`.
- **Section 11.** The 16:27–16:30 window, the carried-over scouts and commit 1b824b4 are stated consistently, and the row counts 3 + 10 + 10 = 23 add up.
- **Arithmetic spot-checks for regression.**
  - Table 1 at q = 121 (w = 88, D = 22 is the only solution), and the q = 13 check values.
  - Remark 7.3 closed forms reproduce the listed ten values at q = 81 and q = 243, and are a subset of the q = 27 list.
  - List lengths 17, 18, 10, 10, 25, 45, 69 and 51 match Table 2 and the text.
  - Complement closure holds in full for the q = 243 type (3, 1) list and at the endpoints of the q = 27 and q = 81 lists.
  - (q² + 1)/2 is present in every printed (3, 1) list.