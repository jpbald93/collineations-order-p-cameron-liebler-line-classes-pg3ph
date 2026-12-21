"""PG(3,9), an element g of order 3 (type (3,1), (2,2) or elation), parameter x: CP-SAT on the <g>-orbit model with
the identities of Proposition pot (incl. second moments), split by the local data of the p-adic pencil lemma.
usage: python3 q9_ord3.py TYPE X SECONDS [case indices]      TYPE in 31, 22, el"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pg3q import PG3q, strong_model
from elementsq import representatives
import localtest as T
ty, x, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
only = [int(c) for c in sys.argv[4].split(',')] if len(sys.argv) > 4 else None
G = PG3q(9); reps = representatives(9)
A = reps[{'31': 'ord3 unip(3,1)', '22': 'ord3 unip(2,2)', 'el': 'ord3 elation'}[ty]]
pm, lm = G.action(A)
hid = {tuple(sorted(L)): h for h, L in enumerate(G.pts_on_plane)}
hm = [hid[tuple(sorted(pm[i] for i in G.pts_on_plane[h]))] for h in range(len(G.planes))]
fixL = [l for l in range(len(G.lines)) if lm[l] == l]
fixP = [P for P in range(len(G.pts)) if pm[P] == P]; fixH = [h for h in range(len(G.planes)) if hm[h] == h]
print(f'type {ty}: {len(fixL)} fixed lines, {len(fixP)} fixed points, {len(fixH)} fixed planes', flush=True)
fc = bool(int(os.environ.get('FLAGCUTS', '0')))
if ty == '31':
    P0 = next(P for P in fixP if all(P in G.lines[l] for l in fixL))
    pi0 = next(h for h in fixH if all(l in set(G.lines_in_plane[h]) for l in fixL))
    cases = T.test_31(9, x)
    for ci, (nh, s, n, u) in enumerate(cases):
        if only is not None and ci not in only: continue
        fix = {('nh', 0): nh, ('s', P0): s, ('n', pi0): n}
        t0 = time.time(); st, sol, no = strong_model(G, A, x, secs, fix=fix, moments=True, flagcuts=fc)
        print(f'case {ci} (nh={nh}, s={s}, n={n}, u={u}): {st} ({no} orbits, {time.time() - t0:.1f}s)', flush=True)
        if sol: print('!!! FEASIBLE', flush=True)
else:
    for nh in range(10):
        if not T.nhat_ok(9, x, nh): continue
        t0 = time.time(); st, sol, no = strong_model(G, A, x, secs, fix={('nh', 0): nh}, moments=True, flagcuts=fc)
        print(f'nh={nh}: {st} ({no} orbits, {time.time() - t0:.1f}s)', flush=True)
        if sol: print('!!! FEASIBLE', flush=True)
