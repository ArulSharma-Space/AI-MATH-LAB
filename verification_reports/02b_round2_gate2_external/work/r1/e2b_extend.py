import random, time
from pysat.solvers import Solver
from e2_xorsat import gauss_solve, check, xor_to_cnf
from e2b_regular_xorsat import planted_regular
rng = random.Random(11)
print("      n   CDCL solved/5   median conflicts   median s   |  Gauss s (all 5)")
for n in (165, 180, 195, 210, 225, 240):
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
    if secs[2] > 60:
        break
