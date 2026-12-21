# Statement sheet — PaperOrderPColl

Pinned Lean commit `9c739ed9e7ea650009c3af6866dc6552897f1407` (project tree `lean/`, toolchain
`leanprover/lean4:v4.25.0`, Mathlib `v4.25.0`).

| paper item | label | Lean declaration(s) / record |
|---|---|---|
| Theorem 1.1 (2, 1, 1) | prose, cited | [B-coll, Theorem 4.1] |
| Theorem 1.1 (3, 1) | prose, cited | [B-coll, Remark 4.4] |
| Theorem 1.1 (2, 2) | prose (uses Lean cores) | argument in §6 with `fixed_pencil_mixed_arith`, `invariant_subspaces_exp`, `padic_congruence` |
| Theorem 1.1(b), Table 1 | prose + reproduced computation | `mktables.py` type-(4) enumeration |
| Corollary 1.2 | prose | — |
| Proposition 2.1 | prose, cited | [B-coll, Proposition 2.2] |
| Lemma 2.2 | Lean | `moment_k`, `moment_t` |
| Lemma 2.3 | Lean | `spread_ge`, `spread_eq_iff`, `spread_parity`, `spread_zero_of_card_one`, `spread_mod_two_of_odd` |
| Definition 3.1 | prose | — |
| Proposition 3.2 | Lean | `pencil_defect_identity_zero`, `pencil_defect_identity_one` |
| Remark 3.3 | reproduced computation | `defect_check.py`, `pencil_sum_check.py` |
| Proposition 3.4 | Lean | `pencil_sum_k`, `pencil_sum_t` |
| Theorem 4.1 | Lean (elimination) | `elation_defect_identity` |
| Remark 4.2 | reproduced computation | `elation_identity_check.py`, `sympy_elation.py` |
| Lemma 5.1 | Lean | `expN_log_identity`, `invariant_subspaces_exp` |
| Definition 5.2 | prose | — |
| Theorem 5.3(a) | Lean | `dvd_of_orbit_sum`, `padic_congruence` |
| Theorem 5.3(b), (c), (d) | prose / consequences | (b) orbit remark; (c) Proposition 3.2 with Δ = p²ᶠδ; (d) Lemma 2.3 (`spread_ge`, `spread_eq_iff`, `spread_parity`) |
| Theorem 5.4 | prose | — |
| Corollary 5.5 (a),(d) | Lean arithmetic | `affine_elation_congruence`, `regular_unipotent_congruence` |
| Corollary 5.5 (b),(c) | prose | — |
| Definition 5.2 | prose | — |
| Remark 5.6 | prose | — |
| Lemma 6.1 | Lean arithmetic cores | `fixed_pencil_outside_arith`, `fixed_pencil_mixed_arith`; incidence inputs prose |
| Remark 6.2 | prose | — |
| Computational result 7.1, Table 2 | reproduced computation | fresh logs `checks/repro/lt*.log`, `lc*.log`; `mktables.py` |
| Computational result 7.2 | reproduced computation | same logs |
| Remark 7.3 | reproduced computation | `pattern22.py` |
| Computational result 8.1 | reproduced computation | fresh logs |
| §8 CP-SAT orbit runs | trial | fresh `q9_ord3_*.log`, `q9c_test.log` |
| Bridges | Lean | `delta_fin`, `spread_cast` |
