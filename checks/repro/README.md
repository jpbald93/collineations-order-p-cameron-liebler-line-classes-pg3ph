# Supplement: Defect identities and collineations of order p of Cameron–Liebler line classes of PG(3, p^h)

Draft of 21 December 2026 (J. Bald). Everything here is plain Python 3; `localtest2.py` also needs OR-Tools
(`pip install ortools`) for the exact multiset check in type (2,2).

## Identity checks (Sections 3 and 4)

| file | what it checks | result |
|---|---|---|
| `defect_check.py` | Proposition 3.2 (pencil-defect identity) at every flag and line of the stored classes | 0 violations on 2080 + 3 × 29016 triples |
| `elation_identity_check.py` | Theorem 4.1 (elation-defect identity) at every flag of the stored classes, in exact rational arithmetic | 0 violations on 520 + 3 × 4836 flags |
| `sympy_elation.py` | the polynomial elimination in the proof of Theorem 4.1 | difference simplifies to 0 |
| `pencil_sum_check.py` | Proposition 3.4 (pencil-sum identities) at every flag of the stored classes | 0 violations on 520 + 3 × 4836 flags |

The stored classes are `class_q3_x5.json` (PG(3,3), x = 5) and `class_q5_x10.json`, `class_q5_x12.json`,
`class_q5_x13.json` (PG(3,5)); `pg3q.py` provides the geometry. These come from the supplement of the earlier paper
"Collineations of Cameron–Liebler line classes of PG(3,q)".

## Local test (Section 7)

`localtest2.py q TYPES F_LIST [xmin xmax]` evaluates the local test for root groups of order p^f; TYPES is a
comma-separated subset of `22`, `31`, `4`, `el` (elations). Example: `python3 localtest2.py 9 22,31,el 1`.

`coupled.py q f` runs the coupled test for type (3,1); `coupled2.py q 22,4 f` runs it for types (2,2) and (4)
(both only on parameters that pass the basic test). Their logs are `lc_*.log` and `lc2_*.log` (including q = 243, p^f = 81).

`run_tables.sh` reruns the basic test and `mktables.py` rebuilds `tab_counts.tex`, `tab_lists.tex` and `tab_q9.tex`
from the logs. `mktables.py` also checks that every survivor list is closed under x -> q^2+1-x, is contained in the
a-priori admissible set, contains (q^2+1)/2 for type (3,1), and is contained in the list for the next smaller f.

Logs: `lt3_*.log` (first run), `lt4_*.log` (rerun of the m = 5, 7 cases with exact spreads, and the type (4) checks for
q = 121, 125); where both exist, `mktables.py` uses `lt4`.

## Order 3 in PG(3,9) (Section 8)

`q9_ord3.py` builds the exact orbit model for an element of order 3 in PG(3,9) (needs `pg3q.py`, `elementsq.py`,
`localtest.py` and OR-Tools). `q9_ord3_31_x41_test.log` records the trial run reported in the paper (type (3,1),
x = 41, case 0: UNKNOWN after 306 s). `q9_ord3c.py` does the same for the flag data left by the coupled test;
`q9c_test.log` records one trial (x = 36, case nh=0, s=36, n=0: UNKNOWN after 181 s). No result of the paper depends on
these runs.

## Status

All statements labelled "Computational result" in the paper rest on these scripts; they are exact integer computations,
but they have not been independently re-implemented.
