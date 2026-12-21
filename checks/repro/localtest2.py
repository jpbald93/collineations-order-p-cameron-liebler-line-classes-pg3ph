"""Local arithmetic tests for CL line classes of PG(3,q), q = p^h odd, stabilised by a p-group of root type of order
p^f (1 <= f <= h): a group of elations with fixed centre and axis, or {exp(aN) : a in A}, A <= (GF(q),+) of order p^f,
with N of Jordan type (2,2), (3,1), (4) (type (4) needs p >= 5).  All tests are exact integer arithmetic.

Pencil-defect identity (Prop. A): for a flag (P,pi) and a line M through P in pi,
   (s-x)^2 + (n-x)^2 + (q+1)(Dk + Dt) = q^2 x                    (M not in L)
   (s-x-q)^2 + (n-x-q)^2 + (q+1)(Dk + Dt) = q^2 (q^2+1-x)        (M in L)
Elation-defect identity (Prop. B): for a flag (C,H), d = p(C,H),
   (q-1)(n_H-s_C)^2 + (q+1)((q-1)d - q^2 + x)^2 - q^2(2x^2 - 2(q^2+1)x + q^2(q+1)) = ((q^2-1)/q) * (sum of Dk, Dt)
If the group is regular on orbits of length p^f on the points/planes involved, each D is p^{2f} times a sum of
squared differences of m = q/p^f orbit values with a prescribed sum; for m = 1 it vanishes (the prime-q theorems).
usage: python3 localtest2.py q types f [xmin xmax]"""
import sys
from functools import lru_cache

def factor_p(q):
    for p in range(2, q + 1):
        if q % p == 0:
            h, r = 0, q
            while r % p == 0: r //= p; h += 1
            assert r == 1; return p, h

def nhat_ok(q, x, nh):
    return (x * (x - 1) + 2 * nh * (nh - x)) % (q + 1) == 0

EXACT_M = 7

@lru_cache(maxsize=None)
def spread_table(m, R):
    """S -> set of spreads m*sum(v^2) - S^2 over multisets of m integers in [0,R] with sum S"""
    cur = {(0, 0): {0}}
    for v in range(R + 1):
        nxt = {k: set(val) for k, val in cur.items()}
        for (j, S), sq in cur.items():
            for c in range(1, m - j + 1):
                key = (j + c, S + c * v)
                nxt.setdefault(key, set()).update(z + c * v * v for z in sq)
        cur = nxt
    out = {}
    for (j, S), sq in cur.items():
        if j == m: out[S] = frozenset(m * z - S * S for z in sq)
    return out

