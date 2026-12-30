"""Exact Boolean circuit size over B2 (all binary gates) via SAT.
Gates are normalised (g(0,0)=0) and non-degenerate; the output may be negated,
which is WLOG for B2 circuit size (Knuth TAOCP 7.1.2; Kojevnikov-Kulikov-Yaroslavtsev 2009)."""
import itertools, sys, time
from pysat.solvers import Solver
from pysat.card import CardEnc

def find_circuit(n, tt, s, solver='cadical153', timeout=None, symmetric=False):
    """tt: list of 2^n bits, tt[t] = f(bits of t) with x_i = (t>>i)&1. Return circuit or None."""
    if tt[0] == 1: tt = [1-b for b in tt]; neg = True
    else: neg = False
    N = 1 << n
    cnt = [0]
    def nv(): cnt[0]+=1; return cnt[0]
    # selector sel[i][(j,k)] for gate i (index n+i) with inputs j<k < n+i
    sel = []; op = []; val = []
    cls = []
    for i in range(s):
        g = n + i
        pairs = {(j,k): nv() for j in range(g) for k in range(j+1, g)}
        sel.append(pairs)
        op.append([nv(), nv(), nv()])  # outputs on (0,1),(1,0),(1,1) for (a,b)=(x_j,x_k)
        val.append([nv() for _ in range(N)])
    for i in range(s):
        lits = list(sel[i].values())
        enc = CardEnc.equals(lits=lits, bound=1, top_id=cnt[0], encoding=1)
        cnt[0] = max(cnt[0], enc.nv); cls += enc.clauses
        o01, o10, o11 = op[i]
        # non-degenerate: not const 0, not x_j (o10=o11=1,o01=0 -> (a,b)->a), not x_k (o01=o11=1,o10=0)
        cls.append([o01, o10, o11])
        cls.append([o01, -o10, -o11])
        cls.append([-o01, o10, -o11])
    def lit_of(node, t, b):
        # literal stating node value at t equals b; inputs are constants
        if node < n:
            return None if ((t >> node) & 1) == b else False
        v = val[node-n][t]
        return v if b else -v
    for i in range(s):
        o = {(0,1): op[i][0], (1,0): op[i][1], (1,1): op[i][2]}
        for (j,k), sv in sel[i].items():
            for t in range(N):
                for a in (0,1):
                    for b in (0,1):
                        la = lit_of(j,t,a); lb = lit_of(k,t,b)
                        if la is False or lb is False: continue
                        pre = [-sv]
                        if la is not None: pre.append(-la)
                        if lb is not None: pre.append(-lb)
                        g = val[i][t]
                        if (a,b) == (0,0):
                            cls.append(pre + [-g])
                        else:
                            ov = o[(a,b)]
                            cls.append(pre + [-ov, g]); cls.append(pre + [ov, -g])
    # every gate except the last is used by a later gate (no dead gates)
    for i in range(s-1):
        g = n + i
        users = [sel[m][jk] for m in range(i+1, s) for jk in sel[m] if g in jk]
        cls.append(users)
    # symmetry breaking 1: topological-order normal form. If gate i+1 does not read gate i,
    # the two gates can be swapped, so require pair(i) < pair(i+1) lexicographically.
    for i in range(s-1):
        g = n + i
        for p, sp in sel[i].items():
            for q, sq in sel[i+1].items():
                if g in q: continue
                if q < p: cls.append([-sp, -sq])   # Gate 2 fix: was `q <= p` (CODE-05)
    # symmetry breaking 2: for a symmetric function the first gate reads two inputs; relabel them x0, x1.
    if symmetric and s >= 1:
        cls.append([sel[0][(0,1)]])
    # output
    for t in range(N):
        cls.append([val[s-1][t]] if tt[t] else [-val[s-1][t]])
    if timeout is None:
        with Solver(name=solver, bootstrap_with=cls) as S:
            ok = S.solve()
            model = S.get_model() if ok else None
    else:
        # Gate 2 fix (CODE-08): `timeout` was accepted but ignored. PySAT's CaDiCaL backends do not
        # support interrupt(), so the solve runs in a child process that is killed at the limit.
        import multiprocessing as mp
        def _work(conn):
            with Solver(name=solver, bootstrap_with=cls) as S:
                r = S.solve()
                conn.send((r, S.get_model() if r else None))
        ctx = mp.get_context('fork')
        recv, send = ctx.Pipe(duplex=False)
        proc = ctx.Process(target=_work, args=(send,)); proc.start(); send.close()
        if recv.poll(timeout):
            ok, model = recv.recv(); proc.join()
        else:
            proc.kill(); proc.join()
            return 'UNKNOWN'
    if not ok: return None
    if True:
        m = set(l for l in model if l > 0)
        circ = []
        for i in range(s):
            jk = [p for p, v in sel[i].items() if v in m][0]
            ops = tuple(int(v in m) for v in op[i])
            circ.append((jk, ops))
        return {'gates': circ, 'neg': neg}

def eval_circuit(n, c, x):
    vals = [(x >> i) & 1 for i in range(n)]
    for (j,k), (o01,o10,o11) in c['gates']:
        a, b = vals[j], vals[k]
        vals.append({(0,0):0,(0,1):o01,(1,0):o10,(1,1):o11}[(a,b)])
    return vals[-1] ^ int(c['neg'])

def size(n, f, smax=30, verbose=False, symmetric=False):
    tt = [f(t) for t in range(1 << n)]
    if len(set(tt)) == 1: return 0, None
    for i in range(n):
        if all(tt[t] == ((t>>i)&1) for t in range(1<<n)) or all(tt[t] == 1-((t>>i)&1) for t in range(1<<n)):
            return 0, None
    for s in range(1, smax+1):
        t0 = time.time()
        c = find_circuit(n, tt, s, symmetric=symmetric)
        if c == 'UNKNOWN':  # Gate 2 fix: a timeout is not an UNSAT answer
            if verbose: print(f'  s={s} UNKNOWN (timeout) {time.time()-t0:.1f}s', flush=True)
            return None, 'UNKNOWN'
        if verbose: print(f'  s={s} {"SAT" if c else "UNSAT"} {time.time()-t0:.1f}s', flush=True)
        if c:
            assert all(eval_circuit(n, c, t) == tt[t] for t in range(1<<n)), 'verification failed'
            return s, c
    return None, None

def sym(n, vec):
    """symmetric function with value vector vec[w] for weight w"""
    return lambda t: vec[bin(t).count('1')]
