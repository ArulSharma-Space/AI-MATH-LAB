#!/usr/bin/env python3
"""
Gate 2 audit driver for circ.py (original is imported read-only; variants are separate copies).

Variants (all in work/pvnp/):
  circ.py         original: forbids q <= p for adjacent independent gates (CODE-05)
  circ_fixed.py   Gate 2 patch: forbids q < p only (equal pairs allowed), timeout implemented
  circ_norule.py  ordering rule removed entirely (no symmetry breaking 1)

Outputs, per function and per s: SAT / UNSAT, time; every SAT circuit is re-evaluated by an
independent evaluator written here (bit-parallel truth tables, separate from circ.eval_circuit).

Also:
  [D1] CODE-05 demonstration: the 4-gate T2_3 circuit A=x0|x1, B=x0&x1, D=A&x2, out=B|D is
       forced (unit clauses) in each of its 3 topological orders; the original encoding rejects
       all three, the fixed encoding accepts at least one.
"""
import importlib
import itertools
import json
import sys
import time

sys.path.insert(0, sys.argv[1])
import circ as C0           # original
import circ_fixed as C1     # patched
import circ_norule as C2    # no ordering rule
from pysat.solvers import Solver

VARIANTS = {"original": C0, "fixed": C1, "norule": C2}


def tt_of(n, f):
    return [f(t) for t in range(1 << n)]


def indep_eval(n, circuit):
    """Independent evaluator: each wire is an integer bitmask over all 2^n inputs."""
    N = 1 << n
    full = (1 << N) - 1
    wires = []
    for i in range(n):
        m = 0
        for t in range(N):
            if (t >> i) & 1:
                m |= 1 << t
        wires.append(m)
    for (j, k), (o01, o10, o11) in circuit["gates"]:
        a, b = wires[j], wires[k]
        na, nb = full & ~a, full & ~b
        v = 0
        if o01: v |= na & b
        if o10: v |= a & nb
        if o11: v |= a & b
        wires.append(v)
    out = wires[-1]
    if circuit["neg"]:
        out = full & ~out
    return [(out >> t) & 1 for t in range(N)]


def trivial(tt, n):
    if len(set(tt)) == 1:
        return True
    for i in range(n):
        col = [(t >> i) & 1 for t in range(1 << n)]
        if tt == col or tt == [1 - c for c in col]:
            return True
    return False


def min_size(mod, n, tt, smax, symmetric):
    """Returns (size, log) where log lists (s, 'SAT'/'UNSAT', seconds)."""
    log = []
    if trivial(tt, n):
        return 0, log, None
    for s in range(1, smax + 1):
        t0 = time.time()
        c = mod.find_circuit(n, tt, s, symmetric=symmetric)
        dt = round(time.time() - t0, 2)
        log.append((s, "SAT" if c else "UNSAT", dt))
        if c:
            ok = indep_eval(n, c) == tt
            return s, log, ok
    return None, log, None


def sym(vec):
    return lambda t: vec[bin(t).count("1")]