@lru_cache(maxsize=3000)
def spreads3(S, R):
    """spreads of 3 integers in [0,R] with sum S (direct enumeration; light on memory)"""
    out = set()
    for v1 in range(max(0, S - 2 * R), min(R, S // 3) + 1):
        for v2 in range(max(v1, S - v1 - R), (S - v1) // 2 + 1):
            v3 = S - v1 - v2
            out.add((v1 - v2) ** 2 + (v1 - v3) ** 2 + (v2 - v3) ** 2)
    return frozenset(out)

def spreads(m, S, lo, hi):
    """set of spreads over m integers in [lo,hi] with sum S (exact for m <= EXACT_M, else None)"""
    if m > EXACT_M: return None
    if hi < lo: return frozenset()
    if m == 3 and hi - lo > 40: return spreads3(S - 3 * lo, hi - lo)
    return spread_table(m, hi - lo).get(S - m * lo, frozenset())

def spread_ok(m, S, lo, hi, W):
    """can m integers in [lo,hi] with sum S have spread W?  (exact for m <= 3; bounds otherwise)"""
    if m == 1: return W == 0 and lo <= S <= hi
    ex = spreads(m, S, lo, hi)
    if ex is not None: return W in ex
    if not m * lo <= S <= m * hi: return False
    r = S % m
    if W < r * (m - r): return False
    if (W - (m - 1) * S) % 2: return False
    hi_spread = m * (m // 2) * (m - m // 2) * 0 + (m * m // 4) * (hi - lo) ** 2
    return W <= hi_spread

def flag_ok(q, x, nh, s, n, chi, pf):
    a, b = x - nh, nh; N0 = q * q + q + 1; m = q // pf
    k = (s - a) // (q + 1); t = (n - b) // (q + 1)
    K = b + q * chi - k; T = a + q * chi - t
    if K % pf or T % pf: return False
    E = q * q * x - (s - x) ** 2 - (n - x) ** 2 if chi == 0 else q * q * (q * q + 1 - x) - (s - x - q) ** 2 - (n - x - q) ** 2
    if E < 0 or E % ((q + 1) * pf * pf): return False
    W = E // ((q + 1) * pf * pf)
    klo = chi - t; khi = q + chi - t
    while a + (q + 1) * klo < 0: klo += 1
    while a + (q + 1) * khi > N0: khi -= 1
    tlo = max(chi - k, 0); thi = q + chi - k
    while b + (q + 1) * thi > N0: thi -= 1
    if klo > khi or tlo > thi: return False
    # split W = Wk + Wt
    S1, S2 = K // pf, T // pf
    if m <= EXACT_M:
        A = spreads(m, S1, klo, khi); B = spreads(m, S2, tlo, thi)
        return any(W - w in B for w in A)
    r1, r2 = S1 % m, S2 % m
    if W < r1 * (m - r1) + r2 * (m - r2): return False
    if (W - (m - 1) * (S1 + S2)) % 2: return False
    if not (m * klo <= S1 <= m * khi and m * tlo <= S2 <= m * thi): return False
    return True

def flags(q, x, nh, pf):
    a, b = x - nh, nh; N0 = q * q + q + 1; out = []
    for s in range(a % (q + 1), N0 + 1, q + 1):
        if (s - x) % pf: continue
        for n in range(b % (q + 1), N0 + 1, q + 1):
            if (n - x) % pf or (s + n - x) % (q + 1): continue
            u = (s + n - x) // (q + 1)
            if 0 <= u <= q + 1 and (u - x) % pf == 0 and u <= min(s, n) and max(s, n) - u <= q * q: out.append((s, n, u))
    return out

def test_31(q, x, f):
    p, h = factor_p(q); pf = p ** f
    for nh in range(q + 1):
        if not nhat_ok(q, x, nh): continue
        for s, n, u in flags(q, x, nh, pf):
            for ch in range(max(0, u - 2), min(q - 1, u) + 1):
                if ch <= q - 2 and not flag_ok(q, x, nh, s, n, 0, pf): continue
                if ch >= 1 and not flag_ok(q, x, nh, s, n, 1, pf): continue
                return (nh, s, n, u)
    return None

def test_4(q, x, f):
    p, h = factor_p(q); pf = p ** f
    for nh in range(q + 1):
        if not nhat_ok(q, x, nh): continue
        for chi in (0, 1):
            if (x - chi) % pf: continue
            for s, n, u in flags(q, x, nh, pf):
                if (u - chi) % pf: continue
                if flag_ok(q, x, nh, s, n, chi, pf): return (nh, chi, s, n, u)
    return None

def multiset_ok(data, cnt, tK, tT, tS):
    """is there a multiset of cnt items (k,t) from data with sums tK, tT and sum of k^2+t^2 = tS?  (exact, CP-SAT)"""
    from ortools.sat.python import cp_model
    md = cp_model.CpModel()
    c = [md.NewIntVar(0, cnt, f'c{i}') for i in range(len(data))]
    md.Add(sum(c) == cnt)
    md.Add(sum(ci * d[0] for ci, d in zip(c, data)) == tK)
    md.Add(sum(ci * d[1] for ci, d in zip(c, data)) == tT)
    md.Add(sum(ci * (d[0] ** 2 + d[1] ** 2) for ci, d in zip(c, data)) == tS)
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = 60
    st = sv.Solve(md)
    if st == cp_model.UNKNOWN: raise RuntimeError('multiset timeout')
    return st in (cp_model.OPTIMAL, cp_model.FEASIBLE)

def test_22(q, x, f):
    p, h = factor_p(q); pf = p ** f
    for nh in range(q + 1):
        if not nhat_ok(q, x, nh): continue
        a, b = x - nh, nh
        for chi0 in (0, 1):
            R = a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * chi0
            if R % (q + 1): continue
            data = set()
            for s, n, u in flags(q, x, nh, pf):
                c = u - chi0
                if not 0 <= c <= q: continue
                if c < q and not flag_ok(q, x, nh, s, n, 0, pf): continue
                if c > 0 and not flag_ok(q, x, nh, s, n, 1, pf): continue
                data.add(((s - a) // (q + 1), (n - b) // (q + 1)))
            if not data: continue
            data = sorted(data)
            tK, tT, tS = b + q * chi0, a + q * chi0, R // (q + 1)
            if multiset_ok(data, q + 1, tK, tT, tS): return (nh, chi0)
    return None

def test_el(q, x, f):
    p, h = factor_p(q); pf = p ** f; m = q // pf; N0 = q * q + q + 1
    RHS = q * q * (2 * x * x - 2 * (q * q + 1) * x + q * q * (q + 1))
    for d in range(x % pf, q + 2, pf):
        for s in range(x % pf, N0 + 1, pf):
            n = x + (q + 1) * d - s
            if not 0 <= n <= N0 or (n - x) % pf or d > min(s, n) or max(s, n) - d > q * q: continue
            if not nhat_ok(q, x, n % (q + 1)): continue
            Phi = (q - 1) * (n - s) ** 2 + (q + 1) * ((q - 1) * d - q * q + x) ** 2 - RHS
            num, den = Phi * q, (q * q - 1) * pf * pf
            if num < 0 or num % den: continue
            W = num // den
            if m == 1:
                if W == 0: return (d, s, n)
                continue
            if W % 2 and m % 2: continue
            r1 = ((n - d) // pf) % m; r2 = ((x - n) // pf) % m
            if W < q * q * (r1 * (m - r1) + r2 * (m - r2)): continue
            return (d, s, n, W)
    return None

TESTS = {'22': test_22, '31': test_31, '4': test_4, 'el': test_el}
if __name__ == '__main__':
    q = int(sys.argv[1]); types = sys.argv[2].split(','); fs = [int(v) for v in sys.argv[3].split(',')]
    p, h = factor_p(q)
    xs = range(int(sys.argv[4]), int(sys.argv[5]) + 1) if len(sys.argv) > 5 else range(3, q * q - 1)
    for f in fs:
        for ty in types:
            if ty == '4' and p < 5: print(f'q={q} f={f} type (4): not of order p', flush=True); continue
            surv = [x for x in xs if TESTS[ty](q, x, f)]
            print(f'q={q} p^f={p}^{f} type {ty}: {len(surv)} survive: {surv}', flush=True)
