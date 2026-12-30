#!/usr/bin/env python3
"""Resumable cube-and-conquer (depth 1 or 2 on the gate-1 / gate-2 input-pair selectors).
Same cube cover as cube_run.py (depth 1) and cube_run2.py (depth 2); see their docstrings for why the cubes
cover every assignment. Each finished cube is appended as one JSON line to <results.jsonl>, which should live on
persistent storage; on restart, cubes already recorded as UNSAT+VERIFIED (or SAT) are skipped, and TIMEOUT cubes are retried.
Proof files go to a scratch dir and are deleted after checking.
Usage: python3 -I cube_resume.py <cnf> <n> <depth 1|2> <results.jsonl> <scratch> <cadical> <drat-trim> <jobs> <timeout_s>
Exit status 0 = all cubes VERIFIED UNSAT; 1 = some cube SAT; 2 = unfinished (timeouts or not yet run)."""
import sys, os, json, time, subprocess, hashlib, threading
from concurrent.futures import ThreadPoolExecutor
cnf, n, depth, resf, scratch, cad, drat, jobs, tmo = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6], sys.argv[7], int(sys.argv[8]), int(sys.argv[9])
os.makedirs(scratch, exist_ok=True)
raw = open(cnf, 'rb').read(); sha = hashlib.sha256(raw).hexdigest()
lines = raw.decode().splitlines(); hdr = lines[0].split(); nv, nc = int(hdr[2]), int(hdr[3]); body = "\n".join(lines[1:]) + "\n"
N = 1 << n
def block(i): g = n + i; return g * (g - 1) // 2 + 3 + N
s1 = block(0); sel1 = list(range(s1 + 1, s1 + 1 + (n + 1) * n // 2))
if depth == 1:
    cubes = [[a] for a in sel1] + [[-a for a in sel1]]
else:
    s2 = s1 + block(1); sel2 = list(range(s2 + 1, s2 + 1 + (n + 2) * (n + 1) // 2))
    cubes = [[a, b] for a in sel1 for b in sel2] + [[a] + [-b for b in sel2] for a in sel1] + [[-a for a in sel1]]
done = {}
if os.path.exists(resf):
    for l in open(resf):
        r = json.loads(l)
        if r["cnf_sha256"] == sha and r["depth"] == depth and r["status"] in ("VERIFIED", "SAT"): done[r["i"]] = r
lock = threading.Lock()
def run(i):
    cube = cubes[i]; cf, pf = f"{scratch}/c{i:04d}.cnf", f"{scratch}/c{i:04d}.drat"
    with open(cf, "w") as f:
        f.write(f"p cnf {nv} {nc + len(cube)}\n"); f.write(body); f.write("".join(f"{l} 0\n" for l in cube))
    t0 = time.time(); r = subprocess.run([cad, "-q", "-t", str(tmo), "--no-binary", cf, pf], capture_output=True, text=True)
    rec = {"cnf_sha256": sha, "depth": depth, "i": i, "cube": cube, "solve_wall_s": round(time.time() - t0, 1), "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    if r.returncode == 20:
        t1 = time.time(); d = subprocess.run([drat, cf, pf, "-t", "100000"], capture_output=True, text=True)
        rec["drat_wall_s"] = round(time.time() - t1, 1); rec["status"] = "VERIFIED" if "s VERIFIED" in d.stdout else "NOT_VERIFIED"
    elif r.returncode == 10: rec["status"] = "SAT"
    else: rec["status"] = "TIMEOUT"
    for p in (cf, pf):
        if os.path.exists(p): os.remove(p)
    with lock:
        with open(resf, "a") as f: f.write(json.dumps(rec) + "\n")
    print(json.dumps({k: rec[k] for k in ("i", "status", "solve_wall_s")}), flush=True); return rec
todo = [i for i in range(len(cubes)) if i not in done]
print(f"{len(cubes)} cubes, {len(done)} already finished, {len(todo)} to run", flush=True)
with ThreadPoolExecutor(jobs) as ex: new = list(ex.map(run, todo))
allr = list(done.values()) + new
if any(r["status"] == "SAT" for r in allr): print("SOME CUBE SAT"); sys.exit(1)
if len([r for r in allr if r["status"] == "VERIFIED"]) == len(cubes): print(f"ALL {len(cubes)} CUBES VERIFIED UNSAT"); sys.exit(0)
print("UNFINISHED"); sys.exit(2)
