"""Check the defect form of the pencil identity on stored classes:
for a flag (P,pi) and a line l through P in pi, with Dk = sum_{R<R'} (k_R-k_R')^2 over the q points of l other than P and
Dt the same over the q planes through l other than pi:
  chi(l)=0:  (s_P-x)^2 + (n_pi-x)^2 + (q+1)(Dk+Dt) = q^2 x
  chi(l)=1:  (s_P-x-q)^2 + (n_pi-x-q)^2 + (q+1)(Dk+Dt) = q^2 (q^2+1-x)"""
import sys, json, itertools
import os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pg3q import PG3q
def D(vals):
    return sum((u - v) ** 2 for u, v in itertools.combinations(vals, 2))
for q, fn in ((3, 'class_q3_x5.json'), (5, 'class_q5_x10.json'), (5, 'class_q5_x12.json'), (5, 'class_q5_x13.json')):
    G = PG3q(q); d = json.load(open(os.path.join(HERE, fn)))
    lid = {tuple(sorted(l)): i for i, l in enumerate(G.lines)}
    L = {l if isinstance(l, int) else lid[tuple(sorted(l))] for l in d['lines']}; x = d['x']
    s = [sum(1 for l in G.lines_on_pt[P] if l in L) for P in range(len(G.pts))]
    n = [sum(1 for l in G.lines_in_plane[h] if l in L) for h in range(len(G.planes))]
    nh = n[0] % (q + 1); k = [(v - x + nh) // (q + 1) for v in s]; t = [(v - nh) // (q + 1) for v in n]
    bad = cnt = 0
    for l in range(len(G.lines)):
        pts = G.lines[l]; pls = [h for h in G.planes_on_pt[pts[0]] if l in set(G.lines_in_plane[h])]
        for P in pts:
            for pi in pls:
                Dk = D([k[R] for R in pts if R != P]); Dt = D([t[h] for h in pls if h != pi])
                if l in L: lhs, rhs = (s[P] - x - q) ** 2 + (n[pi] - x - q) ** 2 + (q + 1) * (Dk + Dt), q * q * (q * q + 1 - x)
                else: lhs, rhs = (s[P] - x) ** 2 + (n[pi] - x) ** 2 + (q + 1) * (Dk + Dt), q * q * x
                bad += lhs != rhs; cnt += 1
    print(f'{fn}: {cnt} (flag, line) triples, {bad} violations')
