"""Coupled local test for root groups of type (3,1) (Section 7, second version): at the flag (P0,pi0) the whole pencil is
fixed; besides the pencil-defect identity on each of its q+1 lines we use the pencil-sum identity
   sum_M Dk(M) = q n(n+q) - q u^2 - (q+1-u) B^2 - u (B+q)^2,   B = b - k + q t,
and its dual, with the p-adic structure of the defects on each line:
 - the q-1 lines other than ker N, im N: p^f-homogeneous (m orbit values on both sides);
 - ker N: its points are fixed by U, and s_R = chi(ker N) mod p^f, so k_R = chi - a (mod p^f); its other planes are in
   orbits of length p^f;
 - im N: its other points are in orbits of length p^f; its planes are fixed, n_sigma = chi(im N) mod p^f, so
   t_sigma = chi - b (mod p^f).
usage: python3 coupled.py q f [xmin xmax]"""
import sys
import localtest2 as L

def ceil_div(a, b): return -((-a) // b)

def spreads_vals(cnt, S, lo, hi, exact_limit=60):
    """attainable spreads of cnt integers in [lo,hi] with sum S: a frozenset, or ('bounds', lo_w, hi_w, parity)"""
    if hi < lo or not cnt * lo <= S <= cnt * hi: return frozenset()
    if cnt == 1: return frozenset([0])
    R = hi - lo
    if cnt == 3 and R > 40:
        return L.spreads3(S - 3 * lo, R)
    if cnt <= L.EXACT_M or (cnt * R <= exact_limit and R <= 12):
        return L.spread_table(cnt, R).get(S - cnt * lo, frozenset())
    r = S % cnt
    return ('bounds', r * (cnt - r), (cnt * cnt // 4) * R * R, ((cnt - 1) * S) % 2)

def member(V, w):
    if isinstance(V, tuple):
        return V[1] <= w <= V[2] and w % 2 == V[3]
    return w in V

def line_options(q, pf, m, x, a, b, k, t, chi, E, side_k, side_t):
    """possible values of Dk(M)/pf^2 for one pencil line with chi(M)=chi.
    side_k / side_t: 'orb' (m orbit values) or 'fix' (q values congruent mod pf)"""
    N0 = q * q + q + 1
    if E < 0 or E % ((q + 1) * pf * pf): return set()
    e = E // ((q + 1) * pf * pf)
    klo, khi = chi - t, q + chi - t
    while a + (q + 1) * klo < 0: klo += 1
    while a + (q + 1) * khi > N0: khi -= 1
    tlo, thi = max(chi - k, 0), q + chi - k
    while b + (q + 1) * thi > N0: thi -= 1
    K = b + q * chi - k; T = a + q * chi - t
    def side(kind, total, lo, hi, cong):
        if kind == 'orb':
            if total % pf: return frozenset()
            return spreads_vals(m, total // pf, ceil_div(lo, 1), hi) if True else None
        c = cong % pf          # values = c + pf*z
        if (total - q * c) % pf: return frozenset()
        return spreads_vals(q, (total - q * c) // pf, ceil_div(lo - c, pf), (hi - c) // pf)
    # 'orb' side: values constant on orbits of size pf; the orbit values lie in [lo,hi]
    Vk = side(side_k, K, klo, khi, chi - a)
    Vt = side(side_t, T, tlo, thi, chi - b)
    out = set()
    if not isinstance(Vk, tuple):
        for w in Vk:
            if member(Vt, e - w): out.add(w)
    elif not isinstance(Vt, tuple):
        for w in Vt:
            if member(Vk, e - w): out.add(e - w)
    else:
        for w in range(0, e + 1):
            if member(Vk, w) and member(Vt, e - w): out.add(w)
    return out

def sumset_reach(V, j, cap):
    """bitset of sums of j elements of V (with repetition), truncated at cap"""
    mask = (1 << (cap + 1)) - 1
    R = 1
    for _ in range(j):
        N = 0
        for v in V:
            if v <= cap: N |= R << v
        R = N & mask
        if not R: return 0
    return R

def test_31c(q, x, f):
    p, h = L.factor_p(q); pf = p ** f; m = q // pf
    for nh in range(q + 1):
        if not L.nhat_ok(q, x, nh): continue
        a, b = x - nh, nh
        for s, n, u in L.flags(q, x, nh, pf):
            k = (s - a) // (q + 1); t = (n - b) // (q + 1)
            E = {0: q * q * x - (s - x) ** 2 - (n - x) ** 2,
                 1: q * q * (q * q + 1 - x) - (s - x - q) ** 2 - (n - x - q) ** 2}
            B = b - k + q * t; Bp = a - t + q * k
            FK = q * n * (n + q) - q * u * u - (q + 1 - u) * B * B - u * (B + q) ** 2
            FT = q * s * (s + q) - q * u * u - (q + 1 - u) * Bp * Bp - u * (Bp + q) ** 2
            if FK < 0 or FT < 0 or FK % (pf * pf) or FT % (pf * pf): continue
            fk = FK // (pf * pf)
            VH = {c: line_options(q, pf, m, x, a, b, k, t, c, E[c], 'orb', 'orb') for c in (0, 1)}
            VK = {c: line_options(q, pf, m, x, a, b, k, t, c, E[c], 'fix', 'orb') for c in (0, 1)}
            VI = {c: line_options(q, pf, m, x, a, b, k, t, c, E[c], 'orb', 'fix') for c in (0, 1)}
            for cK in (0, 1):
                for cI in (0, 1):
                    ch = u - cK - cI
                    if not 0 <= ch <= q - 1: continue
                    if not VK[cK] or not VI[cI]: continue
                    if ch > 0 and not VH[1]: continue
                    if ch < q - 1 and not VH[0]: continue
                    R1 = sumset_reach(VH[1], ch, fk)
                    if not R1: continue
                    R = 0
                    # add the q-1-ch lines with chi=0
                    R0 = sumset_reach(VH[0], q - 1 - ch, fk)
                    if not R0: continue
                    # combine R1 + R0 (sumset of two bitsets): iterate over the sparser one
                    small, big = (R1, R0) if bin(R1).count('1') <= bin(R0).count('1') else (R0, R1)
                    mask = (1 << (fk + 1)) - 1
                    v = 0; sm = small
                    while sm:
                        if sm & 1: R |= big << v
                        sm >>= 1; v += 1
                    R &= mask
                    for wK in VK[cK]:
                        for wI in VI[cI]:
                            rest = fk - wK - wI
                            if rest >= 0 and (R >> rest) & 1:
                                # dual check: sum of Dt = sum of (e - Dk) must equal FT
                                eK = E[cK] // ((q + 1) * pf * pf); eI = E[cI] // ((q + 1) * pf * pf)
                                e1 = E[1] // ((q + 1) * pf * pf) if E[1] >= 0 and E[1] % ((q + 1) * pf * pf) == 0 else None
                                e0 = E[0] // ((q + 1) * pf * pf) if E[0] >= 0 and E[0] % ((q + 1) * pf * pf) == 0 else None
                                tot = eK + eI + ch * (e1 or 0) + (q - 1 - ch) * (e0 or 0)
                                if tot - fk == FT // (pf * pf):
                                    return (nh, s, n, u, cK, cI, ch)
    return None

if __name__ == '__main__':
    q, f = int(sys.argv[1]), int(sys.argv[2])
    xs = range(int(sys.argv[3]), int(sys.argv[4]) + 1) if len(sys.argv) > 4 else range(3, q * q - 1)
    surv = [x for x in xs if L.test_31(q, x, f) and test_31c(q, x, f)]
    p, h = L.factor_p(q)
    print(f'q={q} p^f={p}^{f} type 31c: {len(surv)} survive: {surv}', flush=True)
