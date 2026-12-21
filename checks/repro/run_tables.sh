#!/bin/sh
# Re-run the local test (Section 7) and rebuild the tables. Needs Python 3 and OR-Tools (pip install ortools).
# Total time on one core: roughly 15-30 minutes; q=81 dominates.
set -e
for q in 5 7 11 13; do python3 localtest2.py $q 22,31,4,el 1; done > lt3_prime.log
python3 localtest2.py 9 22,31,el 2,1   > lt3_q9.log
python3 localtest2.py 25 22,31,4,el 2  > lt3_q25.log
python3 localtest2.py 25 22,31,4,el 1  > lt4_q25.log
python3 localtest2.py 27 22,31,el 3,2,1 > lt3_q27.log
python3 localtest2.py 49 22,31,4,el 2,1 > lt3_q49.log
python3 localtest2.py 49 22,31,4 1     > lt4_q49.log
python3 localtest2.py 81 22,31,el 4,3,2 > lt3_q81.log
python3 localtest2.py 121 4 2          > lt4_q121.log
python3 localtest2.py 125 4 3          > lt4_q125.log
# (tables are rebuilt at the end)
# coupled tests (Section 7)
for q in 5 7 11 13; do python3 coupled.py $q 1; python3 coupled2.py $q 22,4 1; done
python3 coupled.py 25 1 > lc_q25f1.log; python3 coupled2.py 25 22,4 1 > lc2_q25f1.log
python3 coupled.py 27 2 > lc_q27f2.log; python3 coupled2.py 27 22 2 > lc2_q27f2.log
python3 coupled.py 27 1 > lc_q27f1.log; python3 coupled2.py 27 22 1 > lc2_q27f1.log
python3 coupled.py 49 1 > lc_q49f1.log; python3 coupled2.py 49 4,22 1 > lc2_q49f1.log
python3 coupled.py 81 3 > lc_q81f3.log; python3 coupled2.py 81 22 3 > lc2_q81f3.log
python3 coupled.py 81 2 > lc_q81f2.log
(python3 coupled.py 9 1; python3 coupled.py 9 2; python3 coupled.py 25 2; python3 coupled.py 27 3; python3 coupled.py 49 2; python3 coupled.py 81 4) > lc_fh.log
(python3 coupled2.py 9 22 1; python3 coupled2.py 9 22 2; python3 coupled2.py 25 22,4 2; python3 coupled2.py 27 22 3; python3 coupled2.py 49 22,4 2; python3 coupled2.py 81 22 4) > lc2_fh.log
python3 mktables.py
# q = 243, p^f = 81 (coupled tests only; about 10 minutes each, about 1 GB of memory)
python3 coupled.py 243 4 > lc_q243f4.log
python3 coupled2.py 243 22 4 > lc2_q243f4.log
python3 mktables.py
