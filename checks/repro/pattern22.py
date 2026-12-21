"""Remark 7.3: compare the coupled-test survivors for type (2,2), p^f = q/3, with the ten closed-form values."""
import ast
def formula(q):
    A, B, C, D, Q = (q - 3) // 3, (q - q // 9) // 2, (q + q // 9 - 2) // 2, 2 * q // 3, q + 1
    return sorted([Q*A + 1, Q*A + 2, Q*(A + 2), Q*B, Q*B + 1, Q*C + 1, Q*C + 2, Q*(D - 2) + 2, Q*D, Q*D + 1])
for q, fn in ((27, 'lc2_q27f2.log'), (81, 'lc2_q81f3.log'), (243, 'lc2_q243f4.log')):
    L = ast.literal_eval(open(fn).read().split('survive: ')[1].split(' (')[0].strip())
    F = formula(q)
    print(f'q={q}: survivors {len(L)}, closed form {len(F)}, equal: {F == L}, extra survivors: {sorted(set(L) - set(F))}')
