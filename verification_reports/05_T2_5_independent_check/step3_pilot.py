#!/usr/bin/env python3
"""Bounded, logged pilot for the exact B2 size of T2_n (open question Q2), with circ_fixed.py.

Document status: NEW WORK, AI-generated (Claude, claude.ai chat, 2026-12-30), not independently reviewed.
Claim IDs it can supply evidence for: LAB-Q2-00, LAB-Q2-01 (n = 5). Deterministic apart from solver timing.

Usage, from the repository root (the output folder must not exist yet):
  python3 -B verification_reports/05_T2_5_independent_check/step3_pilot.py \\
      --n 5 --sizes 1-9 --solvers glucose4 cadical153 --timeout 300 --out experiments/<date>_T2_5_pilot

Per (solver, s):
  1. A worker process builds the CNF with circ_fixed.py (read-only, SHA-256 checked; symmetric=True only after
     checking that T2_n is symmetric), writes it in python/t2_exact.py's DIMACS format (so hashes compare with
     the repository's runs), and solves it with PySAT and proof logging. The worker is killed at --timeout
     (coreutils `timeout`) -> UNKNOWN; its memory is capped (RLIMIT_AS), since PySAT keeps proofs in memory.
  2. SAT: the circuit is decoded and re-checked here with an evaluator written in this file, not circ's:
     input pairs, normalised non-degenerate tables, no dead gates, and all 2^n inputs.
  3. UNSAT: the proof is written to disk and checked against the CNF file on disk, by drat-trim if --drat-trim
     is given, otherwise by the self-written rup_check.py (read-only, SHA-256 checked), with --check-timeout.
  4. "C(T2_n) = s*" is printed only if s* is SAT-verified and EVERY s < s* is UNSAT with an accepted proof.
It stops at once if a SAT circuit fails the re-check, a proof is rejected, two solvers disagree, or a SAT
answer contradicts a lower bound the repository already proves.
"""
import argparse, hashlib, importlib.util, json, os, platform, re, resource, subprocess, sys, time

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CIRC = 'verification_reports/02b_round2_gate2_external/patches/circ_fixed.py'
CHECKER = 'verification_reports/02b_round2_gate2_external/scripts/rup_check.py'
# Lower bounds already proved in this repository (claims P2-02, P2-03, LAB-Q2-00). Used only as an alarm.
PROVED_LOWER = {2: 1, 3: 4, 4: 7, 5: 9}


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def recorded(rel):
    m = re.search(r'`' + re.escape(rel) + r'` ([0-9a-f]{64})', open(os.path.join(ROOT, 'research_manifest.md')).read())
    if not m:
        raise SystemExit(f'{rel}: no hash recorded in research_manifest.md')
    return m.group(1)


def load(rel, name):
    path = os.path.join(ROOT, rel)
    if sha(path) != recorded(rel):
        raise SystemExit(f'{rel}: SHA-256 differs from research_manifest.md; refusing to run')
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def t2(n):
    return [int(bin(t).count('1') >= 2) for t in range(1 << n)]


def var_ids(n, s):
    """Variable numbering of circ_fixed.find_circuit: per gate, selectors, 3 table bits, 2^n values."""
    cnt = 0; sel = []; op = []
    for i in range(s):
        d = {}
        for j in range(n + i):
            for k in range(j + 1, n + i):
                cnt += 1; d[(j, k)] = cnt
        sel.append(d); op.append([cnt + 1, cnt + 2, cnt + 3]); cnt += 3 + (1 << n)
    return sel, op


def capture_cnf(n, s):
    circ = load(CIRC, 'circ_fixed'); box = {}

    class Grab:
        def __init__(self, name=None, bootstrap_with=None, **kw): box['cls'] = [list(c) for c in bootstrap_with]
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def solve(self, *a, **k): return False
        def get_model(self): return None
    tt = t2(n)
    weights = {}
    for t, v in enumerate(tt):
        weights.setdefault(bin(t).count('1'), set()).add(v)
    assert all(len(v) == 1 for v in weights.values()), 'not symmetric: the first-gate rule would be unsound'
    circ.Solver = Grab
    circ.find_circuit(n, tt, s, symmetric=True)
    return box['cls']


