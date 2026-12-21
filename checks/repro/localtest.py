"""Local arithmetic test for a collineation g of order p of PG(3,q), q = p^h odd, stabilising a CL class L with
parameter x.  Notation: N0 = q^2+q+1, n-hat in [0,q], a = x - n-hat, b = n-hat, s_P = a + (q+1)k_P, n_pi = b + (q+1)t_pi,
p(P,pi) = k_P + t_pi.

p-adic pencil lemma.  Let (P,pi) be a flag and M a line through P in pi such that g fixes no point of M other than P and
no plane through M other than pi ("M is p-homogeneous").  The other q points of M fall into m = q/p orbits of length
p, on which k is constant, and likewise the other q planes through M.  Hence (Prop. pot(b)) k_P = b and t_pi = a mod p,
so s_P = n_pi = p(P,pi) = x (mod p), and the defect identity
     (s-x)^2 + (n-x)^2 + (q+1)(Dk + Dt) = q^2 x                  if M is not in L,
     (s-x-q)^2 + (n-x-q)^2 + (q+1)(Dk + Dt) = q^2(q^2+1-x)        if M is in L,
with Dk = sum_{R<R'}(k_R - k_R')^2 = p^2 * sum_{o<o'}(k_o - k_o')^2 (orbit values k_o, with sum K/p), and Dt likewise.
We test whether integers k_o, t_o in the ranges allowed by the flags (R,pi), (P,sigma) exist with the required sums and
sum of squared differences (exact enumeration of the reachable sums of squares).

Types (fixed structure from linear algebra, valid for every q):
  (2,2): l0 = ker N = im N pointwise fixed; at each u in l0 the flag (u, Pi_u), Pi_u = N^{-1}(u), has all q+1 pencil
         lines fixed and the q lines other than l0 p-homogeneous; sum_u p(u,Pi_u) = x + 2q chi(l0), and the pencil
         identity on l0 (all its points and planes fixed) holds exactly.
  (3,1): at (P0, pi0) the q+1 pencil lines are fixed, q-1 of them (all but ker N, im N) p-homogeneous.
  (4):   (p >= 5) at (P0, pi0) the line l = ker N^2 is the only fixed pencil line and is p-homogeneous; all other
         lines through P0 or in pi0 are in orbits of length p, so s = n = p(P0,pi0) = chi(l) (mod p).
usage: python3 localtest.py q [types]"""
import sys
from functools import lru_cache

def factor_p(q):
    for p in range(2, q + 1):
        if q % p == 0:
            h = 0; r = q
            while r % p == 0: r //= p; h += 1
            assert r == 1; return p, h

@lru_cache(maxsize=None)
def sumsq_set(m, total, lo, hi):
    """reachable values of sum of squares of m integers in [lo,hi] with the given sum"""
    if lo > hi: return frozenset()
    cur = {(0, 0)}
    for _ in range(m):
        cur = {(s + v, t + v * v) for s, t in cur for v in range(lo, hi + 1) if s + v <= total - (0 if True else 0)}
        cur = {(s, t) for s, t in cur if s - (hi * 0) <= total + 10 ** 9}
    return frozenset(t for s, t in cur if s == total)

def spread_values(m, total, lo, hi):
    """reachable values of sum_{o<o'}(v_o - v_o')^2 = m*sum v^2 - total^2"""
    return {m * t - total * total for t in sumsq_set(m, total, lo, hi)}

