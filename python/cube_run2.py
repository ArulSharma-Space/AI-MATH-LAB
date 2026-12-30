#!/usr/bin/env python3
"""Two-level cube-and-conquer (gate 1 and gate 2 input-pair selectors), for harder cases such as T2_6.
Cubes: [a, b] for every gate-1 selector a and gate-2 selector b; [a] + [-all gate-2 selectors] for each a;
[-all gate-1 selectors]. Every assignment satisfies at least one cube, so "all cubes UNSAT with a
drat-trim VERIFIED proof" implies the CNF is UNSAT. Numbering as in circ_gate2.find_circuit.
Usage: python3 -I cube_run2.py <cnf> <n> <outdir> <cadical> <drat-trim> <jobs> <timeout_s> [K | every:S]
With a sample argument only some cubes are run (a timing probe; proves nothing about the whole CNF)."""
import sys, os, json, time, subprocess, hashlib
from concurrent.futures import ThreadPoolExecutor
cnf, n, out, cad, drat, jobs, tmo = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], int(sys.argv[6]), int(sys.argv[7])
sample = sys.argv[8] if len(sys.argv) > 8 else None   # "K" = first K cubes, "every:S" = every S-th cube (timing probes only)
os.makedirs(out, exist_ok=True)
lines = open(cnf).read().splitlines(); hdr = lines[0].split(); nv, nc = int(hdr[2]), int(hdr[3]); body = "\n".join(lines[1:]) + "\n"
N = 1 << n
def block(i): g = n + i; return g * (g - 1) // 2 + 3 + N
start1 = block(0); sel1 = list(range(start1 + 1, start1 + 1 + (n + 1) * n // 2))
start2 = start1 + block(1); sel2 = list(range(start2 + 1, start2 + 1 + (n + 2) * (n + 1) // 2))
cubes = [[a, b] for a in sel1 for b in sel2] + [[a] + [-b for b in sel2] for a in sel1] + [[-a for a in sel1]]
todo = list(range(len(cubes)))
if sample: todo = todo[::int(sample[6:])] if sample.startswith("every:") else todo[:int(sample)]
def run(i):
    cube = cubes[i]; cf, pf = f"{out}/c{i:04d}.cnf", f"{out}/c{i:04d}.drat"
    with open(cf, "w") as f:
        f.write(f"p cnf {nv} {nc + len(cube)}\n"); f.write(body); f.write("".join(f"{l} 0\n" for l in cube))
    t0 = time.time(); r = subprocess.run([cad, "-q", "-t", str(tmo), "--no-binary", cf, pf], capture_output=True, text=True)
    res = {"i": i, "cube": cube if len(cube) <= 2 else f"{cube[:1]} + {len(cube)-1} negations", "solve_wall_s": round(time.time() - t0, 1), "exit": r.returncode}
    if r.returncode == 20:
        t1 = time.time(); d = subprocess.run([drat, cf, pf, "-t", "100000"], capture_output=True, text=True)
        res["drat_wall_s"] = round(time.time() - t1, 1); res["drat"] = "VERIFIED" if "s VERIFIED" in d.stdout else "NOT VERIFIED"
    elif r.returncode == 10: res["drat"] = "SAT (cube satisfiable!)"
    else: res["drat"] = "TIMEOUT/UNKNOWN"
    for p in (cf, pf):
        if os.path.exists(p): os.remove(p)
    print(json.dumps(res), flush=True); return res
with ThreadPoolExecutor(jobs) as ex: results = list(ex.map(run, todo))
summary = {"cnf_sha256": hashlib.sha256(open(cnf, 'rb').read()).hexdigest(), "n": n, "cubes_total": len(cubes), "cubes_run": len(todo),
           "complete": len(todo) == len(cubes), "all_verified_unsat": all(r.get("drat") == "VERIFIED" for r in results), "results": results}
json.dump(summary, open(f"{out}/summary.json", "w"), indent=1)
print(("ALL %d CUBES VERIFIED UNSAT" % len(cubes)) if summary["complete"] and summary["all_verified_unsat"] else "PARTIAL OR NOT ALL VERIFIED")
