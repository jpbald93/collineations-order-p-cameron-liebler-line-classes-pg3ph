"""Symbolic check of the elimination in the proof of Theorem 4.1 (elation-defect identity).

With nhat = n_H (so b = n_H, a = x - n_H, t_H = 0, k_C = d) the proof gives two expressions for
sum_{R not in H} k_R^2 and for sum_{pi not on C} t_pi^2; equating them and eliminating s_C = x + (q+1)d - n_H must give
    (q+1)(Dk + Dt) = G   with   (q-1) G = q * Phi,
where Phi is the left side of Theorem 4.1 and Dk, Dt are the two defect sums."""
from sympy import symbols, simplify, expand

q, x, nH, d, Dk, Dt = symbols('q x n_H d Dk Dt')
N0 = q**2 + q + 1
b, a = nH, x - nH
sC = x + (q + 1) * d - nH
sig, tau = sC - d, nH - d

SK = (q * x * (N0 - x) + 2 * q * b * x + (q**2 + 1) * b**2) / (q + 1)   # Lemma 2.2
ST = (q * x * (N0 - x) + 2 * q * a * x + (q**2 + 1) * a**2) / (q + 1)
KH = nH * (nH + q)                                                     # sum over points of H of k^2
TC = sC * (sC + q) - 2 * d * ((q + 1) * a + q * d) - N0 * d**2         # sum over planes on C of t^2

eq1 = (SK - KH) - (q * (b - d)**2 + sig * (2 * (b - d) + q) + Dk / q)
eq2 = (ST - TC) - (q * a**2 + tau * (2 * a + q) + Dt / q)
E = expand((eq1 + eq2) * q * (q + 1))            # = G - (q+1)(Dk+Dt), up to sign
Phi = (q - 1) * (sC - nH)**2 + (q + 1) * ((q - 1) * d - q**2 + x)**2 - q**2 * (2 * x**2 - 2 * (q**2 + 1) * x + q**2 * (q + 1))
# E = 0 must be equivalent to Phi = ((q^2-1)/q)(Dk+Dt):
check = simplify(expand(E * (q - 1) + (q * Phi - (q**2 - 1) * (Dk + Dt))))
check2 = simplify(expand(E * (q - 1) - (q * Phi - (q**2 - 1) * (Dk + Dt))))
print('E*(q-1) + (q*Phi - (q^2-1)(Dk+Dt)) =', check)
print('E*(q-1) - (q*Phi - (q^2-1)(Dk+Dt)) =', check2)
print('identity verified' if 0 in (check, check2) else 'MISMATCH')
