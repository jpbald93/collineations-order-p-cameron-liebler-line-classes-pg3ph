# VERIFICATION — PaperOrderPColl

Pinned Lean commit `9c739ed9e7ea650009c3af6866dc6552897f1407`, toolchain `leanprover/lean4:v4.25.0`,
Mathlib `v4.25.0`. Final paper revision r10: `PAPER.md` sha256
`db80d95a946c07633f94fcc573d42de71d02ebc216cb7960f77737525cb902ae`, `paper.pdf` sha256
`1b47ec7c0a1e9b04c73facd10a5b6cf274bc131f2d372243e4987c44179c374e` (21 pages), house format check
0 failures / 0 warnings. No host or machine name appears in the paper or in this record.

## 1. Lean project, gate and battery

| row | result |
|---|---|
| build | `lake build OrderPColl` success; 5 files, 819 lines, 27 theorem/lemma declarations |
| gate (`gate.sh`) | `PASS (22 declarations, standard axioms only)` |
| tamper (`tests/tamper.sh`) | `ALL 6 TAMPERING TESTS REJECTED` |
| axiom sweep | every constant in the `OrderPColl` modules uses only `propext`, `Classical.choice`, `Quot.sound` or no axioms |
| layer 4 mutations | 85 mutants, 84 killed, 1 survivor (benign weakening: `fixed_pencil_outside_arith` conclusion `x ≤ 2 ∨ q² ≤ x` → `x ≤ 3 ∨ q² ≤ x`), 0 unattributed, 0 timeouts |
| layer 5 contradiction probe | 0 contradictory; 25 ok; 2 no-hypothesis |
| layer 8 satisfiability | 20/27 certified (14 with hypotheses, 6 hypothesis-free binders, 0 closed), 7 unresolved (`moment_k`, `moment_t`, `pencil_defect_identity_zero`, `pencil_defect_identity_one`, `elation_defect_identity`, `fixed_pencil_mixed_arith`, `invariant_subspaces_exp`), 0 statement-invalid; unresolved recorded as unresolved, never as success |
| layer 6 hypothesis ablation | 89 jobs: 87 needed, 2 unused, 0 skipped, 0 timeout, bad controls 0. The two unused hypotheses are `elation_defect_identity` (`hq : q ≠ 0`) and `fixed_pencil_mixed_arith` (`hq : 5 ≤ q`); both are kept because the paper states them, and the proofs check without them (field division in Lean is total, so `q⁻¹` is defined at 0; the arithmetic identity holds formally) |
| layer 7 linter | library 0 warnings in 4 files; scratch 0 warnings in 0 files |
| layer 9 bridge inventory | heuristic inventory: 3 notions (`spread`, `delta`, `expN`), 0 has-bridge, 3 NO-BRIDGE; the manual bridges of layer 10 (`delta_fin`, `spread_cast` for `spread` and `delta`, `expN_log_identity` for `expN`) supply the missing declarations and are on the gate's REQUIRED list |

The full battery report and its log are in `records/battery_orderpcolllean.md` and
`records/battery_orderpcolllean.log`. The battery was run on the source tree at commit `9c739ed`; the
only working-tree change during the run was the regenerated `gate.sh` evidence log, reverted afterwards,
so the pinned tree is clean.

## 2. Fresh reproduction of the supplement

Unpacked fresh from `order-p-collineations-v0.2.zip` (54 files; SHA-256 in
`records/shipped_unpack_hashes.txt`); Python 3.12.3, sympy 1.14.0, OR-Tools 9.15.6755.

1. `defect_check.py`: 0 violations on 2080 and on three times 29016 (flag, line) triples of the stored
   PG(3, 3) (x = 5) and PG(3, 5) (x = 10, 12, 13) classes.
2. `elation_identity_check.py`: 0 violations on 520 and three times 4836 flags, exact rational arithmetic.
3. `pencil_sum_check.py`: 0 violations on the same 520 and three times 4836 flags.
4. `sympy_elation.py`: the elimination simplifies to 0 in one of the two sign forms.
5. `run_tables.sh`: the basic and coupled tests were re-run for every listed (q, f, type), including
   q = 243, p^f = 81 for types (2, 2) and (3, 1); `mktables.py` printed `checks: all ok` and rebuilt
   `tab_counts.tex`, `tab_lists.tex`, `tab_lists31.tex`, `tab_q9.tex`, `tab_u4.tex` byte-identically to
   the shipped paper tables; every closure, admissibility, Bruen–Drudge, subset and monotonicity
   assertion passed.
