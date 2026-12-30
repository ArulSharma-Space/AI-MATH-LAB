#!/usr/bin/env python3
"""Gate 2 independent checks on Round 1 scripts (originals are imported read-only, never edited).
Usage: python3 g2_misc_checks.py <dir-with-copies-of-round1-scripts>"""
import sys, math, random, itertools
sys.path.insert(0, sys.argv[1])
sys.dont_write_bytecode = True

# ---------- (a) grid.py ----------
import grid
def ind_eval(G, out, x, n):
    vals = []
    def v(nd):
        if nd[0] == 'x': assert 0 <= nd[1] < n; return (x >> nd[1]) & 1
        assert nd[1] < len(vals); return vals[nd[1]]
    for op, a, b in G:
        assert op in ('or', 'and'); vals.append((v(a) | v(b)) if op == 'or' else (v(a) & v(b)))
    return v(out)
def dead(G, out):
    used = {out[1]} if out[0] == 'g' else set()
    for i in range(len(G) - 1, -1, -1):
        if i in used:
            for nd in G[i][1:]:
                if nd[0] == 'g': used.add(nd[1])
    return len(G) - len(used)
print("(a) grid.py: n, size, rows, dead gates, live size, 3n-5, ceil-bound 2n+4ceil(sqrt n)-9, independent check")
for n in range(2, 19):
    size, rows, G, out = grid.best(n)
    ok = all(ind_eval(G, out, x, n) == int(bin(x).count('1') >= 2) for x in range(1 << n))
    d = dead(G, out)
    print(f"   n={n:2d} size={size:3d} rows={rows} dead={d} live={size-d:3d} 3n-5={3*n-5:3d} bound={2*n+4*math.isqrt(n-1)+4-9 if n>1 else None:3d} ok={ok}")
# also: which rows-choices contain dead gates
print("   rows=1 choice: dead gates for n=2..8:", [dead(*grid.build(n, 1)) for n in range(2, 9)])

# ---------- (b) ed_local.py ----------
import ed_local as E
print("\n(b) ed_local.py fan-in targets vs actual fan-in (table [4] rows)")
for e in (20, 30, 40, 60):
    m = 1 << e; l = 2 * e; n = m * l; L = math.log2(n)
    targets = {"n^(1/2)": n ** 0.5, "n^(1/4)": n ** 0.25, "n^(1/8)": n ** 0.125,
               "2^sqrt(log n)": 2 ** math.sqrt(L), "(log n)^2": L ** 2}
    for label, T in targets.items():
        if label.startswith("n^"):
            frac = {"n^(1/2)": .5, "n^(1/4)": .25, "n^(1/8)": .125}[label]
            tau = max(3, math.floor(frac * L - math.log2(l)))
        elif label == "2^sqrt(log n)":
            tau = max(3, math.floor(math.sqrt(L) - math.log2(l)) if math.sqrt(L) > math.log2(l) + 3 else 3)
        else:
            tau = max(3, math.floor(2 * math.log2(L) - math.log2(l)))
        if tau >= e: continue
        _, k = E.ed_circuit_size(e, l, tau)
        print(f"   e={e} {label:>14}: target {T:12.4g}  tau={tau}  actual fan-in {k:10d}  "
              f"{'MEETS target' if k <= T else 'EXCEEDS target x%.1f' % (k / T)}  {'(tau<4: outside Prop B)' if tau < 4 else ''}")
print("   fan-in clamp: for tau<=3 the code uses base = 2^max(tau,3) keys, so fan-in = 8*l, e.g.",
      [(t, E.ed_circuit_size(8, 5, t)[1]) for t in (0, 1, 2, 3, 4, 5)])

def ed_test(e, l, tau, trials, rng):
    m = 1 << e
    C, kmax = E.build_ed_circuit(e, l, tau)
    agree = nd = 0
    for t in range(trials):
        if t % 2 == 0:
            keys = [rng.randrange(1 << l) for _ in range(m)]; i, j = rng.sample(range(m), 2); keys[j] = keys[i]
        else:
            keys = rng.sample(range(1 << l), m)
        xb = [(k >> (l - 1 - b)) & 1 for k in keys for b in range(l)]
        truth = int(len(set(keys)) == m); nd += truth
        agree += int(C.eval(xb)[-1] == truth)
    return len(C.gates), kmax, agree, nd
