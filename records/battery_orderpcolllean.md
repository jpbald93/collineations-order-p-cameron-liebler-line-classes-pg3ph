# leancheck — orderpcolllean (2026-12-21 17:15 UTC)

- path: <compute-host>/orderpcolllean
- HEAD: 9c739ed9e7ea650009c3af6866dc6552897f1407
- uncommitted entries: 1

## Layers 1-2 — gate and tamper
```
PASS (22 declarations, standard axioms only)
ok pencil_defect_zero rejected
ok pencil_defect_one rejected
ok elation_defect rejected
ok regular_unipotent rejected
ok fixed_pencil_mixed rejected
ok invariant_exp rejected
ALL 6 TAMPERING TESTS REJECTED
```
## Layers 4,5,8 — mutations, contradiction probe, satisfiability
# Lean statement audit (compute host)

Generated 2026-12-21 17:27 UTC

## TOTAL (per repo, duplicates counted in each repo)
{"thm": 27, "mut": 85, "killed": 84, "surv": 1, "tout": 0, "contra": 0, "sat": 20, "unres": 7, "nohyp": 0, "invalid": 0}

Baseline failures (files skipped): 0

## orderpcolllean
- theorems: 27
- step 1 mutants: 85 | killed 84 | killed-timeout 0 | SURVIVED 1 | unattributed 0
- step 2a contradiction probe: CONTRADICTORY 0 | ok 25 | no-hyp 2 | invalid 0 | timeout 0
- step 2b satisfiable: CERTIFIED 20 | unresolved 7 | stmt-invalid 0 | llm-error 0
- step 2b+ satisfiable by linked hand-written witness (separate from CERTIFIED): 0 [0 of them not certified by step 2b] | rejected claims 0
  - SURVIVED detail: 
  - SURVIVOR `fixed_pencil_outside_arith` [lit2->3@9]: `x ≤ 2 ∨ q ^ 2 ≤ x` -> `x ≤ 3 ∨ q ^ 2 ≤ x`
  - needs manual satisfiability check: `moment_k` (unresolved)
  - needs manual satisfiability check: `moment_t` (unresolved)
  - needs manual satisfiability check: `pencil_defect_identity_zero` (unresolved)
  - needs manual satisfiability check: `pencil_defect_identity_one` (unresolved)
  - needs manual satisfiability check: `elation_defect_identity` (unresolved)
  - needs manual satisfiability check: `fixed_pencil_mixed_arith` (unresolved)
  - needs manual satisfiability check: `invariant_subspaces_exp` (unresolved)
  - no mutants generated (manual look): affine_elation_congruence, dvd_of_orbit_sum, invariant_subspaces_exp, padic_congruence

## Layers 6,9 — hypothesis ablation and bridge inventory
# gap checks (ablation + bridge inventory)

## hypothesis ablation
jobs 89 | UNUSED 2 | NEEDED 87 | SKIP 0 | timeout 0 | bad-control decls 0

- UNUSED `elation_defect_identity` : `(hq : q ≠ 0)`
- UNUSED `fixed_pencil_mixed_arith` : `(hq : 5 ≤ q)`

see inventory.md for the definition table
## Layer 7 — unused-variable linter
linter (library): 0 warnings in 4 files
linter (scratch): 0 warnings in 0 files

## Verdict
| check | result |
|---|---|
| gate (layer 1) | PASS (22 declarations, standard axioms only) |
| tamper (layer 2) | 6/6 planted defects rejected, ALL TAMPERING TESTS REJECTED |
| baseline build | 4 of 4 files ok |
| conclusion mutations (layer 4) | **84/85 rejected** (84 by error, 0 by timeout/heartbeat); 1 SURVIVED, 0 unattributed |
| contradiction probe (layer 5) | 0 contradictory, 25 probed ok — no-hyp 2 |
| satisfiability (layer 8) | 20/27 certified [14 with hypotheses, 6 hypothesis-free binders, 0 closed], 7 unresolved, 0 stmt-invalid |
| satisfiability by linked hand-written witness (layer 8b, separate) | 0 theorems linked (0 not certified by layer 8); 0 rejected claims; layer 8 + 8b: 20/27 credited, 7 unresolved |
| hypothesis ablation (layer 6) | 87 needed, **2 unused**, 0 skipped, 0 timeout; bad controls 0 |
| linter, library (layer 7) | 0 warnings in 4 files |
| linter, scratch (layer 7) | 0 warnings in 0 files |
| bridge inventory (layer 9) | 3 notions, 0 has-bridge, 3 NO-BRIDGE (see inventory.md) |

unused hypotheses (check each by hand): `elation_defect_identity`: (hq : q ≠ 0), `fixed_pencil_mixed_arith`: (hq : 5 ≤ q)

mutation survivors (classify by hand): `fixed_pencil_outside_arith` [lit2->3@9] 

satisfiability not certified (recorded as unresolved, not success): `moment_k` (unresolved), `moment_t` (unresolved), `pencil_defect_identity_zero` (unresolved), `pencil_defect_identity_one` (unresolved), `elation_defect_identity` (unresolved), `fixed_pencil_mixed_arith` (unresolved), `invariant_subspaces_exp` (unresolved)
LEANCHECK DONE Mon Dec 21 05:37:26 PM UTC 2026