def write_dimacs(path, cls):
    nv = max(abs(l) for c in cls for l in c)
    data = (f'p cnf {nv} {len(cls)}\n' + ''.join(' '.join(map(str, c)) + ' 0\n' for c in cls)).encode()
    open(path, 'wb').write(data)
    return nv, hashlib.sha256(data).hexdigest()


def read_dimacs(path):
    cls = []
    for line in open(path):
        if line[0] in 'cp':
            continue
        lits = [int(x) for x in line.split()]
        if lits and lits[-1] == 0:
            cls.append(lits[:-1])
    return cls


# ------------------------------------------------------------------ worker (one solve, run under `timeout`)
def worker(a):
    resource.setrlimit(resource.RLIMIT_AS, (a.mem_gb << 30, a.mem_gb << 30))
    from pysat.solvers import Solver
    tag = f'{a.solver}_s{a.s}'
    cnf = os.path.join(a.out, 'cnf', f'T2_{a.n}_s{a.s}.cnf')
    cls = capture_cnf(a.n, a.s)
    nv, h = write_dimacs(cnf + f'.{a.solver}.tmp', cls)
    os.replace(cnf + f'.{a.solver}.tmp', cnf)
    res = {'n': a.n, 's': a.s, 'solver': a.solver, 'vars': nv, 'clauses': len(cls), 'cnf_sha256': h}
    t0 = time.time()
    with Solver(name=a.solver, bootstrap_with=cls, with_proof=True) as S:
        ok = S.solve()
        res['solve_s'] = round(time.time() - t0, 2)
        if ok:
            m = {l for l in S.get_model() if l > 0}
            sel, op = var_ids(a.n, a.s); gates = []
            for i in range(a.s):
                pr = [p for p, v in sel[i].items() if v in m]
                gates.append([list(pr[0]) if len(pr) == 1 else pr, [int(v in m) for v in op[i]]])
            res['status'] = 'SAT'
            json.dump({'gates': gates, 'output_negated': t2(a.n)[0]}, open(os.path.join(a.out, 'circuits', tag + '.json'), 'w'))
        else:
            proof = S.get_proof() or []
            res['status'] = 'UNSAT'; res['proof_lines'] = len(proof)
            with open(os.path.join(a.out, 'proofs', tag + '.drat'), 'w') as f:
                f.writelines(l + '\n' for l in proof)
    json.dump(res, open(os.path.join(a.out, 'raw', tag + '.result.json'), 'w'))


def check_proof(rc, cnf, proof):
    """rup_check.py honours every deletion. MiniSat-family solvers (glucose4) delete clauses satisfied at the top
    level, including reasons of top-level units, so honouring them can reject a valid proof (found in this check's
    first control run). drat-trim ignores such deletions. Ignoring ALL deletions is also sound: the database then
    holds only original clauses and verified lemmas, a superset of the honoured one. So: honour first, else ignore."""
    ok, info = rc.check(cnf, proof)
    if ok:
        return True, 'deletions honoured: ' + info
    ok2, info2 = rc.check(cnf, [l for l in proof if not l.startswith('d')])
    if ok2:
        return True, 'deletions ignored (sound; honoured check said: ' + info[:60] + '): ' + info2
    return False, f'rejected with deletions honoured ({info}) and ignored ({info2})'


def checker_mode(a):
    rc = load(CHECKER, 'rup_check')
    ok, info = check_proof(rc, read_dimacs(a.cnf), [l.strip() for l in open(a.proof) if l.strip()])
    print(json.dumps({'ok': bool(ok), 'info': info}))


