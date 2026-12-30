#!/usr/bin/env python3
"""
Experiment E2b: a family in P that is hard for resolution-based SAT solvers.

Planted 3-regular 3-XORSAT: n variables, n equations, every variable in exactly 3 equations,
right-hand sides chosen so a hidden assignment satisfies everything.  No variable can be peeled
off (no low-degree variables), so the whole instance is "core".  XOR constraints of this kind
are the classical hard case for resolution (Tseitin/Urquhart 1987, Ben-Sasson-Wigderson 2001).
Gaussian elimination solves them in polynomial time.
"""
import random
import time
from pysat.solvers import Solver

from e2_xorsat import gauss_solve, check, xor_to_cnf


def planted_regular(n, rng):
    while True:
        stubs = [v for v in range(n) for _ in range(3)]
        rng.shuffle(stubs)
        eqs = [tuple(stubs[3 * i:3 * i + 3]) for i in range(n)]
        if all(len(set(e)) == 3 for e in eqs):
            break
    xstar = [rng.randrange(2) for _ in range(n)]
    return [((a, b, c), xstar[a] ^ xstar[b] ^ xstar[c]) for a, b, c in eqs]


def main():
    rng = random.Random(7)
    print("Planted 3-regular 3-XORSAT (m = n)")
    print("      n   CDCL solved/5   median conflicts   median s   |  Gauss s (all 5)")
    for n in (30, 45, 60, 75, 90, 105, 120, 135, 150):
        confs, secs, wins, gsecs = [], [], 0, []
        for _ in range(5):
            eqs = planted_regular(n, rng)
            t0 = time.time(); x = gauss_solve(n, eqs); gsecs.append(time.time() - t0)
            assert x is not None and check(eqs, x)
            with Solver(name="minisat22", bootstrap_with=xor_to_cnf(eqs)) as s:
                s.conf_budget(20_000_000)
                t0 = time.time(); res = s.solve_limited(); dt = time.time() - t0
                st = s.accum_stats()
            wins += res is True
            confs.append(st.get("conflicts", 0)); secs.append(dt)
        confs.sort(); secs.sort()
        print(f"  {n:6d}   {wins:5d}/5   {confs[2]:16d}   {secs[2]:8.2f}   |  {max(gsecs):.4f}", flush=True)
        if secs[2] > 150:
            break


if __name__ == "__main__":
    main()
