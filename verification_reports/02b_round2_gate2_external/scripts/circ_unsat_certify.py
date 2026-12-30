#!/usr/bin/env python3
"""
Gate 2: certify the UNSAT ("no circuit with s gates") answers behind the exact sizes, using the
CNF that circ_fixed.py (sound ordering rule) or circ_norule.py builds, a CaDiCaL 1.5.3 DRAT proof,
and the self-written checker rup_check.py. The original circ.py encoding is NOT certified here,
because its ordering rule is unsound (CODE-05): an UNSAT answer under it proves nothing.
"""
import json
import sys
import time

sys.path.insert(0, sys.argv[1])
import circ_fixed as C1
import circ_norule as C2
from pysat.solvers import Solver
from rup_check import check

MAX_PROOF_LINES = int(sys.argv[3]) if len(sys.argv) > 3 else 2_000_000


def sym(vec):
    return lambda t: vec[bin(t).count("1")]


def capture(mod, n, tt, s, symmetric):
    box = {}

    class Grab:
        def __init__(self, name=None, bootstrap_with=None, **kw):
            box["cls"] = [list(c) for c in bootstrap_with]
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def solve(self): return False
    orig = mod.Solver; mod.Solver = Grab
    try:
        mod.find_circuit(n, tt, s, symmetric=symmetric)
    finally:
        mod.Solver = orig
    return box["cls"]


def certify(label, mod, n, f, s, symmetric):
    tt = [f(t) for t in range(1 << n)]
    if tt[0] == 1:
        tt = [1 - b for b in tt]
    cnf = capture(mod, n, tt, s, symmetric)
    t0 = time.time()
    with Solver(name="cadical153", with_proof=True, bootstrap_with=cnf) as S:
        r = S.solve(); pr = S.get_proof() if r is False else None
    ts = round(time.time() - t0, 2)
    row = dict(case=label, encoding=mod.__name__, symmetric=symmetric, s=s, vars=max(abs(l) for c in cnf for l in c),
               clauses=len(cnf), solver="cadical153", result="UNSAT" if r is False else "SAT", solve_s=ts)
    if r is False:
        row["proof_lines"] = len(pr)
        if len(pr) > MAX_PROOF_LINES:
            row["certified"] = f"skipped (proof longer than {MAX_PROOF_LINES} lines)"
        else:
            t1 = time.time(); ok, info = check(cnf, pr)
            row["certified"] = ok; row["checker_info"] = info; row["check_s"] = round(time.time() - t1, 1)
    print(row, flush=True)
    return row


if __name__ == "__main__":
    cases = [
        ("T2_3 (= MAJ_3) needs > 3 gates", 3, sym([0, 0, 1, 1]), 3),
        ("XOR_4 needs > 2 gates", 4, sym([0, 1, 0, 1, 0]), 2),
        ("T2_4 needs > 6 gates", 4, sym([0, 0, 1, 1, 1]), 6),
    ]
    out = []
    for label, n, f, s in cases:
        for mod in (C1, C2):
            for symflag in ((True, False) if mod is C1 else (False,)):
                out.append(certify(label, mod, n, f, s, symflag))
    json.dump(out, open(sys.argv[2], "w"), indent=1)
