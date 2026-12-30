#!/usr/bin/env python3
"""Cube-and-conquer for one UNSAT question (claim LAB-Q2-01: no 9-gate circuit for T2_5).
Split: on the input-pair selector of gate 1 (gate index n+1). For each selector variable v
we solve  CNF ∧ (v)  and, as one extra cube,  CNF ∧ (¬v for all v).  These cubes cover every
assignment, so if every cube is UNSAT with a drat-trim VERIFIED proof, the CNF is UNSAT.
Variable numbering follows circ_gate2.find_circuit: per gate, sel vars (pairs of earlier nodes),
3 op vars, 2^n val vars, allocated gate by gate before any cardinality auxiliaries.
Usage: python3 -I cube_run.py <cnf> <n> <outdir> <cadical> <drat-trim> <jobs> <timeout_s>"""
import sys, os, json, time, subprocess, hashlib
from concurrent.futures import ThreadPoolExecutor
cnf, n, out, cad, drat, jobs, tmo = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], int(sys.argv[6]), int(sys.argv[7])
os.makedirs(out, exist_ok=True)
lines = open(cnf).read().splitlines()
hdr = lines[0].split(); nv, nc = int(hdr[2]), int(hdr[3]); body = lines[1:]
g0 = n * (n - 1) // 2 + 3 + (1 << n)            # size of gate 0's block
sel1 = list(range(g0 + 1, g0 + 1 + (n + 1) * n // 2))  # gate 1 selectors
cubes = [[v] for v in sel1] + [[-v for v in sel1]]
def run(i):
    cube = cubes[i]; tag = f"cube{i:02d}"
    cf, pf = f"{out}/{tag}.cnf", f"{out}/{tag}.drat"
    with open(cf, "w") as f:
        f.write(f"p cnf {nv} {nc + len(cube)}\n"); f.write("\n".join(body) + "\n")
        for l in cube: f.write(f"{l} 0\n")
    t0 = time.time()
    r = subprocess.run([cad, "-q", "-t", str(tmo), "--no-binary", cf, pf], capture_output=True, text=True)
    res = {"cube": cube, "solve_wall_s": round(time.time() - t0, 1), "exit": r.returncode}
    if r.returncode == 20:
        t1 = time.time()
        d = subprocess.run([drat, cf, pf, "-t", "100000"], capture_output=True, text=True)
        res["drat_wall_s"] = round(time.time() - t1, 1); res["drat"] = "VERIFIED" if "s VERIFIED" in d.stdout else "NOT VERIFIED"
        res["drat_bytes"] = os.path.getsize(pf)
    elif r.returncode == 10: res["drat"] = "SAT (cube satisfiable!)"
    else: res["drat"] = "TIMEOUT/UNKNOWN"
    for p in (cf, pf):
        if os.path.exists(p): os.remove(p)
    print(json.dumps(res), flush=True)
    return res
with ThreadPoolExecutor(jobs) as ex: results = list(ex.map(run, range(len(cubes))))
summary = {"cnf": cnf, "cnf_sha256": hashlib.sha256(open(cnf, 'rb').read()).hexdigest(), "n": n,
           "cubes": len(cubes), "all_verified_unsat": all(r.get("drat") == "VERIFIED" for r in results), "results": results}
json.dump(summary, open(f"{out}/summary.json", "w"), indent=1)
print("ALL CUBES VERIFIED UNSAT" if summary["all_verified_unsat"] else "NOT ALL CUBES VERIFIED")