rng = random.Random(20261230)
print("\n(b2) m=64 test redone with keys long enough to be distinct (2^l >= m)")
for (e, l, tau) in [(6, 6, 3), (6, 7, 3), (6, 7, 4)]:
    g, k, a, nd = ed_test(e, l, tau, 200, rng)
    print(f"   m={1<<e} l={l} tau={tau}: gates={g} (formula {E.ed_circuit_size(e,l,tau)[0]}) fan-in {k}; agree {a}/200; distinct inputs {nd}, collision inputs {200-nd}")
print("   original [3] case m=64, l=4: 2^l =", 1 << 4, "< m = 64, so every input has a collision (pigeonhole)")

print("\n(b3) size bound with l > 1 (Round 1 checked l = 1 only)")
gamma = math.log(4) / math.log(1.5); worst = 0
for e in range(5, 60):
    for tau in range(4, e):
        for l in (e, 2 * e, 3 * e):
            m = 1 << e; g, _ = E.ed_circuit_size(e, l, tau)
            b = 4 * m * l * ((e - 3) / (tau - 3)) ** gamma + 2 * m
            assert g <= b, (e, tau, l); worst = max(worst, g / b)
print(f"   holds for 5<=e<60, 4<=tau<e, l in (e,2e,3e); max ratio {worst:.3f}")

# ---------- (c) e2 / e2b instance properties ----------
import e2_xorsat as X, e2b_regular_xorsat as R
def rank_gf2(n, eqs):
    rows = [(1 << a) | (1 << b) | (1 << c) for (a, b, c), _ in eqs]; r = 0
    for col in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i] >> col & 1), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> col & 1: rows[i] ^= rows[r]
        r += 1
    return r
print("\n(c) e2b_regular_xorsat.py instances (replaying rng = Random(7) exactly as main() does)")
rng = random.Random(7)
for n in (30, 45, 60, 75, 90, 105, 120, 135, 150):
    info = []
    for _ in range(5):
        eqs = R.planted_regular(n, rng)
        deg = [0] * n
        for (a, b, c), _ in eqs: deg[a] += 1; deg[b] += 1; deg[c] += 1
        assert all(d == 3 for d in deg) and all(len({a, b, c}) == 3 for (a, b, c), _ in eqs)
        dup = len(eqs) - len({tuple(sorted(e)) for e, _ in eqs})
        x = X.gauss_solve(n, eqs); assert x is not None and X.check(eqs, x)
        rk = rank_gf2(n, eqs); info.append((n - rk, dup))
    print(f"   n={n:3d}: 3-regular OK, no repeated variable; (log2 #solutions, duplicate equations) per instance = {info}")
print("\n(c2) e2_xorsat.py section A instances (rng = Random(20261230), first five draws)")
rng = random.Random(20261230)
for n in (1000, 2000, 4000):
    eqs, xs = X.planted_instance(n, X.ALPHA, rng)
    print(f"   n={n}: m={len(eqs)}, rank={rank_gf2(n, eqs)}, planted solution satisfies: {X.check(eqs, xs)}")

# ---------- (d) e1 encoding ----------
import e1_pigeonhole as P
print("\n(d) e1 PHP encoding: clause count (n+1) + n*C(n+1,2); brute-force UNSAT check for n<=3")
for n in range(1, 11):
    assert len(P.php(n)) == (n + 1) + n * math.comb(n + 1, 2)
for n in (1, 2, 3):
    cls = P.php(n); V = n * (n + 1)
    sat = any(all(any((l > 0) == bool(a >> (abs(l) - 1) & 1) for l in c) for c in cls) for a in range(1 << V))
    print(f"   n={n}: vars={V}, clauses={len(cls)}, satisfiable by brute force: {sat}")
print("   clause counts match formula for n=1..10")
