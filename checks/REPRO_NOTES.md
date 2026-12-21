# Reproduction record — PaperOrderPColl

Unpacked fresh from `order-p-collineations-v0.2.zip` (sha256 `806e0550…1c814`, 54 files; hashes in
`records/shipped_unpack_hashes.txt`). Environment: Python 3.12.3, sympy 1.14.0, OR-Tools 9.15.6755.

1. `defect_check.py`, `elation_identity_check.py`, `pencil_sum_check.py`, `sympy_elation.py`:
   outputs in `checks/identity_checks.out` (`658f425e…b161ef`): 0 violations on 2080 + 3 × 29016
   (flag, line) triples and on 520 + 3 × 4836 flags; the symbolic elimination gives 0 in one sign form.
2. `run_tables.sh` re-run in `checks/repro/`: the basic and coupled tests for all listed (q, f, type),
   including q = 243, p^f = 81 for types (2, 2) and (3, 1). `mktables.py` printed
   `checks: all ok` and the type-(4) enumeration printed the five q values and the nine empty ones
   (stdout in `checks/repro/run_tables.stdout`). The rebuilt `tab_counts.tex`, `tab_lists.tex`,
   `tab_lists31.tex`, `tab_q9.tex`, `tab_u4.tex` are byte-identical to the shipped paper tables
   (`checks/repro_compare.json`).
3. Log comparison (`checks/compare_repro.py`, `checks/repro_compare.json`): 23 of the 25 shared log files
   are byte-identical to the shipped logs, including both fresh q = 243 logs (`lc_q243f4.log` 51 survivors
   for type (3,1); `lc2_q243f4.log` 10 survivors for type (2,2)). Differences found and explained:
   - `lt3_q25.log`: the shipped log carried four extra f = 1 rows from an earlier run; the current
     `run_tables.sh` runs only f = 2 into `lt3_q25.log` and f = 1 into `lt4_q25.log`. The f = 1 rows used
     by `mktables.py` come from `lt4_q25.log`, which reproduces byte-identically (181, 231, 94, 331
     survivors). No table entry changes.
   - `lt3_q49.log`: the shipped lt3 log has the pre-exact-spread f = 1 rows (type 31: 499, type 4: 140);
     the current `localtest2.py` already enumerates m = 7 spreads exactly, so the fresh lt3 log gives
     479 and 138, agreeing with the shipped `lt4_q49.log` (479, 138) that the paper and `mktables.py` use.
     The fresh log is consistent with the exact-spread rerun recorded in the supplement README.
   - `q9_ord3_31_x41_test.log` and `q9c_test.log`: same UNKNOWN outcomes, run times 302.0 s and 181.9 s
     (shipped logs: 306.0 s and 180.9 s); the paper now quotes the fresh times and notes the shipped
     values.
4. Randomised aspects: `localtest2.py`/`coupled.py` are deterministic; the CP-SAT solver is run with its
   exact feasibility model and fixed seed-free deterministic search for these tiny models; the two q = 9
   trial times vary by seconds as expected. Values, counts and lists did not change.
5. `pattern22.py` was run on the fresh logs: see `checks/pattern22.out`.
