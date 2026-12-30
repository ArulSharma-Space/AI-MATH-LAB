"""Explicit B2 circuit for T2_n (at least two of n inputs are 1), via the row/column grid trick.
Returns a gate list and checks it on every input. Gate ops: ('or',a,b) / ('and',a,b)."""
import math, sys

def t2_chain(G, xs):
    """Return (or_node, t2_node) computing OR and T2 of node list xs, appending gates to G. Needs len(xs)>=2.
    Cost 3k-5 for T2 alone when the final OR is unused (k=len(xs))."""
    def g(op, a, b): G.append((op, a, b)); return ('g', len(G) - 1)
    o = g('or', xs[0], xs[1]); t = g('and', xs[0], xs[1])
    for i, x in enumerate(xs[2:]):
        t = g('or', t, g('and', o, x))
        if i < len(xs) - 3: o = g('or', o, x)
    return t

def or_chain(G, xs):
    acc = xs[0]
    for x in xs[1:]: G.append(('or', acc, x)); acc = ('g', len(G) - 1)
    return acc

def t2_any(G, xs):
    if len(xs) == 1: return None
    if len(xs) == 2: G.append(('and', xs[0], xs[1])); return ('g', len(G)-1)
    return t2_chain(G, xs)

def build(n, rows):
    cols = math.ceil(n / rows)
    cells = [[('x', r * cols + c) for c in range(cols) if r * cols + c < n] for r in range(rows)]
    cells = [row for row in cells if row]
    G = []
    rowor = [or_chain(G, row) for row in cells]
    colsets = [[row[c] for row in cells if c < len(row)] for c in range(cols)]
    color = [or_chain(G, col) for col in colsets]
    a = t2_any(G, rowor); b = t2_any(G, color)
    outs = [v for v in (a, b) if v is not None]
    if len(outs) == 2: G.append(('or', outs[0], outs[1])); out = ('g', len(G)-1)
    else: out = outs[0]
    return G, out

def evaluate(G, out, x):
    vals = []
    def v(node): return (x >> node[1]) & 1 if node[0] == 'x' else vals[node[1]]
    for op, a, b in G: vals.append(v(a) | v(b) if op == 'or' else v(a) & v(b))
    return v(out)

def best(n):
    best = None
    for rows in range(1, n + 1):
        G, out = build(n, rows)
        if best is None or len(G) < best[0]: best = (len(G), rows, G, out)
    return best

if __name__ == '__main__':
    for n in range(2, int(sys.argv[1]) + 1):
        size, rows, G, out = best(n)
        ok = all(evaluate(G, out, x) == (bin(x).count('1') >= 2) for x in range(1 << n)) if n <= 20 else None
        print(f'n={n:3d} grid_size={size:4d} rows={rows:2d} 3n-5={3*n-5:4d} 2n+4ceil(sqrt(n))-9={2*n+4*math.isqrt(n-1)+4-9:4d} verified={ok}')