def main():
    out = {}
    named = {
        "T2_2": (2, sym([0, 0, 1])), "T2_3": (3, sym([0, 0, 1, 1])), "T2_4": (4, sym([0, 0, 1, 1, 1])),
        "XOR_2": (2, sym([0, 1, 0])), "XOR_3": (3, sym([0, 1, 0, 1])), "XOR_4": (4, sym([0, 1, 0, 1, 0])),
        "MAJ_3": (3, sym([0, 0, 1, 1])),
    }
    print("== named functions: minimum size under each encoding (symmetric flag on and off)")
    for name, (n, f) in named.items():
        tt = tt_of(n, f)
        row = {}
        for vname, mod in VARIANTS.items():
            for symflag in (True, False):
                sz, log, ok = min_size(mod, n, tt, 10, symflag)
                row[f"{vname}/sym={symflag}"] = dict(size=sz, indep_eval_ok=ok, log=log)
        out[name] = row
        sizes = {k: v["size"] for k, v in row.items()}
        oks = {k: v["indep_eval_ok"] for k, v in row.items()}
        print(f"  {name}: sizes={sizes} indep_eval_ok={set(oks.values())}", flush=True)

    print("== all 32 symmetric functions of 4 inputs (value vector over weights 0..4), symmetric=True")
    sym4 = {}
    for vec in itertools.product((0, 1), repeat=5):
        tt = tt_of(4, sym(list(vec)))
        key = "".join(map(str, vec))
        row = {}
        for vname, mod in VARIANTS.items():
            sz, log, ok = min_size(mod, 4, tt, 9, True)
            row[vname] = dict(size=sz, indep_eval_ok=ok, unsat_times=[x[2] for x in log if x[1] == "UNSAT"])
        sym4[key] = row
        print(f"  {key}: " + ", ".join(f"{v}={row[v]['size']}" for v in VARIANTS) +
              f"  eval_ok={set(r['indep_eval_ok'] for r in row.values())}", flush=True)
    out["sym4"] = sym4
    sizes = {v: [sym4[k][v]["size"] for k in sym4] for v in VARIANTS}
    print("  max size per encoding:", {v: max(s) for v, s in sizes.items()},
          " identical across encodings:", sizes["original"] == sizes["fixed"] == sizes["norule"])

    print("== [D1] CODE-05: force the 4-gate T2_3 circuit in each topological order")
    out["D1"] = demo_code05()
    json.dump(out, open(sys.argv[2], "w"), indent=1)


def capture_clauses(mod, n, tt, s, symmetric=False):
    """Run mod.find_circuit but capture the CNF it builds (no solving)."""
    captured = {}

    class Grab:
        def __init__(self, name=None, bootstrap_with=None, **kw):
            captured["cls"] = [list(c) for c in bootstrap_with]
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def solve(self): return False
    orig = mod.Solver
    mod.Solver = Grab
    try:
        mod.find_circuit(n, tt, s, symmetric=symmetric)
    finally:
        mod.Solver = orig
    return captured["cls"]


def var_ids(n, s):
    """Replicates circ.find_circuit's variable numbering (selectors, ops, values per gate)."""
    cnt = 0; sel = []; op = []
    N = 1 << n
    for i in range(s):
        g = n + i
        d = {}
        for j in range(g):
            for k in range(j + 1, g):
                cnt += 1; d[(j, k)] = cnt
        sel.append(d)
        op.append([cnt + 1, cnt + 2, cnt + 3]); cnt += 3
        cnt += N
    return sel, op


def demo_code05():
    n, s = 3, 4
    tt = tt_of(3, sym([0, 0, 1, 1]))
    OR, AND = (1, 1, 1), (0, 0, 1)
    # gates as (name, op, inputs by name); inputs x0,x1,x2 are 0,1,2
    spec = {"A": (OR, ("x0", "x1")), "B": (AND, ("x0", "x1")), "D": (AND, ("A", "x2")), "out": (OR, ("B", "D"))}
    orders = [("A", "B", "D", "out"), ("A", "D", "B", "out"), ("B", "A", "D", "out")]
    sel, op = var_ids(n, s)
    res = []
    for order in orders:
        idx = {"x0": 0, "x1": 1, "x2": 2}
        for pos, g in enumerate(order):
            idx[g] = n + pos
        units = []
        pairs = []
        for pos, g in enumerate(order):
            o, (u, v) = spec[g]
            j, k = sorted((idx[u], idx[v]))
            pairs.append((j, k))
            units.append([sel[pos][(j, k)]])
            for b, lit in zip(o, op[pos]):
                units.append([lit if b else -lit])
        row = {"order": order, "pairs": pairs}
        for vname in ("original", "fixed", "norule"):
            cls = capture_clauses(VARIANTS[vname], n, tt, s)
            with Solver(name="cadical153", bootstrap_with=cls + units) as S:
                row[vname] = "SAT (circuit allowed)" if S.solve() else "UNSAT (circuit excluded)"
        res.append(row)
        print("  ", row, flush=True)
    return res


if __name__ == "__main__":
    main()
