**Verdict: accept** — All findings from r1 have been resolved cleanly in revision r2, and one minor residual wording point is noted below for completeness.

1. **F1 (informational) — Section 7 (Checks).** The sentence "and the survivors for a root group of order $p^f$ are among those for order $p^{f-1}$, as they must be (a group of order $p^f$ contains one of order $p^{f-1}$), and the coupled survivors are among the basic ones" still presents the nesting of survivor sets as a direct group-theoretic consequence, whereas for $m = 9$ vs $m = 3$ (e.g., $q = 27$ or $81$) the $m = 9$ test uses the Lemma 2.3 spread relaxation while $m = 3$ uses exact enumeration, and the subgroup containment alone only guarantees nesting for parameters of *actual* classes. The concrete fix is to add a parenthetical clarification: "(for an actual class a group of order $p^f$ contains one of order $p^{f-1}$, and the test predicates and their $m > 7$ relaxations are monotone as a regression check)".

### Checked r1 findings

- **Missing range bounds in the printed local test** (`d <= q + 1`, `u <= q + 1`, `0 <= u - c0 <= q` and authoritative script naming): Verified in Section 7.
- **Survival versus relaxation ($m \le 7$ exact vs $m > 7$ relaxed; "$p^f$-homogeneous" terminology)**: Verified in Abstract, Section 5, and Section 7.
- **Coupled type (3, 1) exclusion of $\sigma = \pi_0$**: Verified in Section 7 (`The coupled test`, Type (3, 1)).
- **Lemma 5.1 inverse-series formula ($N = a^{-1}(T - T^2/2 + T^3/3)$) and $p = 3, N^3 = 0$ qualification**: Verified in Section 5 (Lemma 5.1) and Section 10.3.
- **Quantifiers ($1 \le f \le h$, $N \neq 0$, Abstract wording)**: Verified in Abstract and Section 5.
- **Lemma 6.1 arithmetic bounds and $q = 3, h' = q$ vs Lean $q \ge 5$**: Verified in Section 6 (Lemma 6.1) and Section 10.3.
- **Modular baseline ([GM14] weaker filter for `adm.` counts; [Me10] phrasing)**: Verified in Section 1 and Section 7.
- **Tables and quantifiers ("each listed $f$", `n.c.` definition, `pattern22.py` description)**: Verified in Section 7 (Table 2, Computational result 7.1, Remark 7.3) and Section 10.2.
- **Labels table qualifications and completeness (Propositions 3.2/3.4, Lemma 5.1, Theorem 5.3(c),(d), Lemma 6.1, Theorem 1.1, Definitions 3.1/5.2, Remarks 5.6/6.2, Computational result 7.1)**: Verified in Section 10.3.
- **Evidence and priority (fresh execution vs independent re-implementation in Section 10.2, `checks/REPRO_NOTES.md`, Corollary 1.2 parabolic attribution, Table 1 open sense, OpenAlex/arXiv coverage limits, unused `[GM18]` reference removed from Bibliography)**: Verified in Sections 9, 10.2, 10.3, 11, and References (note: `[GM18]` is still mentioned once in Section 9 item 4 without a bibliography entry, which is harmless context).