# ------------------------------------------------------------------ independent re-check of a SAT circuit
def recheck(n, gates, neg):
    tt = t2(n); s = len(gates); used = set()
    for i, (pair, (o01, o10, o11)) in enumerate(gates):
        if not (isinstance(pair, list) and len(pair) == 2 and 0 <= pair[0] < pair[1] < n + i):
            return False, f'gate {i}: bad input pair {pair}'
        T = (0, o01, o10, o11)
        if T in ((0, 0, 0, 0), (0, 0, 1, 1), (0, 1, 0, 1)):
            return False, f'gate {i}: degenerate table {T}'
        used.update(pair)
    if any(n + i not in used for i in range(s - 1)):
        return False, 'dead gate'
    for x in range(1 << n):
        v = [(x >> i) & 1 for i in range(n)]
        for (j, k), (o01, o10, o11) in gates:
            v.append((0, o01, o10, o11)[2 * v[j] + v[k]])
        if v[-1] ^ neg != tt[x]:
            return False, f'wrong value at input {x}'
    return True, f'correct on all {1 << n} inputs; structure valid'


# ------------------------------------------------------------------ orchestrator
def main(a):
    out = os.path.abspath(a.out)
    if os.path.exists(out):
        raise SystemExit(f'{out} exists; choose a new folder (runs are never overwritten)')
    for d in ('raw', 'cnf', 'proofs', 'circuits'):
        os.makedirs(os.path.join(out, d))
    me = os.path.abspath(__file__)
    lo, hi = (int(x) for x in a.sizes.split('-')) if '-' in a.sizes else (int(a.sizes),) * 2
    sizes = list(range(lo, hi + 1))
    now = lambda: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    open(os.path.join(out, 'command.txt'), 'w').write(
        f'# cwd: {os.getcwd()}\n# started {now()}\n' + ' '.join([sys.executable, '-B'] + sys.argv) + '\n')
    import pysat
    cpu = subprocess.run(['sh', '-c', "lscpu | grep 'Model name' | sed 's/  */ /g'"], capture_output=True, text=True).stdout.strip()
    open(os.path.join(out, 'environment.txt'), 'w').write('\n'.join([
        f'date_utc: {now()}', f'python: {platform.python_version()}', f'pysat: {pysat.__version__}',
        f'platform: {platform.platform()}', f'cpu: {cpu}', f'nproc: {os.cpu_count()}',
        f'circ_fixed.py sha256: {sha(os.path.join(ROOT, CIRC))}', f'rup_check.py sha256: {sha(os.path.join(ROOT, CHECKER))}',
        f'step3_pilot.py sha256: {sha(me)}', f'drat-trim: {a.drat_trim or "not used (rup_check.py)"}',
        f'limits: timeout {a.timeout} s per solve, check timeout {a.check_timeout} s, memory {a.mem_gb} GiB per worker']) + '\n')
    meta = open(os.path.join(out, 'meta.txt'), 'a', buffering=1)
    meta.write(f'start {now()}\n')
    verdict = {}; stop = None
    for s in sizes:
        verdict[s] = {}
        for solver in a.solvers:
            tag = f'{solver}_s{s}'; t0 = time.time(); st = now()
            cmd = ['timeout', '--kill-after=10', str(a.timeout), sys.executable, '-B', me, '--worker', '--n', str(a.n),
                   '--s', str(s), '--solver', solver, '--out', out, '--mem-gb', str(a.mem_gb)]
            with open(os.path.join(out, 'raw', tag + '.stdout'), 'w') as fo, open(os.path.join(out, 'raw', tag + '.stderr'), 'w') as fe:
                rc = subprocess.run(cmd, stdout=fo, stderr=fe).returncode
            rj = os.path.join(out, 'raw', tag + '.result.json')
            r = json.load(open(rj)) if os.path.exists(rj) else {}
            err = open(os.path.join(out, 'raw', tag + '.stderr')).read()
            if rc in (124, 137):
                v, info = 'UNKNOWN', f'no answer within {a.timeout} s (exit {rc})'
            elif rc != 0 and ('MemoryError' in err or 'bad_alloc' in err):
                v, info = 'UNKNOWN', f'memory cap of {a.mem_gb} GiB reached (exit {rc}); not evidence either way'
            elif rc != 0 or not r:
                v, info = 'ERROR', f'worker exit {rc}, result file {"present" if r else "missing"}; see raw/{tag}.stderr'
            elif r['status'] == 'SAT':
                c = json.load(open(os.path.join(out, 'circuits', tag + '.json')))
                good, info = recheck(a.n, c['gates'], c['output_negated'])
                v = 'SAT_VERIFIED' if good else 'SAT_REJECTED'
            else:
                cnf = os.path.join(out, 'cnf', f'T2_{a.n}_s{s}.cnf'); prf = os.path.join(out, 'proofs', tag + '.drat')
                if a.drat_trim:
                    p = subprocess.run(['timeout', str(a.check_timeout), a.drat_trim, cnf, prf, '-t', str(a.check_timeout)],
                                       capture_output=True, text=True)
                    ok = 's VERIFIED' in p.stdout; info = 'drat-trim: ' + ('s VERIFIED' if ok else (p.stdout[-200:] or f'exit {p.returncode}'))
                    timed = p.returncode == 124
                else:
                    p = subprocess.run(['timeout', str(a.check_timeout), sys.executable, '-B', me, '--check', '--cnf', cnf, '--proof', prf],
                                       capture_output=True, text=True)
                    timed = p.returncode == 124
                    ok = (not timed) and p.returncode == 0 and json.loads(p.stdout)['ok']
                    info = 'rup_check.py: ' + ('timeout' if timed else (json.loads(p.stdout)['info'] if p.returncode == 0 else p.stderr[-200:]))
                v = 'UNSAT_CERTIFIED' if ok else ('UNSAT_UNCHECKED' if timed else 'UNSAT_PROOF_REJECTED')
            verdict[s][solver] = v
            extra = f" vars={r.get('vars')} clauses={r.get('clauses')} cnf_sha256={r.get('cnf_sha256', '')[:16]} solve_s={r.get('solve_s')}"
            if 'proof_lines' in r:
                extra += f" proof_lines={r['proof_lines']}"
            meta.write(f'{tag} start {st} end {now()} exit {rc} wall {time.time() - t0:.1f}s -> {v}: {info};{extra}\n')
            print(f'{tag}: {v} ({info})', flush=True)
            if v in ('SAT_REJECTED', 'UNSAT_PROOF_REJECTED', 'ERROR'):
                stop = f'{tag}: {v}'
            if v == 'SAT_VERIFIED' and s < PROVED_LOWER.get(a.n, 0):
                stop = f'{tag}: SAT below the lower bound {PROVED_LOWER[a.n]} proved in this repository; investigate'
            if stop:
                break
        vs = set(verdict[s].values())
        if not stop and any(x.startswith('SAT') for x in vs) and any(x.startswith('UNSAT') for x in vs):
            stop = f's={s}: solvers disagree {verdict[s]}'
        if stop:
            break
    # ---------------------------------------------------------- what may be claimed
    status = {s: ('SAT' if 'SAT_VERIFIED' in d.values() else 'UNSAT' if 'UNSAT_CERTIFIED' in d.values() else 'OPEN')
              for s, d in verdict.items()}
    sat = [s for s, x in status.items() if x == 'SAT']
    lower = 0
    while status.get(lower + 1) == 'UNSAT':
        lower += 1
    lines = [f'T2_{a.n}: per-size status {status}']
    if stop:
        lines.append(f'STOPPED: {stop}. Nothing below may be cited until this is explained.')
    if sat:
        star = min(sat)
        missing = [x for x in range(1, star) if status.get(x) != 'UNSAT']
        lines.append(f'upper bound: C(T2_{a.n}) <= {star} (circuit re-checked)')
        lines.append(f'EXACT: C(T2_{a.n}) = {star} (every smaller size certified UNSAT)' if not missing and not stop
                     else f'not exact: sizes {missing} lack a certified UNSAT answer')
    if lower:
        lines.append(f'lower bound from this run: C(T2_{a.n}) >= {lower + 1} (sizes 1..{lower} certified UNSAT)')
    lines.append(f"certified UNSAT sizes: {[x for x, y in status.items() if y == 'UNSAT']}; open sizes: "
                 f"{[x for x, y in status.items() if y == 'OPEN']}; sizes not run: {[x for x in range(1, lo) ]}")
    meta.write(f'end {now()}\n' + '\n'.join(lines) + '\n')
    json.dump({'n': a.n, 'sizes': sizes, 'verdicts': verdict, 'status': status, 'stopped': stop, 'claims': lines},
              open(os.path.join(out, 'summary.json'), 'w'), indent=1)
    print('\n'.join(lines))


