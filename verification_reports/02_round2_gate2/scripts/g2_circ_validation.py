#!/usr/bin/env python3
"""Gate 2 audit of circ.py (Round 1). Does NOT modify circ.py.

Usage: python3 -I g2_circ_validation.py <path-to-original-circ.py> <drat-trim binary> <workdir>

Builds three in-memory variants of circ.py from the original source text:
  strict : the original (`if q <= p`)
  fixed  : `if q < p`   (patch P-CIRC-1)
  norule : ordering constraint removed
For each variant it computes the smallest s with a circuit for a set of test functions.
Every SAT circuit is re-evaluated by an evaluator written here (not circ.eval_circuit).
For the `fixed` variant, every UNSAT answer is re-solved with CaDiCaL proof logging and
the DRAT proof is checked with drat-trim.
"""
import sys, os, json, time, itertools, subprocess, types, hashlib

src_path, drat_bin, work = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(work, exist_ok=True)
SRC = open(src_path).read()
print("circ.py sha256", hashlib.sha256(SRC.encode()).hexdigest())
OLD = "                if q <= p: cls.append([-sp, -sq])"
assert SRC.count(OLD) == 1
VARIANTS = {
    "strict": SRC,
    "fixed": SRC.replace(OLD, "                if q < p: cls.append([-sp, -sq])"),
    "norule": SRC.replace(OLD, "                pass"),
}

from pysat.solvers import Solver as _PySolver

class ProofSolver:
    """Drop-in for pysat Solver inside circ.find_circuit: logs CNF + DRAT and checks UNSAT."""
    counter = [0]
    log = []
    def __init__(self, name, bootstrap_with):
        self.cls = [list(c) for c in bootstrap_with]
        self.s = _PySolver(name="cadical153", bootstrap_with=self.cls, with_proof=True)
    def __enter__(self): return self
    def __exit__(self, *a): self.s.delete()
    def get_model(self): return self.s.get_model()
    def solve(self):
        ok = self.s.solve()
        if not ok:
            ProofSolver.counter[0] += 1
            k = ProofSolver.counter[0]
            nv = max(abs(l) for c in self.cls for l in c)
            cnf, prf = f"{work}/u{k}.cnf", f"{work}/u{k}.drat"
            with open(cnf, "w") as f:
                f.write(f"p cnf {nv} {len(self.cls)}\n")
                for c in self.cls: f.write(" ".join(map(str, c)) + " 0\n")
            with open(prf, "w") as f:
                for line in self.s.get_proof(): f.write(line + "\n")
            r = subprocess.run([drat_bin, cnf, prf], capture_output=True, text=True, timeout=600)
            verified = "s VERIFIED" in r.stdout
            ProofSolver.log.append(verified)
            os.remove(cnf); os.remove(prf)
            if not verified:
                raise RuntimeError("DRAT check failed:\n" + r.stdout[-2000:])
        return ok

def load(name, proof=False):
    m = types.ModuleType("circ_" + name)
    exec(compile(VARIANTS[name], "circ_" + name, "exec"), m.__dict__)
    if proof:
        m.Solver = ProofSolver
    return m

def my_eval(n, c, x):
    vals = [(x >> i) & 1 for i in range(n)]
    for (j, k), (o01, o10, o11) in c["gates"]:
        assert j < k < len(vals)
        a, b = vals[j], vals[k]
        vals.append(0 if (a, b) == (0, 0) else {(0, 1): o01, (1, 0): o10, (1, 1): o11}[(a, b)])
    return vals[-1] ^ int(c["neg"])

def smallest(mod, n, tt, symmetric, smax=12):
    if len(set(tt)) == 1: return 0
    for i in range(n):
        if all(tt[t] == ((t >> i) & 1) for t in range(1 << n)) or all(tt[t] == 1 - ((t >> i) & 1) for t in range(1 << n)):
            return 0
    for s in range(1, smax + 1):
        c = mod.find_circuit(n, tt, s, symmetric=symmetric)
        if c:
            assert all(my_eval(n, c, t) == tt[t] for t in range(1 << n)), "independent evaluation failed"
            return s
    return None

def tests():
    T = {}
    for n in (2, 3, 4):
        T[f"XOR_{n}"] = (n, [bin(t).count("1") % 2 for t in range(1 << n)], True)
        T[f"T2_{n}"] = (n, [int(bin(t).count("1") >= 2) for t in range(1 << n)], True)
    for v in itertools.product((0, 1), repeat=5):
        T["sym4_" + "".join(map(str, v))] = (4, [v[bin(t).count("1")] for t in range(16)], True)
    for f in range(256):
        T[f"f3_{f:03d}"] = (3, [(f >> t) & 1 for t in range(8)], False)
    return T

out = {}
T = tests()
for name in ("strict", "fixed", "norule"):
    mod = load(name, proof=(name == "fixed"))
    t0 = time.time()
    out[name] = {k: smallest(mod, *v) for k, v in T.items()}
    print(f"{name}: {len(T)} functions in {time.time()-t0:.1f}s", flush=True)
print("DRAT-checked UNSAT answers (fixed variant):", len(ProofSolver.log), "all verified:", all(ProofSolver.log))
diff = {k: (out["strict"][k], out["fixed"][k], out["norule"][k]) for k in T
        if not (out["strict"][k] == out["fixed"][k] == out["norule"][k])}
print("functions where the three variants disagree:", diff)
summary = {
    "XOR/T2": {k: out["fixed"][k] for k in T if k.startswith(("XOR", "T2"))},
    "f3_histogram": {s: sum(1 for k in T if k.startswith("f3_") and out["fixed"][k] == s) for s in sorted({out["fixed"][k] for k in T if k.startswith("f3_")})},
    "sym4": {k[5:]: out["fixed"][k] for k in T if k.startswith("sym4_")},
}
print(json.dumps(summary))
json.dump({"results": out, "drat_checked": len(ProofSolver.log), "drat_all_verified": all(ProofSolver.log), "disagreements": diff}, open(f"{work}/../g2_circ_validation.json", "w"), indent=1)
