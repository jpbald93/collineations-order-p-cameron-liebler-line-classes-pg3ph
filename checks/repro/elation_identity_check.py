"""Exact check, at every flag (C,H) of the stored classes, of the elation defect identity
  (q-1)(u-v)^2 + (q+1)((q-1)d - q^2 + x)^2 - q^2(2x^2 - 2(q^2+1)x + q^2(q+1))
        = ((q^2-1)/q) * ( sum_{l on C, l not in H} Dk(l) + sum_{m in H, C not on m} Dt(m) ),
d = p(C,H), u = n_H - d, v = s_C - d, Dk(l) = sum over pairs of the q points of l other than C of (k_R - k_R')^2,
Dt(m) = the same over the q planes through m other than H."""
import sys, json, itertools
from fractions import Fraction
import os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pg3q import PG3q
def D(v): return sum((a - b) ** 2 for a, b in itertools.combinations(v, 2))
for q, fn in ((3, 'class_q3_x5.json'), (5, 'class_q5_x10.json'), (5, 'class_q5_x12.json'), (5, 'class_q5_x13.json')):
    G = PG3q(q); d_ = json.load(open(os.path.join(HERE, fn)))
    lid = {tuple(sorted(l)): i for i, l in enumerate(G.lines)}
    L = {l if isinstance(l, int) else lid[tuple(sorted(l))] for l in d_['lines']}; x = d_['x']
    s = [sum(1 for l in G.lines_on_pt[P] if l in L) for P in range(len(G.pts))]
    n = [sum(1 for l in G.lines_in_plane[h] if l in L) for h in range(len(G.planes))]
    RHS = q * q * (2 * x * x - 2 * (q * q + 1) * x + q * q * (q + 1))
    planes_on_line = {}
    for h in range(len(G.planes)):
        for l in G.lines_in_plane[h]: planes_on_line.setdefault(l, []).append(h)
    bad = tot = 0
    for H in range(len(G.planes)):
        inH = set(G.lines_in_plane[H])
        for C in G.pts_on_plane[H]:
            d = sum(1 for l in G.lines_on_pt[C] if l in L and l in inH)
            u, v = n[H] - d, s[C] - d
            Phi = (q - 1) * (u - v) ** 2 + (q + 1) * ((q - 1) * d - q * q + x) ** 2 - RHS
            A = sum(D([s[R] for R in G.lines[l] if R != C]) for l in G.lines_on_pt[C] if l not in inH)
            A += sum(D([n[h] for h in planes_on_line[m] if h != H]) for m in inH if C not in G.lines[m])
            ok = Fraction(Phi) == Fraction(q * q - 1, q) * Fraction(A, (q + 1) ** 2)
            bad += not ok; tot += 1
    print(f'{fn}: {tot} flags, {bad} violations')