6. `pattern22.py`: q = 81 and q = 243 give exactly the ten closed-form survivors; q = 27 gives those ten
   plus eight others.
7. Two CP-SAT trial runs at q = 9 (type (3, 1)): x = 41 UNKNOWN after 302.0 s; x = 36 case
   (nh = 0, s = 36, n = 0) UNKNOWN after 181.9 s. Trials only; no result depends on them.
8. Log comparison (`checks/compare_repro.py`, `checks/repro_compare.json`): 25 shared log files, 23
   byte-identical. Differences: `lt3_q25.log` (shipped file carried four extra f = 1 rows not used by
   `mktables.py`; the f = 1 rows used come from `lt4_q25.log`, which reproduces identically) and
   `lt3_q49.log` (shipped f = 1 rows were the pre-exact-spread run; the fresh run agrees with the
   shipped `lt4_q49.log` and with the paper). Both q = 243 logs are byte-identical to the shipped
   ones. No table or list in the paper changes. Details in `checks/REPRO_NOTES.md`.

## 3. Layers 10–15

- Layer 10: `LAYER10_BRIDGES.md`; bridge lemmas `delta_fin` and `spread_cast` on the gate's REQUIRED
  list; the finite-sum hypotheses are the recorded bridge to the geometry.
- Layer 11: `LAYER11_ANCHORS.md`; `check_paper_format.py PAPER.md --lean-tree lean --pdf paper.pdf`
  reported 0 failures, 0 warnings; the tree was clean at the pin.
- Layer 12: `REVIEW_TRIAGE.md`; reviews were dispatched concurrently on frozen revisions with the full overlapping remit and the two-inventory check. Rounds 1–5 (r1→r5): Astra + Argon (r1: Astra major 11, Argon minor 4; deltas r2–r5: Astra 13/6/3 findings then accept, Argon accept on r2/r4/r5; the Argon r3 dispatch failed HTTP 524 and was re-dispatched on r4). Round 6: Fable 5.2 full-remit review of the frozen r5 text (minor revision, 15 findings); rounds 7–10: overlapping deltas with Astra, Argon and Fable 5.2 (r7: Astra 3, Fable 3; Argon's r7 dispatch used the wrong prompt and is not counted; r8: Astra 2, Fable accept with 2 optional items, Argon accept; r9: Astra 1, Fable accept, Argon accept; r10: all three accept). Every finding is dispositioned; final PAPER.md sha256 `db80d95a…`, pdf 21 pp, house format check 0/0.
- Layer 13: `LAYER13_BLIND.md`; blind writer gemini-4-argon wrote 19 statements that type-check; the
  pairing is given and checked by statement inspection; no mathematical difference found; leak check
  only hit the mathematical terms `delta`, `spread` defined in the blind text.

## 4. Labels

The labels of every numbered result are the table in Section 10.3 of PAPER.md; the correspondence to
Lean declarations is `STATEMENT_SHEET.md`. Learned statements are finite-sum/arithmetic cores with the
stated incidence hypotheses, not the geometry of collineations; the paper says so in Sections 1.4, 1.5
and 10.

## 5. Layers 14 and 15 (2026-12-22)

Run on the final r10 text (`PAPER.md` sha256 `db80d95a…`, 21 pp). `LAYER14.md` is the restatement
audit: every numbered statement (Theorem 1.1 (2,1,1), (2,2), (3,1), (4); Corollary 1.2; Proposition
2.1; Lemmas 2.2, 2.3, 5.1, 6.1; Propositions 3.2, 3.4; Theorem 4.1; Theorem 5.3; Theorem 5.4;
Corollary 5.5; Definitions 3.1, 5.2; Remarks 3.3, 4.2, 5.6, 6.2, 7.3; Table 1–2; Computational results
7.1, 7.2, 8.1; §8 runs) against its Lean declaration, [B-coll] statement, prose proof or reproduced
computation, with the arithmetic recomputed (Table 1 enumeration for proper prime powers ≤ 1400,
`adm.` counts 45/333/387/669/3357/22503, the Remark 7.3 values, the list lengths against Table 2).
`LAYER15_CLAIMS.md` is the claim-by-claim table from `GATE.md` (REFRAME; 3 `EXISTS-FULL` — Theorem 1.1
(2,1,1) = [B-coll, Thm 4.1], (3,1) = [B-coll, Rem 4.4], Prop 2.1 = [B-coll, Prop 2.2]; 10
`EXISTS-PARTIAL`; 10 `NONE-FOUND`). No mathematical finding; the Lean tree and the paper text are
unchanged (the frozen §10 names layers 0–13; adding 14–15 there would be a text edit and a PDF rebuild).
