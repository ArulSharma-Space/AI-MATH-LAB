#!/usr/bin/env python3
"""AI-MATH-LAB experiment driver: exact B2 circuit size of T2_n = [x_1+...+x_n >= 2] (Q2).
Claim IDs supported: LAB-Q2-01 (C(T2_5)), LAB-Q2-02 (C(T2_6)).
Uses python/circ_gate2.py (= verification_reports/02_round2_gate2/patches/circ.py.gate2, byte-identical; patches P-CIRC-1, P-CIRC-2)
ONLY to build the CNF for (T2_n, s). The CNF is then solved by an external CaDiCaL binary with DRAT
proof output; UNSAT is accepted only if drat-trim prints "s VERIFIED". SAT models are decoded and the
circuit is re-checked by an independent evaluator written here.
Usage: python3 -I t2_exact.py <n> <s> <outdir> <cadical> <drat-trim> <timeout_s>
Deterministic: no randomness."""
import sys, os, json, time, subprocess, importlib.util, hashlib
n, s, out, cad, drat, tmo = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], int(sys.argv[6])
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("circ", os.path.join(here, "circ_gate2.py"))
circ = importlib.util.module_from_spec(spec); spec.loader.exec_module(circ)
captured = {}
class Capture:
    def __init__(self, name, bootstrap_with): captured['cls'] = [list(c) for c in bootstrap_with]
    def __enter__(self): return self
    def __exit__(self, *a): pass
    def solve(self): raise StopIteration
circ.Solver = Capture
tt = [int(bin(t).count('1') >= 2) for t in range(1 << n)]
try: circ.find_circuit(n, tt, s, symmetric=True)
except StopIteration: pass
cls = captured['cls']; nv = max(abs(l) for c in cls for l in c)
os.makedirs(out, exist_ok=True)
tag = f"T2_{n}_s{s}"; cnf = f"{out}/{tag}.cnf"; prf = f"{out}/{tag}.drat"
with open(cnf, "w") as f:
    f.write(f"p cnf {nv} {len(cls)}\n")
    for c in cls: f.write(" ".join(map(str, c)) + " 0\n")
res = {"n": n, "s": s, "vars": nv, "clauses": len(cls), "cnf_sha256": hashlib.sha256(open(cnf,'rb').read()).hexdigest()}
t0 = time.time()
r = subprocess.run([cad, "-q", "-t", str(tmo), "--no-binary", cnf, prf], capture_output=True, text=True)
res["solve_wall_s"] = round(time.time() - t0, 1)
st = [l for l in r.stdout.splitlines() if l.startswith("s ")]
res["solver_status"] = st[0] if st else f"no status (exit {r.returncode})"
if r.returncode == 20:
    t1 = time.time()
    d = subprocess.run([drat, cnf, prf, "-t", "100000"], capture_output=True, text=True)
    res["drat_wall_s"] = round(time.time() - t1, 1)
    res["drat"] = "VERIFIED" if "s VERIFIED" in d.stdout else "NOT VERIFIED: " + d.stdout[-500:]
    res["drat_bytes"] = os.path.getsize(prf)
elif r.returncode == 10:
    lits = set(int(x) for l in r.stdout.splitlines() if l.startswith("v ") for x in l[2:].split() if int(x) > 0)
    # decode with the same variable numbering as circ_gate2.find_circuit (sel, op, val per gate in order)
    cnt = 0; gates = []
    for i in range(s):
        g = n + i
        pairs = [(j, k) for j in range(g) for k in range(j + 1, g)]
        selv = {p: cnt + 1 + idx for idx, p in enumerate(pairs)}; cnt += len(pairs)
        opv = [cnt + 1, cnt + 2, cnt + 3]; cnt += 3 + (1 << n)
        jk = [p for p, v in selv.items() if v in lits]; assert len(jk) == 1
        gates.append([list(jk[0]), [int(v in lits) for v in opv]])
    def ev(x):
        vals = [(x >> i) & 1 for i in range(n)]
        for (j, k), (o01, o10, o11) in gates:
            a, b = vals[j], vals[k]; vals.append([0, o01, o10, o11][2 * a + b])
        return vals[-1]
    neg = tt[0] == 1
    ok = all((ev(x) ^ neg) == tt[x] for x in range(1 << n))
    res["circuit"] = gates; res["output_negated"] = neg; res["independent_check"] = "PASS" if ok else "FAIL"
    os.remove(prf)
if r.returncode != 10 and os.path.exists(prf) and res.get("drat") == "VERIFIED":
    subprocess.run(["xz", "-9", "-f", prf]); subprocess.run(["xz", "-9", "-f", cnf])
elif os.path.exists(prf): os.remove(prf)
json.dump(res, open(f"{out}/{tag}.json", "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "circuit"}))
