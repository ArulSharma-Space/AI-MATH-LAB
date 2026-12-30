#!/usr/bin/env python3
"""
Gate 2 extra checks for Result B (ed_local.py). Imports the ORIGINAL ed_local.py
(read-only copy) and does not modify it.

[X1] Exhaustive 0-1 check of ONE columnsort level, exactly as ed_local.build constructs it,
     for every shape used when sorting m = 2^e keys, e = 4..EMAX.
     Method: build(e, e-1) gives a single columnsort level whose column sorts are exact base
     sorters. After round 1 (sort each column), a 0-1 input is fully described by the number of
     ones in each column, c in {0..r}^s. Enumerating all (r+1)^s count vectors therefore covers
     all 2^(2^e) 0-1 inputs. By the 0-1 principle for networks of sorters, the level sorts every
     input. By induction on size (each recursive column/half-column sort is a smaller instance),
     build(e', tau) then sorts for every e' <= EMAX and every tau.
[X2] Gate-level ED circuits INSIDE Proposition B's range (4 <= tau < e), with key length l large
     enough that genuinely distinct inputs exist, against brute-force ED. Inputs: random distinct,
     random with one forced duplicate, near-misses (distinct keys, one pair differing in one bit),
     and duplicate pairs placed adjacent / far apart in the input.
[X3] The large-n table ([4] in round1_results.txt): which rows meet their stated fan-in target.
"""
import itertools
import math
import random
import sys
import time

import numpy as np

sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else ".")
import ed_local as E  # original Round 1 module

EMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
rng = random.Random(20261231)


def single_level_ops(e):
    ops = E.build(e, e - 1)  # tau = e-1: one columnsort level, column sorts are base sorters
    a = E.a_of(e)
    s, r = 1 << a, 1 << (e - a)
    return ops, s, r


def check_level_exhaustive(e, chunk=100_000):
    ops, s, r = single_level_ops(e)
    N = 1 << e
    total = (r + 1) ** s
    op_idx = [np.array(op, dtype=np.int64) for op in ops]
    # sanity: first s ops are exactly the s columns in column-major order
    for c in range(s):
        assert list(ops[c]) == list(range(c * r, (c + 1) * r)), (e, c)
    bad = 0
    done = 0
    pos = np.arange(r)
    t0 = time.time()
    while done < total:
        k = min(chunk, total - done)
        idx = np.arange(done, done + k, dtype=np.int64)
        counts = np.empty((k, s), dtype=np.int64)
        tmp = idx.copy()
        for c in range(s):
            counts[:, c] = tmp % (r + 1)
            tmp //= (r + 1)
        arr = np.zeros((k, N), dtype=np.uint8)
        for c in range(s):  # state after round 1: column c sorted ascending, c ones at the bottom
            arr[:, c * r:(c + 1) * r] = (pos[None, :] >= (r - counts[:, c])[:, None])
        for oi in op_idx[s:]:  # rounds 2..4 (round 1 is idempotent on this state)
            q = len(oi)
            ones = arr[:, oi].sum(axis=1)
            arr[:, oi] = (np.arange(q)[None, :] >= (q - ones)[:, None])
        # sorted ascending <=> no 1 followed by 0
        viol = (arr[:, :-1] > arr[:, 1:]).any(axis=1)
        bad += int(viol.sum())
        done += k
    return dict(e=e, s=s, r=r, ops=len(ops), count_vectors=total, inputs_covered=f"2^{N}",
                violations=bad, seconds=round(time.time() - t0, 1))


def brute_ed(keys):
    return int(len(set(keys)) == len(keys))


def to_bits(keys, l):
    return [(k >> (l - 1 - b)) & 1 for k in keys for b in range(l)]


def gate_level_test(e, l, tau, trials):
    m = 1 << e
    assert 4 <= tau < e and (1 << l) >= 4 * m
    t0 = time.time()
    C, kmax = E.build_ed_circuit(e, l, tau)
    gates_formula, k_formula = E.ed_circuit_size(e, l, tau)
    n = m * l
    W = E.W(e, tau)
    Dd = E.D(e, tau)
    res = dict(e=e, m=m, l=l, tau=tau, n=n, gates=len(C.gates), gates_formula=gates_formula,
               max_fanin=kmax, fanin_bound_2tau_l=(1 << tau) * l,
               bound_n4D_2m=n * 4 ** Dd + 2 * m, D=Dd)
    cases = {"distinct": 0, "one_duplicate": 0, "near_miss": 0, "dup_adjacent": 0, "dup_far": 0}
    agree = {k: 0 for k in cases}
    for t in range(trials):
        kind = list(cases)[t % len(cases)]
        keys = rng.sample(range(1 << l), m)  # distinct
        if kind == "one_duplicate":
            i, j = rng.sample(range(m), 2); keys[j] = keys[i]
        elif kind == "near_miss":
            i, j = rng.sample(range(m), 2)
            cand = keys[i] ^ (1 << rng.randrange(l))
            if cand not in keys:
                keys[j] = cand  # still distinct, but one pair differs in a single bit
        elif kind == "dup_adjacent":
            i = rng.randrange(m - 1); keys[i + 1] = keys[i]
        elif kind == "dup_far":
            keys[m - 1] = keys[0]
        truth = brute_ed(keys)
        out = C.eval(to_bits(keys, l))[-1]
        cases[kind] += 1
        agree[kind] += int(out == truth)
    res["cases"] = cases
    res["agree"] = agree
    res["all_agree"] = all(agree[k] == cases[k] for k in cases)
    res["seconds"] = round(time.time() - t0, 1)
    return res


def table_fanin_targets():
    rows = []
    for e in (20, 30, 40, 60):
        m = 1 << e; l = 2 * e; n = m * l; log2n = math.log2(n)
        for label in ("n^(1/2)", "n^(1/4)", "n^(1/8)", "2^sqrt(log n)", "(log n)^2"):
            if label.startswith("n^"):
                frac = {"n^(1/2)": 0.5, "n^(1/4)": 0.25, "n^(1/8)": 0.125}[label]
                tau = max(3, math.floor(frac * log2n - math.log2(l))); target = n ** frac
            elif label == "2^sqrt(log n)":
                tau = max(3, math.floor(math.sqrt(log2n) - math.log2(l)) if math.sqrt(log2n) > math.log2(l) + 3 else 3)
                target = 2 ** math.sqrt(log2n)
            else:
                tau = max(3, math.floor(2 * math.log2(log2n) - math.log2(l))); target = log2n ** 2
            if tau >= e:
                continue
            _, k = E.ed_circuit_size(e, l, tau)
            rows.append(dict(e=e, label=label, tau=tau, target=round(target, 1), fanin=k,
                             meets_target=k <= target, inside_PropB=tau >= 4))
    return rows


if __name__ == "__main__":
    print("[X1] exhaustive 0-1 check of single columnsort levels (ed_local.build(e, e-1))")
    for e in range(4, EMAX + 1):
        print("   ", check_level_exhaustive(e), flush=True)
    print("[X2] gate-level ED circuits inside Proposition B's range (4 <= tau < e)")
    for (e, l, tau, trials) in [(5, 8, 4, 250), (6, 8, 4, 100), (6, 9, 5, 100)]:
        print("   ", gate_level_test(e, l, tau, trials), flush=True)
    print("[X3] large-n table: fan-in actually achieved vs the row's target")
    for r in table_fanin_targets():
        print("   ", r)
