"""Check of the pencil-sum identities (new, Proposition 3.4 in the draft): for every flag (P,pi), with k=k_P, t=t_pi,
u=p(P,pi), s=s_P, n=n_pi, B=b-k+qt, B'=a-t+qk, the sums over the q+1 lines M through P in pi satisfy
   sum_M Dk(M) = q n(n+q) - q u^2 - (q+1-u) B^2 - u (B+q)^2
   sum_M Dt(M) = q s(s+q) - q u^2 - (q+1-u) B'^2 - u (B'+q)^2"""
import sys, json, itertools, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pg3q import PG3q
def D(v): return sum((a - b) ** 2 for a, b in itertools.combinations(v, 2))
for q, fn in ((3, 'class_q3_x5.json'), (5, 'class_q5_x10.json'), (5, 'class_q5_x12.json'), (5, 'class_q5_x13.json')):
    G = PG3q(q); d_ = json.load(open(os.path.join(HERE, fn)))
    lid = {tuple(sorted(l)): i for i, l in enumerate(G.lines)}
    L = {l if isinstance(l, int) else lid[tuple(sorted(l))] for l in d_['lines']}; x = d_['x']
    s = [sum(1 for l in G.lines_on_pt[P] if l in L) for P in range(len(G.pts))]
    n = [sum(1 for l in G.lines_in_plane[h] if l in L) for h in range(len(G.planes))]
    nh = n[0] % (q + 1); a, b = x - nh, nh
    k = [(v - a) // (q + 1) for v in s]; t = [(v - b) // (q + 1) for v in n]
    pol = {}
    for h in range(len(G.planes)):
        for l in G.lines_in_plane[h]: pol.setdefault(l, []).append(h)
    bad = cnt = 0
    for pi in range(len(G.planes)):
        inpl = set(G.lines_in_plane[pi])
        for P in set(p for l in inpl for p in G.lines[l]):
            pencil = [l for l in G.lines_on_pt[P] if l in inpl]
            u = sum(1 for l in pencil if l in L)
            SK = sum(D([k[R] for R in G.lines[l] if R != P]) for l in pencil)
            ST = sum(D([t[h] for h in pol[l] if h != pi]) for l in pencil)
            B = b - k[P] + q * t[pi]; Bp = a - t[pi] + q * k[P]
            FK = q * n[pi] * (n[pi] + q) - q * u * u - (q + 1 - u) * B * B - u * (B + q) ** 2
            FT = q * s[P] * (s[P] + q) - q * u * u - (q + 1 - u) * Bp * Bp - u * (Bp + q) ** 2
            bad += (SK != FK) + (ST != FT); cnt += 1
    print(f'{fn}: {cnt} flags, {bad} violations')
