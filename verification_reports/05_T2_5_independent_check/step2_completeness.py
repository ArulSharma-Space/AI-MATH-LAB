#!/usr/bin/env python3
"""T2_5 independent check, step 2: is the circ_fixed.py encoding complete for n = 5?

Document status: NEW WORK (audit), AI-generated (Claude, claude.ai chat, 2026-12-30), not independently reviewed.
Run from the repository root:
    python3 -B verification_reports/05_T2_5_independent_check/step2_completeness.py
It imports frozen files read-only, after checking their SHA-256 against the repository's own manifests.
Deterministic: random.Random(20261230).

Tests
  A  CNF identity: the CNFs certified in experiments/2026-12-30_T2_5_exact/ equal, byte for byte, the CNF
     that circ_fixed.py builds (and that python/circ_gate2.py builds).
  B  The exactly-one encoding (PySAT CardEnc, encoding=1) admits every one-hot assignment for every
     selector-list length used at n = 5, s <= 11, and rejects zero-hot and two-hot assignments.
  C  Completeness, falsification attempt: T2_5 circuits of four different structures, each rewritten many
     times (random variable permutation, topological order, input orientation, gate-output negations), are
     normalised by the procedure of the hand proof (REPORT.md, step 2). Each normalised circuit must
     (i) compute T2_5, (ii) satisfy the six constraints checked directly, (iii) be accepted by the real CNF
     when fixed by assumptions. Also 80 random circuits on 5 inputs (non-symmetric functions).
  D  Controls (the test can fail): the original strict rule (original/pvnp/circ.py) and two broken
     normalisers must be rejected where the constraint predicates say they should, and the CNF verdict
     must agree with the predicate verdict on every circuit tested.
"""
import hashlib, importlib.util, itertools, json, lzma, os, random, re, sys, time

sys.dont_write_bytecode = True
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'step2_completeness.out.json')
T0 = time.time()


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def expected_hash(rel):
    if rel.startswith('original/'):
        for line in open(os.path.join(ROOT, 'original', 'SHA256SUMS')):
            h, p = line.split(maxsplit=1)
            if os.path.normpath(p.strip().lstrip('*')) == os.path.normpath(rel[len('original/'):]):
                return h
    else:
        m = re.search(r'`' + re.escape(rel) + r'` ([0-9a-f]{64})', open(os.path.join(ROOT, 'research_manifest.md')).read())
        if m:
            return m.group(1)
    raise SystemExit(f'no recorded hash for {rel}')


def load(rel, name):
    path = os.path.join(ROOT, rel)
    h, e = sha(path), expected_hash(rel)
    if h != e:
        raise SystemExit(f'HASH MISMATCH {rel}: {h} != recorded {e}')
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    print(f'loaded {rel} sha256 {h[:16]} (matches recorded hash)')
    return mod


CF = load('verification_reports/02b_round2_gate2_external/patches/circ_fixed.py', 'circ_fixed')
CG = load('python/circ_gate2.py', 'circ_gate2')
CO = load('original/pvnp/circ.py', 'circ_original')
GR = load('original/pvnp/grid.py', 'grid_original')
from pysat.solvers import Solver
from pysat.card import CardEnc

N5 = 5
TT5 = [int(bin(t).count('1') >= 2) for t in range(1 << N5)]
rng = random.Random(20261230)
results = {}


def capture(mod, n, tt, s, symmetric):
    box = {}

    class Grab:
        def __init__(self, name=None, bootstrap_with=None, **kw):
            box['cls'] = [list(c) for c in bootstrap_with]
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def solve(self, *a, **k): return False
        def get_model(self): return None
    orig = mod.Solver; mod.Solver = Grab
    try:
        mod.find_circuit(n, tt, s, symmetric=symmetric)
    finally:
        mod.Solver = orig
    return box['cls']


def dimacs(cls):
    nv = max(abs(l) for c in cls for l in c)
    return (f'p cnf {nv} {len(cls)}\n' + ''.join(' '.join(map(str, c)) + ' 0\n' for c in cls)).encode()


def var_ids(n, s):
    cnt = 0; sel = []; op = []
    for i in range(s):
        d = {}
        for j in range(n + i):
            for k in range(j + 1, n + i):
                cnt += 1; d[(j, k)] = cnt
        sel.append(d); op.append([cnt + 1, cnt + 2, cnt + 3]); cnt += 3 + (1 << n)
    return sel, op


