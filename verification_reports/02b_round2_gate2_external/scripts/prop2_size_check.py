#!/usr/bin/env python3
"""Earlier review, Proposition 2 (pairs-of-groups circuit for ED at fan-in ceil(n^eps), eps in (1/2,1)).
Counts the construction's gates exactly and compares with (a) the stated bound 5 n^(2-2eps) + 1 and
(b) the proof's intermediate step 'size <= 2P + 1'."""
import math
def construction(m, eps):
    l = math.ceil(2 * math.log2(m)); n = m * l
    k = math.ceil(n ** eps); b = k // (2 * l)
    if b < 1: return None
    g = math.ceil(m / b); P = g * (g + 1) // 2
    tree = math.ceil((P - 1) / (k - 1)) if P > 1 else 0   # NOR of P bits with fan-in-k gates
    return dict(m=m, l=l, n=n, k=k, b=b, g=g, P=P, gates=P + tree, stated=5 * n ** (2 - 2 * eps) + 1,
                twoP1=2 * P + 1)
for eps in (0.6, 0.75, 0.9):
    print(f"eps={eps}")
    for e in (10, 14, 18, 22, 26, 30):
        r = construction(2 ** e, eps)
        if r is None: print(f"  m=2^{e}: b<1, construction not applicable"); continue
        print(f"  m=2^{e} n={r['n']:.2e} k={r['k']} P={r['P']} gates={r['gates']}  gates<=stated:{r['gates'] <= r['stated']}"
              f"  2P+1<=stated:{r['twoP1'] <= r['stated']}  P/n^(2-2eps)={r['P'] / r['n'] ** (2 - 2 * eps):.3f}")
