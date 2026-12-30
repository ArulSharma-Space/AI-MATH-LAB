"""Round 2 audit: fast independent checks (no SAT solver needed). Run: python3 audit_checks.py /path/to/pvnp
1. Re-evaluate the 21-gate T2_9 circuit parsed from PvNP.lean on all 512 inputs and check gate order.
2. Check grid.py sizes against the Result B formula 2n + 2r + 2k - 9 <= 2n + 4*ceil(sqrt n) - 9 and against 3n - 5.
3. Show that Round 1's strict ordering constraint in circ.py rejects every ordering of a valid 4-gate T2_3 circuit."""
import sys, re, math, itertools, os
d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
src = open(os.path.join(d, 'PvNP.lean')).read()
body = src[src.index('def t2Circuit9'):src.index('def popcount')]
gates = re.findall(r'⟨\.(\w+), \(\.(\w+) (\d+)\), \(\.(\w+) (\d+)\)⟩', body)
assert len(gates) == 21
for i, (op, ta, a, tb, b) in enumerate(gates):
    for t, v in ((ta, a), (tb, b)):
        assert t == 'inp' or int(v) < i, 'gate reads a later gate'
def ev(x):
    vals = []
    for op, ta, a, tb, b in gates:
        f = lambda t, v: (x >> int(v)) & 1 if t == 'inp' else vals[int(v)]
        A, B = f(ta, a), f(tb, b); vals.append(A & B if op == 'and' else A | B)
    return vals[-1]
print('1. T2_9 circuit: 21 gates, ops', sorted(set(g[0] for g in gates)), 'correct on all 512 inputs:', all(ev(x) == (bin(x).count('1') >= 2) for x in range(512)))
sys.path.insert(0, d); import grid
print('2.  n  grid  formula(2n+2r+2k-9)  bound(2n+4k-9)  3n-5  2n-3')
for n in range(3, 21):
    k = math.ceil(math.sqrt(n)); r = math.ceil(n / k)
    G, out = grid.build(n, r)
    size = len(G); best = grid.best(n)[0]
    ok = all(grid.evaluate(G, out, x) == (bin(x).count('1') >= 2) for x in range(1 << n)) if n <= 16 else 'skipped'
    assert size == 2*n + 2*r + 2*k - 9 <= 2*n + 4*k - 9 and r >= 2
    print(f'   {n:2d}  {size:3d} (best rows {best:3d})  {2*n+2*r+2*k-9:3d}  {2*n+4*k-9:3d}  {3*n-5:3d}  {2*n-3:3d}  checked={ok}')
G = {'A': (0, 1), 'B': (0, 1), 'D': (2, 'A'), 'O': ('B', 'D')}   # A=x0|x1, B=x0&x1, D=A&x2, O=B|D  (= T2_3, 4 gates)
deps = {'A': [], 'B': [], 'D': ['A'], 'O': ['B', 'D']}
print('3. orderings of a valid 4-gate T2_3 circuit and the strict constraint (violations listed):')
for perm in itertools.permutations(G):
    pos = {g: i for i, g in enumerate(perm)}
    if any(pos[x] > pos[g] for g in G for x in deps[g]): continue
    idx = lambda v: v if isinstance(v, int) else 3 + pos[v]
    pr = [tuple(sorted(map(idx, G[g]))) for g in perm]
    print('  ', perm, 'violates at positions', [i for i in range(3) if (3 + i) not in pr[i + 1] and pr[i + 1] <= pr[i]])
