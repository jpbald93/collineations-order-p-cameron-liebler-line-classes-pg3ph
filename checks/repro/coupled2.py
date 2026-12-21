"""Coupled local tests for root groups of type (2,2) and (4) (pencil-sum identities added; see coupled.py).
usage: python3 coupled2.py q TYPES f      TYPES in 22,4"""
import sys
import localtest2 as L
from coupled import line_options, sumset_reach

def bits(R):
    out = []; v = 0
    while R:
        if R & 1: out.append(v)
        R >>= 1; v += 1
    return out

def FK_FT(q, a, b, s, n, u, k, t):
    B = b - k + q * t; Bp = a - t + q * k
    FK = q * n * (n + q) - q * u * u - (q + 1 - u) * B * B - u * (B + q) ** 2
    FT = q * s * (s + q) - q * u * u - (q + 1 - u) * Bp * Bp - u * (Bp + q) ** 2
    return FK, FT

def test_4c(q, x, f):
    p, h = L.factor_p(q); pf = p ** f; m = q // pf
    for nh in range(q + 1):
        if not L.nhat_ok(q, x, nh): continue
        a, b = x - nh, nh
        for chi in (0, 1):
            if (x - chi) % pf: continue
            for s, n, u in L.flags(q, x, nh, pf):
                if (u - chi) % pf: continue
                c2 = (u - chi) // pf               # orbits of non-fixed pencil lines that are class lines
                if not 0 <= c2 <= m: continue
                k = (s - a) // (q + 1); t = (n - b) // (q + 1)
                E = {0: q * q * x - (s - x) ** 2 - (n - x) ** 2, 1: q * q * (q * q + 1 - x) - (s - x - q) ** 2 - (n - x - q) ** 2}
                Vl = line_options(q, pf, m, x, a, b, k, t, chi, E[chi], 'orb', 'orb')   # Dk(l)/pf^2
                if not Vl: continue
                FK, FT = FK_FT(q, a, b, s, n, u, k, t)
                if FK < 0 or FT < 0: continue
                # other pencil lines: m orbits of size pf; per line Dk + Dt = E[c]/(q+1), both even and >= 0
                ok_e = all(E[c] >= 0 and E[c] % (q + 1) == 0 and (E[c] // (q + 1)) % 2 == 0
                           for c, cnt in ((1, c2), (0, m - c2)) if cnt > 0)
                if not ok_e: continue
                emax = c2 * (E[1] // (q + 1) if c2 else 0) + (m - c2) * (E[0] // (q + 1) if m - c2 else 0)
                for w in Vl:
                    Dl = w * pf * pf
                    rest = FK - Dl
                    if rest < 0 or rest % pf: continue
                    r = rest // pf                  # = sum over orbits of Dk(M_o), each even in [0, e_o]
                    if r % 2 or r > emax: continue
                    eL = E[chi] // (q + 1)
                    restT = FT - (eL - Dl)
                    if restT < 0 or restT % pf: continue
                    if (restT // pf) + r != emax: continue        # per-line sums
                    return (nh, chi, s, n, u, w)
    return None

def test_22c(q, x, f, timeout=60):
    from ortools.sat.python import cp_model
    p, h = L.factor_p(q); pf = p ** f; m = q // pf
    for nh in range(q + 1):
        if not L.nhat_ok(q, x, nh): continue
        a, b = x - nh, nh
        for c0 in (0, 1):
            R0 = a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * c0
            if R0 % (q + 1): continue
            Kt, Tt, S2 = b + q * c0, a + q * c0, R0 // (q + 1)
            data = {}
            for s, n, u in L.flags(q, x, nh, pf):
                c = u - c0
                if not 0 <= c <= q: continue
                k = (s - a) // (q + 1); t = (n - b) // (q + 1)
                E = {0: q * q * x - (s - x) ** 2 - (n - x) ** 2, 1: q * q * (q * q + 1 - x) - (s - x - q) ** 2 - (n - x - q) ** 2}
                VH = {cc: line_options(q, pf, m, x, a, b, k, t, cc, E[cc], 'orb', 'orb') for cc in (0, 1)}
                if c < q and not VH[0]: continue
                if c > 0 and not VH[1]: continue
                FK, FT = FK_FT(q, a, b, s, n, u, k, t)
                if FK < 0 or FT < 0 or FK % (pf * pf) or FT % (pf * pf): continue
                fk, ft = FK // (pf * pf), FT // (pf * pf)
                Rk = sumset_reach(VH[1], c, fk) if c else 1
                Rk2 = sumset_reach(VH[0], q - c, fk) if q - c else 1
                # sumset of the two
                R = 0; v = 0; sm = Rk
                while sm:
                    if sm & 1: R |= Rk2 << v
                    sm >>= 1; v += 1
                R &= (1 << (fk + 1)) - 1
                if not R: continue
                # Dk(l0)(u) = fk*pf^2 - r*pf^2 = q (Q - k^2) - (Kt - k)^2  =>  Q
                Qs = set()
                for r in bits(R):
                    num = (fk - r) * pf * pf + (Kt - k) ** 2
                    if num % q == 0: Qs.add(num // q + k * k)
                # dual: Dt over homogeneous lines = sum (e - Dk); Dt(l0)(u) = ft*pf^2 - that = q (Qt - t^2) - (Tt - t)^2
                e0 = E[0] // ((q + 1) * pf * pf) if E[0] >= 0 and E[0] % ((q + 1) * pf * pf) == 0 else 0
                e1 = E[1] // ((q + 1) * pf * pf) if E[1] >= 0 and E[1] % ((q + 1) * pf * pf) == 0 else 0
                etot = c * e1 + (q - c) * e0
                pairs = set()
                for r in bits(R):
                    num = (fk - r) * pf * pf + (Kt - k) ** 2
                    if num % q: continue
                    Q = num // q + k * k
                    numt = (ft - (etot - r)) * pf * pf + (Tt - t) ** 2
                    if numt < 0 or numt % q: continue
                    Qt = numt // q + t * t
                    pairs.add((Q, Qt))
                if pairs: data[(k, t)] = pairs
            if not data: continue
            keys = sorted(data)
            allQ = sorted(set(Q for d in keys for Q, _ in data[d]))
            md = cp_model.CpModel()
            cnt = [md.NewIntVar(0, q + 1, f'c{i}') for i in range(len(keys))]
            Qv = md.NewIntVarFromDomain(cp_model.Domain.FromValues(allQ), 'Q')
            md.Add(sum(cnt) == q + 1)
            md.Add(sum(ci * d[0] for ci, d in zip(cnt, keys)) == Kt)
            md.Add(sum(ci * d[1] for ci, d in zip(cnt, keys)) == Tt)
            md.Add(sum(ci * d[0] * d[0] for ci, d in zip(cnt, keys)) == Qv)
            md.Add(sum(ci * (d[0] * d[0] + d[1] * d[1]) for ci, d in zip(cnt, keys)) == S2)
            for ci, d in zip(cnt, keys):
                y = md.NewBoolVar('')
                md.Add(ci >= 1).OnlyEnforceIf(y); md.Add(ci == 0).OnlyEnforceIf(y.Not())
                # (Q, S2 - Q) must be one of the allowed pairs for this datum
                okQ = sorted(set(Q for Q, Qt in data[d] if Q + Qt == S2))
                if not okQ: md.Add(ci == 0); continue
                md.AddLinearExpressionInDomain(Qv, cp_model.Domain.FromValues(okQ)).OnlyEnforceIf(y)
            sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = timeout
            st = sv.Solve(md)
            if st == cp_model.UNKNOWN: return ('unknown', nh, c0)
            if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): return (nh, c0)
    return None

if __name__ == '__main__':
    q, types, f = int(sys.argv[1]), sys.argv[2].split(','), int(sys.argv[3])
    xs = range(int(sys.argv[4]), int(sys.argv[5]) + 1) if len(sys.argv) > 5 else range(3, q * q - 1)
    p, h = L.factor_p(q)
    for ty in types:
        base = {'22': L.test_22, '4': L.test_4}[ty]; cpl = {'22': test_22c, '4': test_4c}[ty]
        surv = []; unk = []
        for x in xs:
            if not base(q, x, f): continue
            r = cpl(q, x, f)
            if r:
                surv.append(x)
                if r[0] == 'unknown': unk.append(x)
        print(f'q={q} p^f={p}^{f} type {ty}c: {len(surv)} survive: {surv}' + (f' (undecided: {unk})' if unk else ''), flush=True)
