#!/usr/bin/env python3
"""
Experiment E1 (P vs NP attempt log, round 1): the pigeonhole wall for resolution-based SAT solving.

PHP(n): n+1 pigeons, n holes, every pigeon in some hole, no hole shared.  Unsatisfiable.
Haken (1985): every resolution refutation of PHP(n) has size 2^Omega(n).
CDCL solvers produce resolution refutations (each learned clause is a resolution consequence),
so their conflict counts must grow exponentially too.  We measure that growth.
"""
import math
import time
from pysat.solvers import Solver


def php(n):
    var = lambda i, j: i * n + j + 1  # pigeon i in hole j
    cls = [[var(i, j) for j in range(n)] for i in range(n + 1)]
    for j in range(n):
        for i in range(n + 1):
            for k in range(i + 1, n + 1):
                cls.append([-var(i, j), -var(k, j)])
    return cls


def run(name, n, budget):
    cls = php(n)
    with Solver(name=name, bootstrap_with=cls) as s:
        s.conf_budget(budget)
        t0 = time.time()
        res = s.solve_limited()
        dt = time.time() - t0
        st = s.accum_stats()
    return res, st.get("conflicts", 0), dt, len(cls)


def main():
    budget = 30_000_000
    print("solver      n  vars  clauses  result      conflicts     seconds")
    rows = []
    for name in ("minisat22", "glucose4"):
        for n in range(5, 14):
            res, conf, dt, ncl = run(name, n, budget)
            tag = {False: "UNSAT", True: "SAT??", None: "budget hit"}[res]
            print(f"{name:10s} {n:2d} {n*(n+1):5d} {ncl:8d}  {tag:10s} {conf:11d} {dt:11.2f}", flush=True)
            rows.append((name, n, conf, dt, res))
            if res is None or dt > 240:
                break
    # growth factor per extra hole (last three solved sizes, minisat)
    for name in ("minisat22", "glucose4"):
        solved = [(n, c) for (nm, n, c, dt, r) in rows if nm == name and r is False and c > 0]
        if len(solved) >= 4:
            ratios = [solved[i + 1][1] / solved[i][1] for i in range(len(solved) - 4, len(solved) - 1)]
            print(f"{name}: conflict ratio per extra hole over the last sizes: " + ", ".join(f"{r:.2f}" for r in ratios))


if __name__ == "__main__":
    main()
