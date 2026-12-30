#!/usr/bin/env python3
"""
Experiment E2 (P vs NP attempt log, round 1): clustered solution space does not imply hardness.

Planted random 3-XORSAT with alpha = m/n = 0.9 equations per variable sits inside the clustered
(shattered, frozen) phase of random 3-XORSAT (clustering threshold ~0.818, satisfiability threshold ~0.918;
Mezard-Ricci-Tersenghi-Zecchina 2003, Ibrahimi-Kanoria-Kraning-Montanari 2012).  This is exactly the kind of
solution-space geometry that "geometry implies hardness" arguments (e.g. Deolalikar 2010) rely on.
Yet Gaussian elimination over GF(2) solves it in polynomial time.

We compare:
  * Gaussian elimination (polynomial time),
  * WalkSAT-style local search on the XOR equations (sensitive to the geometry),
  * a CDCL SAT solver on the standard CNF encoding (resolution-based).
"""
import random
import time
from pysat.solvers import Solver

ALPHA = 0.9


def planted_instance(n, alpha, rng):
    m = round(alpha * n)
    xstar = [rng.randrange(2) for _ in range(n)]
    eqs = []
    for _ in range(m):
        a, b, c = rng.sample(range(n), 3)
        eqs.append(((a, b, c), xstar[a] ^ xstar[b] ^ xstar[c]))
    return eqs, xstar


def check(eqs, x):
    return all((x[a] ^ x[b] ^ x[c]) == r for (a, b, c), r in eqs)


def gauss_solve(n, eqs):
    """Rows as Python ints: bits 0..n-1 = coefficients, bit n = right-hand side."""
    rows = []
    for (a, b, c), r in eqs:
        rows.append((1 << a) | (1 << b) | (1 << c) | (r << n))
    pivots = []  # (col, row)
    rank = 0
    for col in range(n):
        bit = 1 << col
        p = None
        for i in range(rank, len(rows)):
            if rows[i] & bit:
                p = i
                break
        if p is None:
            continue
        rows[rank], rows[p] = rows[p], rows[rank]
        pr = rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i] & bit:
                rows[i] ^= pr
        pivots.append(col)
        rank += 1
    mask = (1 << n) - 1
    for i in range(rank, len(rows)):
        if rows[i] & mask == 0 and rows[i] >> n:
            return None  # inconsistent
    x = [0] * n  # free variables = 0
    for i, col in enumerate(pivots):
        x[col] = (rows[i] >> n) & 1
    return x


def walksat_xor(n, eqs, max_flips, rng, noise=0.5):
    occ = [[] for _ in range(n)]
    for idx, ((a, b, c), _) in enumerate(eqs):
        occ[a].append(idx); occ[b].append(idx); occ[c].append(idx)
    x = [rng.randrange(2) for _ in range(n)]
    sat = [((x[a] ^ x[b] ^ x[c]) == r) for (a, b, c), r in eqs]
    unsat = set(i for i, s in enumerate(sat) if not s)
    for flips in range(max_flips):
        if not unsat:
            return True, flips
        e = rng.choice(tuple(unsat)) if len(unsat) < 64 else rng.sample(sorted(unsat), 1)[0]
        vars_ = eqs[e][0]
        if rng.random() < noise:
            v = rng.choice(vars_)
        else:
            # flipping v toggles every equation containing v: score = (#sat containing v) - (#unsat containing v)
            best, v = None, None
            for u in vars_:
                sc = sum(1 if sat[i] else -1 for i in occ[u])
                if best is None or sc < best:
                    best, v = sc, u
        x[v] ^= 1
        for i in occ[v]:
            sat[i] = not sat[i]
            if sat[i]:
                unsat.discard(i)
            else:
                unsat.add(i)
    return (not unsat), max_flips


def xor_to_cnf(eqs):
    cls = []
    for (a, b, c), r in eqs:
        va, vb, vc = a + 1, b + 1, c + 1
        for sa in (0, 1):
            for sb in (0, 1):
                for sc in (0, 1):
                    if (sa ^ sb ^ sc) != r:  # forbid this assignment
                        cls.append([(-1 if sa else 1) * va, (-1 if sb else 1) * vb, (-1 if sc else 1) * vc])
    return cls


def main():
    rng = random.Random(20261230)
    print(f"Planted random 3-XORSAT, alpha = {ALPHA}\n")

    print("A. Gaussian elimination over GF(2)")
    print("      n      m   seconds  solved")
    for n in (1000, 2000, 4000, 8000, 16000):
        eqs, _ = planted_instance(n, ALPHA, rng)
        t0 = time.time(); x = gauss_solve(n, eqs); dt = time.time() - t0
        print(f"  {n:6d} {len(eqs):6d} {dt:9.3f}  {x is not None and check(eqs, x)}", flush=True)

    print("\nB. WalkSAT-style local search on the equations (budget 2000*n flips, 10 instances each)")
    print("      n   solved/10   median flips when solved")
    for n in (25, 50, 100, 200, 400):
        wins, fl = 0, []
        for _ in range(10):
            eqs, _ = planted_instance(n, ALPHA, rng)
            ok, f = walksat_xor(n, eqs, 2000 * n, rng)
            wins += ok
            if ok:
                fl.append(f)
        med = sorted(fl)[len(fl) // 2] if fl else None
        print(f"  {n:6d}   {wins:5d}/10   {med}", flush=True)

    print("\nC. CDCL (minisat22) on the CNF encoding (4 clauses per equation), 5 instances each, budget 5e6 conflicts")
    print("      n   solved/5   median conflicts   median seconds")
    for n in (40, 60, 80, 100, 120, 140, 160):
        confs, secs, wins = [], [], 0
        for _ in range(5):
            eqs, _ = planted_instance(n, ALPHA, rng)
            with Solver(name="minisat22", bootstrap_with=xor_to_cnf(eqs)) as s:
                s.conf_budget(5_000_000)
                t0 = time.time(); res = s.solve_limited(); dt = time.time() - t0
                st = s.accum_stats()
            wins += res is True
            confs.append(st.get("conflicts", 0)); secs.append(dt)
        confs.sort(); secs.sort()
        print(f"  {n:6d}   {wins:4d}/5   {confs[2]:16d}   {secs[2]:14.2f}", flush=True)
        if secs[2] > 120:
            break


if __name__ == "__main__":
    main()