EXACT_MAX_M = 3
def flag_ok(q, p, x, nh, s, n, chi, exact=True):
    """can a p-homogeneous line M through P in pi with chi(M) = chi exist at a flag with data (s, n)?"""
    a, b = x - nh, nh; N0 = q * q + q + 1; m = q // p
    k = (s - a) // (q + 1); t = (n - b) // (q + 1)
    K = b + q * chi - k; T = a + q * chi - t
    if K % p or T % p: return False
    if chi == 0: E = q * q * x - (s - x) ** 2 - (n - x) ** 2
    else: E = q * q * (q * q + 1 - x) - (s - x - q) ** 2 - (n - x - q) ** 2
    if E < 0 or E % ((q + 1) * p * p): return False
    W = E // ((q + 1) * p * p)
    # ranges: a point R of M other than P has k_R + t_pi = p(R,pi) in [chi, q+chi] and s_R in [0,N0];
    # a plane sigma through M other than pi has k_P + t_sigma in [chi, q+chi] and n_sigma in [0,N0]
    klo = max(chi - t, -((a) // (q + 1)) - 1); khi = min(q + chi - t, (N0 - a) // (q + 1))
    while a + (q + 1) * klo < 0: klo += 1
    tlo = max(chi - k, 0); thi = min(q + chi - k, (N0 - b) // (q + 1))
    if not exact or m > EXACT_MAX_M:
        # bounds only: minimum spread r(m-r) for sums K/p, T/p; parity (m-1)(K/p + T/p)
        def lb(S): r = S % m; return r * (m - r)
        if W < lb(K // p) + lb(T // p): return False
        if (W - (m - 1) * (K // p + T // p)) % 2: return False
        return True
    A = spread_values(m, K // p, klo, khi); B = spread_values(m, T // p, tlo, thi)
    return any((W - u) in B for u in A)

def flags(q, p, x, nh):
    """all (s, n, u) with s = a mod q+1, n = b mod q+1, s + n = x + (q+1)u, s = n = u = x mod p"""
    a, b = x - nh, nh; N0 = q * q + q + 1; out = []
    for s in range(a % (q + 1), N0 + 1, q + 1):
        for n in range(b % (q + 1), N0 + 1, q + 1):
            if (s + n - x) % (q + 1): continue
            u = (s + n - x) // (q + 1)
            if not 0 <= u <= q + 1: continue
            if (s - x) % p or (n - x) % p or (u - x) % p: continue
            out.append((s, n, u))
    return out

def nhat_ok(q, x, nh):
    """Gavrilyuk-Metsch type condition: the pencil identity mod q+1 forces x(x-1) + 2 nh(nh - x) = 0 mod q+1"""
    return (x * (x - 1) + 2 * nh * (nh - x)) % (q + 1) == 0

def test_31(q, x):
    p, h = factor_p(q); sols = []
    for nh in range(q + 1):
        if not nhat_ok(q, x, nh): continue
        for s, n, u in flags(q, p, x, nh):
            for ch in range(max(0, u - 2), min(q - 1, u) + 1):      # number of p-homogeneous pencil lines in L
                if ch <= q - 2 and not flag_ok(q, p, x, nh, s, n, 0): continue
                if ch >= 1 and not flag_ok(q, p, x, nh, s, n, 1): continue
                sols.append((nh, s, n, u)); break
    return sols

def test_4(q, x):
    p, h = factor_p(q); sols = []
    if p < 5: return None
    for nh in range(q + 1):
        if not nhat_ok(q, x, nh): continue
        for chi in (0, 1):
            if (x - chi) % p: continue
            for s, n, u in flags(q, p, x, nh):
                if (u - chi) % p: continue
                if flag_ok(q, p, x, nh, s, n, chi): sols.append((nh, chi, s, n, u))
    return sols

def test_22(q, x):
    p, h = factor_p(q); found = []
    for nh in range(q + 1):
        if not nhat_ok(q, x, nh): continue
        a, b = x - nh, nh
        for chi0 in (0, 1):
            data = set()
            for s, n, u in flags(q, p, x, nh):
                c = u - chi0                         # pencil lines other than l0 in L
                if not 0 <= c <= q: continue
                if c < q and not flag_ok(q, p, x, nh, s, n, 0): continue
                if c > 0 and not flag_ok(q, p, x, nh, s, n, 1): continue
                data.add(((s - a) // (q + 1), (n - b) // (q + 1)))
            if not data: continue
            # choose q+1 data (with repetition): sum k = b + q chi0, sum t = a + q chi0,
            # (q+1)(sum k^2 + sum t^2) = a(a+q) + b(b+q) + q(q+1)^2 chi0
            R = a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * chi0
            if R % (q + 1): continue
            target = (b + q * chi0, a + q * chi0, R // (q + 1))
            cur = {(0, 0, 0)}
            for _ in range(q + 1):
                cur = {(K + k, T + t, S + k * k + t * t) for K, T, S in cur for k, t in data
                       if S + k * k + t * t <= target[2]}
            if target in cur: found.append((nh, chi0, len(data)))
    return found

if __name__ == '__main__':
    q = int(sys.argv[1]); types = sys.argv[2].split(',') if len(sys.argv) > 2 else ['22', '31', '4']
    p, h = factor_p(q)
    for ty in types:
        surv = []
        for x in range(3, q * q - 1):
            r = {'22': test_22, '31': test_31, '4': test_4}[ty](q, x)
            if r is None: surv = None; break
            if r: surv.append(x)
        print(f'q={q} type ({ty[0]},{ty[1:] or ""}): ' + ('not of order p' if surv is None else f'{len(surv)} non-trivial x survive: {surv[:40]}{" ..." if surv and len(surv) > 40 else ""}'), flush=True)

def test_el(q, x, f):
    """a group of elations of order p^f with centre C and axis H (elation defect identity):
    Phi(x, d, s_C, n_H) = ((q^2-1)/q) p^{2f} W with W an even integer >= q^2 [r1(m-r1) + r2(m-r2)], m = q/p^f,
    r1 = ((n_H - d)/p^f) mod m, r2 = ((x - n_H)/p^f) mod m, and s_C = n_H = d = x (mod p^f)."""
    p, h = factor_p(q); pf = p ** f; m = q // pf; N0 = q * q + q + 1; sols = []
    RHS = q * q * (2 * x * x - 2 * (q * q + 1) * x + q * q * (q + 1))
    for d in range(0, q + 2):
        if (d - x) % pf: continue
        for s in range(x % pf, N0 + 1, pf):
            n = x + (q + 1) * d - s
            if not 0 <= n <= N0 or (n - x) % pf: continue
            if d > min(s, n): continue
            Phi = (q - 1) * (n - s) ** 2 + (q + 1) * ((q - 1) * d - q * q + x) ** 2 - RHS
            num = Phi * q; den = (q * q - 1) * pf * pf
            if num < 0 or num % den: continue
            W = num // den
            if W % 2 and m % 2: continue
            r1 = ((n - d) // pf) % m; r2 = ((x - n) // pf) % m
            if W < q * q * (r1 * (m - r1) + r2 * (m - r2)): continue
            sols.append((d, s, n, W))
    return sols
