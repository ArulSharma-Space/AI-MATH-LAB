"""Gate 1 independent arithmetic checks (written by the Round 2 auditor; does NOT run any Round 1 code).
A1: padding pi(i,c,x) = 1^i 0 1^c 0 x 0 1^((c+1)n+1): length formula, unique decoding, c*max(n,1) < lambda.
B1: columnsort shape a=floor((e-1)/3): s | r, r >= 2 s^2 >= 2 (s-1)^2, r even, a >= 1 for e >= 4.
B2: shrink 3(e-a-3) <= 2(e-3).
B3: independent W, D recurrences; W <= 2^e 4^D; D <= least j with 2^j (e-3) <= 3^j (tau-3);
    4^D <= 4 ((e-3)/(tau-3))^gamma  for 4 <= tau < e.
B4: counting limit of Proposition B' : sum log2(q!) over sorters >= log2(m!) is implied by W >= log2(m!)/log2(t)."""
import itertools, math
from functools import lru_cache

def pi(i, c, x):
    n = len(x)
    return '1'*i + '0' + '1'*c + '0' + x + '0' + '1'*((c+1)*n + 1)

def decode(y):
    i = y.index('0'); rest = y[i+1:]
    c = rest.index('0'); rest = rest[c+1:]
    L = len(y)
    if (L - i - c - 4) % (c + 2): return None
    n = (L - i - c - 4) // (c + 2)
    x = rest[:n]
    return (i, c, x) if i >= 1 and c >= 1 and pi(i, c, x) == y else None

seen = {}
cnt = 0
for i in range(1, 6):
    for c in range(1, 6):
        for n in range(0, 7):
            for bits in itertools.product('01', repeat=n):
                x = ''.join(bits); y = pi(i, c, x); cnt += 1
                assert len(y) == (c+2)*n + i + c + 4
                assert decode(y) == (i, c, x)
                assert y not in seen, (y, seen[y], (i, c, x))
                seen[y] = (i, c, x)
                assert c * max(n, 1) < len(y)
print(f'A1 ok: {cnt} triples, lengths match, injective, decoder recovers (i,c,x), space bound < length')

def a_of(e): return (e - 1) // 3
for e in range(4, 400):
    a = a_of(e); s = 2**a; r = 2**(e - a)
    assert a >= 1 and r % s == 0 and r >= 2*s*s >= 2*(s-1)**2 and r % 2 == 0
    assert 3*(e - a - 3) <= 2*(e - 3)
print('B1, B2 ok for 4 <= e < 400')

@lru_cache(None)
def base(tau, e): return e <= tau or e <= 3
@lru_cache(None)
def D(tau, e): return 0 if base(tau, e) else 1 + D(tau, e - a_of(e))
@lru_cache(None)
def W(tau, e):
    if base(tau, e): return 2**e
    a = a_of(e); s = 2**a
    return 3*s*W(tau, e-a) + (s-1)*W(tau, e-a) + 2*W(tau, e-a-1)
g = math.log(4) / math.log(1.5)
worst = 0
for e in range(5, 200):
    for tau in range(4, e):
        d = D(tau, e)
        j = next(j for j in range(0, 200) if 2**j*(e-3) <= 3**j*(tau-3))
        assert W(tau, e) <= 2**e * 4**d and d <= j
        assert 4**j <= 4*((e-3)/(tau-3))**g * (1 + 1e-9)
        worst = max(worst, W(tau, e) / (2**e * 4*((e-3)/(tau-3))**g))
print(f'B3 ok for 5 <= e < 200, 4 <= tau < e; max W / (2^e * 4R^gamma) = {worst:.3f}')
print('B3 spot values (tau,e)->W:', {(3,5): W(3,5), (3,6): W(3,6), (4,8): W(4,8), (6,12): W(6,12)}, 'D(3,8)=', D(3,8))

for e in (10, 20, 30):
    m = 2**e
    for tau in (4, 6, 8):
        if tau >= e: continue
        lim = math.lgamma(m+1)/math.log(2) / tau   # base sorters have <= 2^tau keys -> log2 t = tau
        assert W(tau, e) >= lim
print("B4 ok: the construction's W exceeds the B' counting limit in all sampled cases (consistency, not proof)")
