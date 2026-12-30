#!/usr/bin/env python3
"""Part 1c: harder random instances so that the replayed proofs are non-trivial (not refuted by unit
propagation alone). Reports proof-length statistics so the test's strength is visible."""
import sys, random, time, statistics
sys.path.insert(0, '/home/claude/gate2/scripts')
from rup_check import check
from pysat.solvers import Solver
rng = random.Random(7)
def planted(n, m):
    x = [rng.randrange(2) for _ in range(n)]; cls = []
    while len(cls) < m:
        vs = rng.sample(range(1, n + 1), 3); c = [v if rng.random() < 0.5 else -v for v in vs]
        if any((l > 0) == bool(x[abs(l) - 1]) for l in c): cls.append(c)
    return cls
t0 = time.time(); acc_F = acc_G = 0; lens = []; trivial = 0; T = 0
while T < 150:
    n = rng.choice([60, 80, 100]); F = planted(n, int(4.0 * n)); G = list(F)
    extra = []
    while True:
        vs = rng.sample(range(1, n + 1), 3); extra.append([v if rng.random() < 0.5 else -v for v in vs])
        if len(extra) % 10: continue
        with Solver(name='minisat22', bootstrap_with=G + extra) as s:
            if not s.solve(): break
    G = G + extra
    with Solver(name='cadical153', with_proof=True, bootstrap_with=G) as s:
        assert s.solve() is False; proof = s.get_proof()
    adds = sum(1 for l in proof if not l.startswith('d'))
    if adds < 5: trivial += 1; continue           # skip near-trivial refutations
    T += 1; lens.append(adds)
    okF, infoF = check(F, proof); okG, _ = check(G, proof)
    acc_F += okF; acc_G += okG
    if okF: print('UNSOUND?', infoF, flush=True)
print(f"[1c] {T} non-trivial trials (n = 60-100; {trivial} near-trivial instances skipped), {time.time()-t0:.0f} s: "
      f"added lemmas per proof median {statistics.median(lens):.0f}, max {max(lens)}; "
      f"accepted on satisfiable F: {acc_F} (must be 0); accepted on UNSAT G: {acc_G}/{T}", flush=True)
