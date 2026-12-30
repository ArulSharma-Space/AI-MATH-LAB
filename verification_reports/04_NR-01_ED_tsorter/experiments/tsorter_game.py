#!/usr/bin/env python3
"""NR-01 bounded check. For small m and t, compute EXACTLY the minimum worst-case number of
adaptive t-sorter queries needed to decide Element Distinctness on m keys, by exhaustive game
search, and compare with the lemma's bound ceil(log2(m!)/log2(t!)).

Model: keys from a totally ordered domain with >= m values. Only the weak order of the keys
matters, so an input is represented by its dense rank vector (ordered set partition).
A query is a set S of positions with 2 <= |S| <= t; the answer is the weak order on S.
ED(x) = 1 iff all ranks are distinct. A finite check only: no asymptotic claim follows."""
import itertools, math, sys
from functools import lru_cache

def dense(v):
    r = {x: i for i, x in enumerate(sorted(set(v)))}
    return tuple(r[x] for x in v)

def solve(m, t):
    states = sorted({dense(v) for v in itertools.product(range(m), repeat=m)})
    ed = {s: len(set(s)) == m for s in states}
    queries = [S for k in range(2, t + 1) for S in itertools.combinations(range(m), k)]
    idx = {s: i for i, s in enumerate(states)}
    # precompute answer of each query on each state
    ans = [[dense(tuple(s[i] for i in S)) for s in states] for S in queries]

    @lru_cache(maxsize=None)
    def can(K, d):  # K: frozenset of state indices; can we decide ED within d queries?
        vals = {ed[states[i]] for i in K}
        if len(vals) <= 1:
            return True
        if d == 0:
            return False
        for q in range(len(queries)):
            parts = {}
            for i in K:
                parts.setdefault(ans[q][i], []).append(i)
            if len(parts) == 1:
                continue
            if all(can(frozenset(p), d - 1) for p in parts.values()):
                return True
        return False

    full = frozenset(range(len(states)))
    d = 0
    while not can(full, d):
        d += 1
    return d, len(states), len(queries)

if __name__ == "__main__":
    print("m t | weak orders | queries | exact optimum | lemma bound ceil(log2 m!/log2 t!) | optimum >= bound?")
    for m, t in [(2, 2), (3, 2), (3, 3), (4, 2), (4, 3), (4, 4), (5, 3), (5, 4), (5, 5), (5, 2)]:
        d, ns, nq = solve(m, t)
        bound = math.ceil(math.log2(math.factorial(m)) / math.log2(math.factorial(t)) - 1e-12)
        print(f"{m} {t} | {ns:5d} | {nq:3d} | {d} | {bound} | {d >= bound}", flush=True)