# ---------------------------------------------------------------- A. CNF identity
print('== A. CNF identity with the certified runs')
A = []
exp = os.path.join(ROOT, 'experiments', '2026-12-30_T2_5_exact')
for s in (7, 8, 9, 10):
    b1 = dimacs(capture(CF, N5, TT5, s, True)); b2 = dimacs(capture(CG, N5, TT5, s, True))
    row = {'s': s, 'circ_fixed_sha256': hashlib.sha256(b1).hexdigest(), 'circ_gate2_identical': b1 == b2}
    js = os.path.join(exp, f'T2_5_s{s}.json')
    if os.path.exists(js):
        row['recorded_sha256'] = json.load(open(js))['cnf_sha256']
        row['matches_recorded'] = row['circ_fixed_sha256'] == row['recorded_sha256']
    xz = os.path.join(exp, 'certificates', f'T2_5_s{s}.cnf.xz')
    if os.path.exists(xz):
        row['matches_repo_cnf_file'] = lzma.open(xz).read() == b1
    A.append(row); print('  ', row)
results['A_cnf_identity'] = A

# ---------------------------------------------------------------- B. exactly-one encoding
print('== B. exactly-one encoding (CardEnc.equals, encoding=1)')
B = []
for i in range(11):
    m = (N5 + i) * (N5 + i - 1) // 2
    enc = CardEnc.equals(lits=list(range(1, m + 1)), bound=1, top_id=m, encoding=1)
    with Solver(name='minisat22', bootstrap_with=enc.clauses) as S:
        onehot = all(S.solve(assumptions=[j if j == h else -j for j in range(1, m + 1)]) for h in range(1, m + 1))
        zero = S.solve(assumptions=[-j for j in range(1, m + 1)])
        pairs = rng.sample(list(itertools.combinations(range(1, m + 1), 2)), min(40, m * (m - 1) // 2))
        two = any(S.solve(assumptions=[a, b]) for a, b in pairs)
    B.append({'gate': i, 'list_length': m, 'every_one_hot_sat': onehot, 'zero_hot_unsat': not zero, 'two_hot_unsat': not two})
print('  ', 'all one-hot assignments satisfiable:', all(r['every_one_hot_sat'] for r in B),
      '| zero/two-hot rejected:', all(r['zero_hot_unsat'] and r['two_hot_unsat'] for r in B),
      '| lengths', [r['list_length'] for r in B])
results['B_exactly_one'] = B

# ---------------------------------------------------------------- circuits: representation and normalisation
# A circuit is (n, gates, out_neg). gates[i] = [u, v, T]: node n+i = T[2*val(u) + val(v)], u != v, u, v < n+i.
# Output = last gate XOR out_neg.


def evaluate(n, gates, out_neg, x):
    vals = [(x >> i) & 1 for i in range(n)]
    for u, v, T in gates:
        vals.append(T[2 * vals[u] + vals[v]])
    return vals[-1] ^ out_neg


def table_of(n, gates, out_neg):
    return [evaluate(n, gates, out_neg, x) for x in range(1 << n)]


def nondegenerate(T):
    return any(T[b] != T[2 + b] for b in (0, 1)) and any(T[2 * a] != T[2 * a + 1] for a in (0, 1))


def structural_ok(n, gates):
    s = len(gates)
    if any(u == v or not (0 <= u < n + i and 0 <= v < n + i) for i, (u, v, T) in enumerate(gates)):
        return False
    if not all(nondegenerate(T) for _, _, T in gates):
        return False
    used = {u for u, _, _ in gates} | {v for _, v, _ in gates}
    return all(n + i in used for i in range(s - 1))


def flip_slot(T, slot):
    return [T[2 * (1 - a) + b] if slot == 0 else T[2 * a + (1 - b)] for a in (0, 1) for b in (0, 1)]


def transpose(T):
    return [T[2 * b + a] for a in (0, 1) for b in (0, 1)]


def randomize(n, gates, out_neg, rng, permute_inputs):
    """A different but equivalent way of writing the same circuit."""
    g = [[u, v, list(T)] for u, v, T in gates]; s = len(g)
    for i in range(s):                                   # orientation
        if rng.random() < 0.5:
            g[i] = [g[i][1], g[i][0], transpose(g[i][2])]
    for i in range(s):                                   # negate a gate's output, compensate in successors
        if rng.random() < 0.5:
            g[i][2] = [1 - t for t in g[i][2]]
            for j in range(i + 1, s):
                for slot in (0, 1):
                    if g[j][slot] == n + i:
                        g[j][2] = flip_slot(g[j][2], slot)
            if i == s - 1:
                out_neg ^= 1
    if permute_inputs:                                   # relabel variables (only valid for symmetric f)
        pi = list(range(n)); rng.shuffle(pi)
        for row in g:
            for slot in (0, 1):
                if row[slot] < n:
                    row[slot] = pi[row[slot]]
    placed, order = set(), []                            # random topological order
    while len(order) < s:
        ready = [i for i in range(s) if i not in placed and all(x < n or (x - n) in placed for x in g[i][:2])]
        i = rng.choice(ready); placed.add(i); order.append(i)
    new_id = {n + old: n + new for new, old in enumerate(order)}
    ren = lambda x: x if x < n else new_id[x]
    return [[ren(g[i][0]), ren(g[i][1]), g[i][2]] for i in order], out_neg


def normalize(n, gates, out_neg, symmetric, do_sort=True, do_relabel=True):
    """The normalisation in the hand proof: (1) sort consecutive independent gates by input pair;
    (2) for symmetric f, relabel the first gate's inputs as x0, x1 and sort again; (3) orient each gate
    (smaller index first) and make g(0,0) = 0 by negating outputs, compensating in successors and the output flag."""
    g = [[u, v, list(T)] for u, v, T in gates]; s = len(g)
    assert structural_ok(n, g)
    pair = lambda i: tuple(sorted(g[i][:2]))

    def sort_gates():
        steps = 0
        changed = True
        while changed:
            changed = False
            for i in range(s - 1):
                if n + i not in g[i + 1][:2] and pair(i + 1) < pair(i):
                    a, b = n + i, n + i + 1
                    g[i], g[i + 1] = g[i + 1], g[i]
                    for j in range(i + 2, s):
                        for slot in (0, 1):
                            if g[j][slot] == a: g[j][slot] = b
                            elif g[j][slot] == b: g[j][slot] = a
                    changed = True; steps += 1
                    assert steps < 10 ** 6
    if do_sort:
        sort_gates()
    if symmetric and do_relabel:
        a, b = pair(0)
        assert a < n and b < n
        rest = [x for x in range(n) if x not in (a, b)]
        pi = {a: 0, b: 1, **{x: 2 + r for r, x in enumerate(rest)}}
        for row in g:
            for slot in (0, 1):
                if row[slot] < n:
                    row[slot] = pi[row[slot]]
        if do_sort:
            sort_gates()
            assert pair(0) == (0, 1)
    for i in range(s):
        u, v, T = g[i]
        if u > v:
            g[i] = [v, u, transpose(T)]
        if g[i][2][0] == 1:
            g[i][2] = [1 - t for t in g[i][2]]
            for j in range(i + 1, s):
                for slot in (0, 1):
                    if g[j][slot] == n + i:
                        g[j][2] = flip_slot(g[j][2], slot)
            if i == s - 1:
                out_neg ^= 1
    return g, out_neg


def violations(n, g, out_neg, symmetric, tt):
    """The six constraints of circ_fixed.py, checked directly (no SAT)."""
    s = len(g); bad = []
    if any(not (u < v < n + i) for i, (u, v, T) in enumerate(g)): bad.append('C1 pair order')
    if any(T[0] != 0 or not nondegenerate(T) for _, _, T in g): bad.append('C2 normalised, non-degenerate')
    if out_neg != tt[0]: bad.append('C3 output flag')
    used = {x for u, v, _ in g for x in (u, v)}
    if any(n + i not in used for i in range(s - 1)): bad.append('C4 dead gate')
    if any(n + i not in g[i + 1][:2] and tuple(g[i + 1][:2]) < tuple(g[i][:2]) for i in range(s - 1)): bad.append('C5 ordering')
    if symmetric and tuple(g[0][:2]) != (0, 1): bad.append('C6 first gate')
    return bad


class Forced:
    """Real CNF of a module, with a circuit fixed by assumptions on selector and gate-table variables."""
    def __init__(self, mod, n, tt, s, symmetric):
        self.n, self.s = n, s
        self.sel, self.op = var_ids(n, s)
        self.S = Solver(name='glucose4', bootstrap_with=capture(mod, n, tt, s, symmetric))

    def accepts(self, g):
        lits = []
        for i, (u, v, T) in enumerate(g):
            if (u, v) not in self.sel[i]:
                return False
            lits.append(self.sel[i][(u, v)])
            lits += [o if bit else -o for o, bit in zip(self.op[i], (T[1], T[2], T[3]))]
        return bool(self.S.solve(assumptions=lits))


def from_s10_json():
    d = json.load(open(os.path.join(exp, 'T2_5_s10.json')))
    return [[j, k, [0, o01, o10, o11]] for (j, k), (o01, o10, o11) in d['circuit']], int(d['output_negated'])


OR, AND, XOR = [0, 1, 1, 1], [0, 0, 0, 1], [0, 1, 1, 0]


def running_sum():
    g = [[0, 1, OR], [0, 1, AND]]; o, t = 5, 6
    for x in (2, 3, 4):
        g.append([o, x, AND]); a = 4 + len(g)
        g.append([t, a, OR]); t = 4 + len(g)
        if x != 4:
            g.append([o, x, OR]); o = 4 + len(g)
    return g, 0


def half_adders():
    g = [[0, 1, XOR], [0, 1, AND], [2, 3, XOR], [2, 3, AND],   # 5 p, 6 q, 7 r, 8 u
         [6, 8, OR], [5, 7, AND], [9, 10, OR],                 # 9 q|u, 10 p&r, 11 T2_4
         [5, 7, OR], [12, 4, AND], [11, 13, OR]]               # 12 p|r, 13 (p|r)&x4, 14 out
    return g, 0


def grid_circuit():
    G, out = GR.build(5, 2)
    node = lambda t: t[1] if t[0] == 'x' else 5 + t[1]
    g = [[node(a), node(b), OR if op == 'or' else AND] for op, a, b in G]
    assert out == ('g', len(G) - 1)
    return g, 0


families = {'F1 solver-found 10 gates (T2_5_s10.json)': from_s10_json(), 'F2 running sum, 10 gates': running_sum(),
            'F3 half adders, 10 gates': half_adders(), 'F4 grid.py build(5,2), 11 gates': grid_circuit()}

print('== C. completeness: normalise rewritten T2_5 circuits, then force them into the real CNF')
C = []
forced = {10: Forced(CF, N5, TT5, 10, True), 11: Forced(CF, N5, TT5, 11, True)}
strict10 = Forced(CO, N5, TT5, 10, True)
D = {'strict_rule_rejections': 0, 'strict_rule_tested': 0, 'nosort_rejections': 0, 'norelabel_rejections': 0,
     'mutant_tested': 0, 'cnf_vs_predicate_disagreements': 0, 'examples': []}
for name, (g0, neg0) in families.items():
    assert structural_ok(N5, g0) and table_of(N5, g0, neg0) == TT5, name
    s = len(g0); F = forced[s]; ok = 0; trials = 200
    for _ in range(trials):
        g1, n1 = randomize(N5, g0, neg0, rng, permute_inputs=True)
        assert table_of(N5, g1, n1) == TT5
        g2, n2 = normalize(N5, g1, n1, symmetric=True)
        good = table_of(N5, g2, n2) == TT5 and not violations(N5, g2, n2, True, TT5) and F.accepts(g2)
        ok += good
        if s == 10:                                        # controls
            D['strict_rule_tested'] += 1
            D['strict_rule_rejections'] += not strict10.accepts(g2)
            for kind, kw in (('nosort', dict(do_sort=False)), ('norelabel', dict(do_relabel=False))):
                g3, n3 = normalize(N5, g1, n1, symmetric=True, **kw)
                pred_ok = not violations(N5, g3, n3, True, TT5); cnf_ok = F.accepts(g3)
                D['mutant_tested'] += 1
                D[f'{kind}_rejections'] += not cnf_ok
                if pred_ok != cnf_ok:
                    D['cnf_vs_predicate_disagreements'] += 1
                    D['examples'].append({'kind': kind, 'gates': g3, 'pred_ok': pred_ok, 'cnf_ok': cnf_ok})
    C.append({'family': name, 'gates': s, 'rewrites': trials, 'all_three_checks_pass': ok})
    print(f'   {name}: {ok}/{trials} normalised rewrites pass (function, 6 constraints, CNF accepts)')

print('== C2. random circuits on 5 inputs (symmetric flag off, own CNF each)')
R = {'circuits': 0, 'pass': 0, 'sizes': {}}
fun10 = [T for T in itertools.product((0, 1), repeat=4) if nondegenerate(list(T))]
while R['circuits'] < 80:
    s = rng.randint(3, 8); g = []
    for i in range(s):
        u, v = rng.sample(range(N5 + i), 2)
        if i and rng.random() < 0.7:                      # bias towards reading recent gates
            u = N5 + i - 1
            v = rng.choice([x for x in range(N5 + i) if x != u])
        g.append([u, v, list(rng.choice(fun10))])
    if not structural_ok(N5, g):
        continue
    neg = rng.randint(0, 1); tt = table_of(N5, g, neg)
    g1, n1 = randomize(N5, g, neg, rng, permute_inputs=False)
    g2, n2 = normalize(N5, g1, n1, symmetric=False)
    good = table_of(N5, g2, n2) == tt and not violations(N5, g2, n2, False, tt) and Forced(CF, N5, tt, s, False).accepts(g2)
    R['circuits'] += 1; R['pass'] += good; R['sizes'][s] = R['sizes'].get(s, 0) + 1
print(f"   {R['pass']}/{R['circuits']} random circuits pass; sizes {dict(sorted(R['sizes'].items()))}")
results['C_completeness'] = C; results['C2_random'] = R

print('== D. controls: the test must be able to fail')
print(f"   original strict rule rejects {D['strict_rule_rejections']}/{D['strict_rule_tested']} correctly normalised 10-gate circuits")
print(f"   skipping the sort: CNF rejects {D['nosort_rejections']}/{D['mutant_tested'] // 2}; skipping the relabel: rejects {D['norelabel_rejections']}/{D['mutant_tested'] // 2}")
print(f"   CNF verdict vs direct constraint check, on all {D['mutant_tested']} control circuits: {D['cnf_vs_predicate_disagreements']} disagreements")
results['D_controls'] = D

print('== E. the cube split used for s = 9 (experiments/2026-12-30_T2_5_cubes/)')
sel9, _ = var_ids(N5, 9)
gate1 = sorted(sel9[1].values())
summ = json.load(open(os.path.join(ROOT, 'experiments', '2026-12-30_T2_5_cubes', 'summary.json')))
cubes = [r['cube'] for r in summ['results']]
expected_cubes = [[v] for v in gate1] + [[-v for v in gate1]]
with Solver(name='minisat22', bootstrap_with=[[-v] for v in gate1] + [gate1]) as S:   # "no cube holds"
    no_cube_holds = S.solve()
E = {'gate1_selector_vars': [gate1[0], gate1[-1], len(gate1)], 'cubes_are_exactly_these': cubes == expected_cubes,
     'every_assignment_in_some_cube': not no_cube_holds,
     'base_cnf_is_circ_fixed_s9': summ['cnf_sha256'] == next(r['circ_fixed_sha256'] for r in A if r['s'] == 9),
     'logged_verified': sum(r.get('drat') == 'VERIFIED' for r in summ['results']), 'cubes': len(cubes),
     'proofs_in_repo': False}
print('  ', E)
results['E_cube_cover'] = E

verdict = (E['cubes_are_exactly_these'] and E['every_assignment_in_some_cube'] and E['base_cnf_is_circ_fixed_s9']
           and E['logged_verified'] == E['cubes'] == 16 and gate1 == list(range(46, 61))
           and all(r.get('matches_recorded', True) and r.get('matches_repo_cnf_file', True) and r['circ_gate2_identical'] for r in A)
           and all(r['every_one_hot_sat'] and r['zero_hot_unsat'] and r['two_hot_unsat'] for r in B)
           and all(r['all_three_checks_pass'] == r['rewrites'] for r in C) and R['pass'] == R['circuits']
           and D['strict_rule_rejections'] > 0 and D['nosort_rejections'] > 0 and D['norelabel_rejections'] > 0
           and D['cnf_vs_predicate_disagreements'] == 0)
results['verdict'] = 'PASS' if verdict else 'FAIL'
results['wall_s'] = round(time.time() - T0, 1)
json.dump(results, open(OUT, 'w'), indent=1)
print(f"VERDICT: {results['verdict']}  (wall {results['wall_s']} s)")
