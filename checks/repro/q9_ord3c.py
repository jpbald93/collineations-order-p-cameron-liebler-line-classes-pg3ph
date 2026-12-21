"""PG(3,9), type (3,1) element of order 3: CP-SAT on the orbit model for the flag data that survive the coupled test.
usage: python3 q9_ord3c.py X SECONDS nh,s,n [nh,s,n ...]"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pg3q import PG3q, strong_model
from elementsq import representatives
x, secs = int(sys.argv[1]), float(sys.argv[2])
cases = [tuple(int(v) for v in c.split(',')) for c in sys.argv[3:]]
G = PG3q(9); A = representatives(9)['ord3 unip(3,1)']
pm, lm = G.action(A)
hid = {tuple(sorted(L)): h for h, L in enumerate(G.pts_on_plane)}
hm = [hid[tuple(sorted(pm[i] for i in G.pts_on_plane[h]))] for h in range(len(G.planes))]
fixL = [l for l in range(len(G.lines)) if lm[l] == l]
fixP = [P for P in range(len(G.pts)) if pm[P] == P]; fixH = [h for h in range(len(G.planes)) if hm[h] == h]
P0 = next(P for P in fixP if all(P in G.lines[l] for l in fixL))
pi0 = next(h for h in fixH if all(l in set(G.lines_in_plane[h]) for l in fixL))
for nh, s, n in cases:
    t0 = time.time()
    st, sol, no = strong_model(G, A, x, secs, fix={('nh', 0): nh, ('s', P0): s, ('n', pi0): n}, moments=True)
    print(f'x={x} case nh={nh} s={s} n={n}: {st} ({no} orbits, {time.time() - t0:.1f}s)', flush=True)
    if sol: print('!!! FEASIBLE', flush=True)
