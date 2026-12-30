#!/usr/bin/env python3
"""Gate 2 verification pass for the self-written DRAT checker (scripts/rup_check.py).
Part 1 (soundness): proofs of UNSAT formulas G are replayed on satisfiable sub-formulas F of G.
         A sound checker must reject every one of them.
Part 2 (independent cross-check): every CNF whose UNSAT answer was certified is re-solved by two
         other solvers (MiniSat 2.2, Glucose 4). This does not depend on rup_check.py at all."""
import sys, random, time, ast, json
sys.path.insert(0, '/home/claude/gate2/scripts')
sys.argv = [sys.argv[0], '/home/claude/gate2/work/pvnp', 'unused.json', '3000000']
from rup_check import check
import circ_unsat_certify as CU
import circ_fixed as C1, circ_norule as C2
from pysat.solvers import Solver
rng = random.Random(20261230)
out = open('/home/claude/gate2/verify/checker_soundness.out', 'w')
def log(*a):
    print(*a, file=out, flush=True)

# ---------- Part 1a: random planted 3-CNFs ----------
def planted(n, m):
    x = [rng.randrange(2) for _ in range(n)]
    cls = []
    while len(cls) < m:
        vs = rng.sample(range(1, n + 1), 3)
        c = [v if rng.random() < 0.5 else -v for v in vs]
        if any((l > 0) == bool(x[abs(l) - 1]) for l in c):
            cls.append(c)
    return cls
acc_sat = acc_unsat = 0; trials = 0
t0 = time.time()
for t in range(300):
    n = rng.choice([20, 30, 40]); F = planted(n, 4 * n); G = list(F)
    while True:
        vs = rng.sample(range(1, n + 1), 3); G.append([v if rng.random() < 0.5 else -v for v in vs])
        with Solver(name='minisat22', bootstrap_with=G) as s:
            if not s.solve(): break
    with Solver(name='minisat22', bootstrap_with=F) as s:
        assert s.solve() is True
    with Solver(name='cadical153', with_proof=True, bootstrap_with=G) as s:
        assert s.solve() is False; proof = s.get_proof()
    ok_F, _ = check(F, proof); ok_G, _ = check(G, proof)
    trials += 1; acc_sat += ok_F; acc_unsat += ok_G
log(f"[1a] random planted 3-CNF, {trials} trials ({time.time()-t0:.0f} s): proof of UNSAT G replayed on satisfiable F accepted {acc_sat} times (must be 0); accepted on G itself {acc_unsat}/{trials}")

# ---------- Part 1b: the real circuit-encoding CNFs, with clauses removed until satisfiable ----------
def sym(v): return lambda t: v[bin(t).count('1')]
def cnf_of(mod, n, vec, s, symflag):
    tt = [sym(vec)(t) for t in range(1 << n)]
    if tt[0] == 1: tt = [1 - b for b in tt]
    return CU.capture(mod, n, tt, s, symflag)
cases = [("T2_3 s=3", 3, [0,0,1,1], 3), ("T2_4 s=4", 4, [0,0,1,1,1], 4), ("T2_4 s=5", 4, [0,0,1,1,1], 5)]
for label, n, vec, s in cases:
    G = cnf_of(C1, n, vec, s, True)
    with Solver(name='cadical153', with_proof=True, bootstrap_with=G) as S:
        assert S.solve() is False; proof = S.get_proof()
    tested = rejected = 0
    for k in range(40):
        drop = set(rng.sample(range(len(G)), rng.choice([1, 2, 5, 20, 100])))
        F = [c for i, c in enumerate(G) if i not in drop]
        with Solver(name='minisat22', bootstrap_with=F) as S2:
            if not S2.solve(): continue          # still UNSAT: acceptance would be correct, skip
        tested += 1; ok, _ = check(F, proof); rejected += (not ok)
    log(f"[1b] {label}: {tested} satisfiable weakenings of the real CNF; proof rejected on {rejected}/{tested} (must be all)")

# ---------- Part 2: cross-solver agreement on every certified CNF ----------
rows = []
for f in ('circ_unsat_certify.out', 'circ_certify_sym4.out', 'circ_certify_smaller_sizes.out'):
    rows += [ast.literal_eval(l) for l in open('/home/claude/gate2/runs/' + f) if l.startswith('{') and 'result' in l]
vecs = {"T2_3": (3, [0,0,1,1]), "T2_4": (4, [0,0,1,1,1]), "XOR_4": (4, [0,1,0,1,0])}
agree = disagree = 0; t0 = time.time(); worst = 0
for r in rows:
    case = r['case']
    if case.startswith('sym4'):
        key = case.split()[1].rstrip(':'); n, vec = 4, [int(c) for c in key]
    else:
        name = case.split()[0].rstrip(':'); n, vec = vecs[name]
    mod = C1 if r['encoding'] == 'circ_fixed' else C2
    G = cnf_of(mod, n, vec, r['s'], r['symmetric'])
    assert len(G) == r['clauses'], (case, len(G), r['clauses'])
    res = []
    for name in ('minisat22', 'glucose4'):
        t1 = time.time()
        with Solver(name=name, bootstrap_with=G) as S:
            res.append(S.solve())
        worst = max(worst, time.time() - t1)
    if res == [False, False]: agree += 1
    else: disagree += 1; log("   DISAGREEMENT:", case, r['encoding'], r['symmetric'], res)
log(f"[2] {len(rows)} certified UNSAT CNFs rebuilt (clause counts identical to the certification runs); MiniSat 2.2 and Glucose 4 both UNSAT on {agree}, disagreement on {disagree}; slowest single solve {worst:.1f} s; total {time.time()-t0:.0f} s")