def selftest(a):
    """The two checks must be able to fail: corrupted circuits and a damaged proof must be rejected."""
    import copy, tempfile
    from pysat.solvers import Solver
    d = json.load(open(os.path.join(ROOT, 'experiments', '2026-12-30_T2_5_exact', 'T2_5_s10.json')))
    good = [[list(p), list(o)] for p, o in d['circuit']]
    cases = {'repo 10-gate T2_5 circuit': (good, True)}
    bad = copy.deepcopy(good); bad[-1][1][2] ^= 1; cases['last gate table changed'] = (bad, False)
    bad = copy.deepcopy(good); bad[-1][0] = [11, 12]; cases['gate 13 left dead'] = (bad, False)
    bad = copy.deepcopy(good); bad[4][1] = [0, 1, 1]; cases['gate 4 made degenerate'] = (bad, False)
    bad = copy.deepcopy(good); bad[2][0] = [4, 2]; cases['pair written in the wrong order'] = (bad, False)
    rows = []
    for name, (g, expect) in cases.items():
        ok, info = recheck(5, g, 0); rows.append((name, ok == expect, info))
    rc = load(CHECKER, 'rup_check')
    cls, cls7 = capture_cnf(4, 6), capture_cnf(4, 7)
    for solver in ('cadical153', 'glucose4'):
        with Solver(name=solver, bootstrap_with=cls, with_proof=True) as S:
            assert not S.solve(); proof = S.get_proof()
        lemmas = [l for l in proof if not l.startswith('d')]
        for name, (c, p, expect) in {f'{solver}: T2_4 s=6, full proof': (cls, proof, True),
                                     f'{solver}: same proof, last 60% of lemmas removed': (cls, lemmas[:len(lemmas) * 2 // 5], False),
                                     f'{solver}: same proof against the s=7 CNF (satisfiable)': (cls7, proof, False)}.items():
            ok, info = check_proof(rc, c, p); rows.append((name, bool(ok) == expect, info[:150]))
    for r in rows:
        print(f"{'PASS' if r[1] else 'FAIL'}  {r[0]}: {r[2]}")
    print('SELFTEST', 'PASS' if all(r[1] for r in rows) else 'FAIL')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=5); ap.add_argument('--sizes', default='7-9')
    ap.add_argument('--solvers', nargs='+', default=['glucose4', 'cadical153'])
    ap.add_argument('--timeout', type=float, default=300); ap.add_argument('--check-timeout', type=float, default=1800)
    ap.add_argument('--mem-gb', type=int, default=4); ap.add_argument('--drat-trim', default=None)
    ap.add_argument('--out'); ap.add_argument('--worker', action='store_true'); ap.add_argument('--check', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--s', type=int); ap.add_argument('--solver'); ap.add_argument('--cnf'); ap.add_argument('--proof')
    a = ap.parse_args()
    worker(a) if a.worker else checker_mode(a) if a.check else selftest(a) if a.selftest else main(a)
