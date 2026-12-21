import re, ast
def load(fn):
    d = {}
    for line in open(fn):
        m = re.match(r'q=(\d+) p\^f=(\d+)\^(\d+) type (\w+): (\d+) survive: (\[[^\]]*\])', line.strip())
        if m:
            q, p, f, ty = int(m[1]), int(m[2]), int(m[3]), m[4]
            d[(q, f, ty)] = ast.literal_eval(m[6])
    return d
R = {}
for fn in ['lt3_q9.log', 'lt3_q25.log', 'lt3_q27.log', 'lt3_q49.log', 'lt3_q81.log', 'lt4_q25.log', 'lt4_q49.log']:
    R.update(load(fn))   # later files (exact spreads) override
P = {}
P.update(load('lt3_prime.log'))
import glob
Cpl = {}
for fn in sorted(glob.glob('lc_*.log')) + sorted(glob.glob('lc2_*.log')):
    for (q, f, ty), Lst in load(fn).items():
        Cpl[(q, f, ty)] = Lst      # ty is '31c', '22c' or '4c'
def adm(q): return [x for x in range(3, q*q-1) if any((x*(x-1)+2*n*(n-x)) % (q+1) == 0 for n in range(q+1))]
# checks
bad = []
for (q, f, ty), L in list(R.items()) + list(P.items()):
    S = set(L)
    if any(q*q+1-x not in S for x in S): bad.append(('notsym', q, f, ty))
    if not S <= set(adm(q)): bad.append(('notadm', q, f, ty))
    if ty == '31' and (q*q+1)//2 not in S: bad.append(('noBD', q, f))
for (q, f, ty), Lst in Cpl.items():
    S = set(Lst); base = R.get((q, f, ty[:-1]))
    if base is not None and not S <= set(base): bad.append(('coupled not subset', q, f, ty))
    if any(q*q+1-x not in S for x in S): bad.append(('coupled notsym', q, f, ty))
    if ty == '31c' and (q*q+1)//2 not in S: bad.append(('coupled noBD', q, f))
print('checks:', bad or 'all ok')
rows = []
for q, p, h in [(9, 3, 2), (25, 5, 2), (27, 3, 3), (49, 7, 2), (81, 3, 4)]:
    A = len(adm(q))
    for f in range(h, 0, -1):
        if (q, f, '31') not in R: continue
        m = q // p**f
        cells = []
        for ty in ['el', '22', '31', '4']:
            if ty == '4' and p < 5: cells.append('--'); continue
            b0 = str(len(R[(q, f, ty)])) if (q, f, ty) in R else 'n.c.'
            if ty != 'el':
                b1 = str(len(Cpl[(q, f, ty + 'c')])) if (q, f, ty + 'c') in Cpl else 'n.c.'
                b0 = f'{b0}\\,/\\,{b1}'
            cells.append(b0)
        exact = 'exact' if m <= 7 else 'bounds'
        rows.append(f'{q} & ${p}^{f}$ & {m} & {A} & ' + ' & '.join(cells) + f' & {exact}\\\\')
    rows.append('\\midrule')
if any((243, 4, t) in Cpl for t in ('22c', '31c')):
    cells = ['n.c.']
    for ty in ['22', '31']:
        b1 = str(len(Cpl[(243, 4, ty + 'c')])) if (243, 4, ty + 'c') in Cpl else 'n.c.'
        cells.append(f'n.c.\\,/\\,{b1}')
    cells.append('--')
    rows.append(f'243 & $3^4$ & 3 & {len(adm(243))} & ' + ' & '.join(cells) + ' & exact\\\\')
    rows.append('\\midrule')
rows = rows[:-1]
with open('tab_counts.tex', 'w') as fh:
    fh.write('\\begin{tabular}{rrrr rccc l}\\toprule\n$q$ & $p^f$ & $m$ & adm. & $(2,1,1)$ & $(2,2)$ & $(3,1)$ & $(4)$ & spreads\\\\\\midrule\n')
    fh.write('\n'.join(rows) + '\n\\bottomrule\\end{tabular}\n')
def fmt(L): return ', '.join(map(str, L))
with open('tab_lists.tex', 'w') as fh:
    fh.write(f'\\item $q=9$, $p^f=3$: {fmt(Cpl[(9,1,"22c")])};\n')
    fh.write(f'\\item $q=27$, $p^f=9$: {fmt(Cpl[(27,2,"22c")])};\n')
    end243 = (243, 4, '22c') in Cpl
    fh.write(f'\\item $q=81$, $p^f=27$: {fmt(Cpl[(81,3,"22c")])}' + (';' if end243 else '.') + '\n')
    if end243:
        fh.write(f'\\item $q=243$, $p^f=81$ ({len(Cpl[(243,4,"22c")])} values): {fmt(Cpl[(243,4,"22c")])}.\n')
with open('tab_q9.tex', 'w') as fh:
    fh.write(f'\\item elations: {fmt(R[(9,1,"el")])};\n')
    fh.write(f'\\item type $(2,2)$: {fmt(Cpl[(9,1,"22c")])};\n')
    fh.write(f'\\item type $(3,1)$: {fmt(Cpl[(9,1,"31c")])}.\n')
with open('tab_lists31.tex', 'w') as fh:
    fh.write(f'\\item $q=27$, $p^f=9$ ({len(Cpl[(27,2,"31c")])} values): {fmt(Cpl[(27,2,"31c")])};\n')
    e243 = (243, 4, '31c') in Cpl
    fh.write(f'\\item $q=81$, $p^f=27$ ({len(Cpl[(81,3,"31c")])} values): {fmt(Cpl[(81,3,"31c")])}' + (';' if e243 else '.') + '\n')
    if e243:
        fh.write(f'\\item $q=243$, $p^f=81$ ({len(Cpl[(243,4,"31c")])} values): {fmt(Cpl[(243,4,"31c")])}.\n')
for k in [(9,1,'el'), (9,1,'22'), (9,1,'31')]: print(k, len(R[k]))
print('monotonicity (survivors at f subset of survivors at f-1):')
for (q, f, ty), L in sorted(R.items()):
    if f > 1 and (q, f-1, ty) in R:
        extra = sorted(set(L) - set(R[(q, f-1, ty)]))
        print(q, f, ty, 'extra:', len(extra), extra[:10])

# Table 1: type (4), full root group, proper prime powers q <= 1400 with p >= 5 (Theorem 1.1(b))
import math
def u4_values(q):
    vals = []
    for w in range(2, q + 1):
        r = q * (3 * q + 2) - (q + w) ** 2
        if r < 0: continue
        D = math.isqrt(r)
        if D * D == r and D <= w: vals.append(q * (q + 1 - w))
    return sorted(set(vals + [q * q + 1 - v for v in vals]))
rows, none = [], []
for q in range(5, 1401, 2):
    p = next(d for d in range(3, q + 1, 2) if q % d == 0)   # smallest prime factor
    if p < 5: continue
    h, r = 0, q
    while r % p == 0: r //= p; h += 1
    if r != 1 or h < 2: continue
    v = u4_values(q)
    if v: rows.append(f'{q} & ${p}^{h}$ & ' + ', '.join(map(str, v)) + r'\\')
    else: none.append(q)
open('tab_u4.tex', 'w').write('\n'.join(rows) + '\n')
print('type (4) values for', [r.split(' &')[0] for r in rows], '; none for', none)
