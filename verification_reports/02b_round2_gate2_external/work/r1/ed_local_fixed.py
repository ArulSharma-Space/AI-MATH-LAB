#!/usr/bin/env python3
"""
Result B (P vs NP attempt log, round 1):
Element Distinctness (ED) has small oracle circuits with small-fan-in oracle gates.

Construction: a columnsort network (Leighton 1985) of t-sorters, applied recursively,
followed by adjacent-equality checks.  Each t-sorter on q keys of l bits is implemented
by q*l oracle gates of fan-in q*l (one gate per output bit).

This script
  1. builds the sorter network explicitly and checks it sorts (0-1 principle exhaustively
     for 16 keys, random tests for larger sizes),
  2. builds the full gate-level oracle circuit for small cases and evaluates it against
     brute-force ED on random inputs,
  3. checks that the explicit gate count equals the closed-form recurrence,
  4. tabulates size/n for large n from the recurrence, against the counting limit for
     any sorting-network construction.
"""
import itertools
import math
import random
import sys

random.seed(20261230)

BASE_MIN_EXP = 3  # base sorters may always take up to 2^3 = 8 keys (guarantees progress)


def a_of(e):
    """number-of-columns exponent: s = 2^a with a = floor((e-1)/3)."""
    return (e - 1) // 3


def is_base(e, tau):
    return e <= tau or e <= BASE_MIN_EXP


def sort_network(view, tau, ops):
    """Append sorter ops that sort the keys at physical slots `view` (in logical order)."""
    N = len(view)
    e = N.bit_length() - 1
    assert (1 << e) == N, "sizes must be powers of two"
    if is_base(e, tau):
        ops.append(tuple(view))
        return
    a = a_of(e)
    s = 1 << a
    r = N // s
    # Columnsort preconditions (Leighton 1985): s | r and r >= 2 (s-1)^2
    assert r % s == 0 and r >= 2 * (s - 1) ** 2, (N, r, s)
    v = list(view)
    # Step 1: sort columns
    for c in range(s):
        sort_network(v[c * r:(c + 1) * r], tau, ops)
    # Step 2: "transpose": pick up column-major, lay down row-major (free: relabelling)
    w = [None] * N
    for p in range(N):
        w[(p % s) * r + p // s] = v[p]
    v = w
    # Step 3: sort columns
    for c in range(s):
        sort_network(v[c * r:(c + 1) * r], tau, ops)
    # Step 4: inverse of step 2 (free)
    w = [None] * N
    for p in range(N):
        w[p] = v[(p % s) * r + p // s]
    v = w
    # Step 5: sort columns
    for c in range(s):
        sort_network(v[c * r:(c + 1) * r], tau, ops)
    # Steps 6-8: shift by r/2 (pad -inf / +inf), sort columns, unshift.
    h = r // 2
    sort_network(v[0:h], tau, ops)  # first column: bottom half real keys
    for j in range(1, s):
        sort_network(v[(j - 1) * r + h: j * r + h], tau, ops)
    sort_network(v[(s - 1) * r + h: N], tau, ops)  # last column: top half real keys


def build(e, tau):
    ops = []
    sort_network(list(range(1 << e)), tau, ops)
    return ops


def apply_ops(ops, arr):
    arr = list(arr)
    for op in ops:
        vals = sorted(arr[i] for i in op)
        for i, x in zip(op, vals):
            arr[i] = x
    return arr


# ---------- closed-form recurrence (exactly the construction's work) ----------
from functools import lru_cache


@lru_cache(maxsize=None)
def W(e, tau):
    """Total keys passed through base sorters when sorting 2^e keys."""
    if is_base(e, tau):
        return 1 << e
    a = a_of(e)
    s = 1 << a
    return 3 * s * W(e - a, tau) + (s - 1) * W(e - a, tau) + 2 * W(e - a - 1, tau)


@lru_cache(maxsize=None)
def D(e, tau):
    if is_base(e, tau):
        return 0
    return 1 + D(e - a_of(e), tau)


def and_tree_gates(leaves, k):
    """gates needed to AND `leaves` bits with fan-in-k gates."""
    if leaves <= 1:
        return 0
    return math.ceil((leaves - 1) / (k - 1))


def ed_circuit_size(e, l, tau):
    """Size (number of gates) and max fan-in of the ED oracle circuit."""
    m = 1 << e
    base = 1 << max(tau, BASE_MIN_EXP) if not is_base(e, tau) else m
    k = max(base * l, 2 * l)  # sorter gates have fan-in <= base*l; adjacency gates 2l
    gates = l * W(e, tau) + (m - 1) + and_tree_gates(m - 1, k)
    return gates, k


# ---------- gate-level oracle circuit (for small cases) ----------
class Circuit:
    def __init__(self, n_inputs):
        self.n_inputs = n_inputs
        self.gates = []  # (input_wires, function)

    def add(self, inputs, fn):
        self.gates.append((tuple(inputs), fn))
        return self.n_inputs + len(self.gates) - 1

    def eval(self, xbits):
        vals = list(xbits)
        for inputs, fn in self.gates:
            vals.append(fn(tuple(vals[i] for i in inputs)))
        return vals


def bits_to_int(bs):
    v = 0
    for b in bs:
        v = 2 * v + b
    return v


def make_sorter_bit_fn(q, l, k_rank, j):
    """Oracle function: j-th bit (MSB first) of the k_rank-th smallest of q l-bit keys."""
    def fn(inp):
        keys = sorted(bits_to_int(inp[i * l:(i + 1) * l]) for i in range(q))
        return (keys[k_rank] >> (l - 1 - j)) & 1
    return fn


def make_neq_fn(l):
    def fn(inp):
        return int(inp[:l] != inp[l:])
    return fn


def and_fn(inp):
    return int(all(inp))


def build_ed_circuit(e, l, tau):
    m = 1 << e
    C = Circuit(m * l)
    slot_wires = [[i * l + j for j in range(l)] for i in range(m)]
    ops = build(e, tau)
    for op in ops:
        q = len(op)
        inputs = [w for s in op for w in slot_wires[s]]
        new = []
        for rank in range(q):
            new.append([C.add(inputs, make_sorter_bit_fn(q, l, rank, j)) for j in range(l)])
        for rank, s in enumerate(op):
            slot_wires[s] = new[rank]
    # final logical order is the identity view
    neq = [C.add(slot_wires[i] + slot_wires[i + 1], make_neq_fn(l)) for i in range(m - 1)]
    base = 1 << max(tau, BASE_MIN_EXP) if not is_base(e, tau) else m
    k = max(base * l, 2 * l)
    from collections import deque
    queue = deque(neq)  # optimal AND tree: each gate removes k-1 pending bits
    while len(queue) > 1:
        grp = [queue.popleft() for _ in range(min(k, len(queue)))]
        queue.append(C.add(grp, and_fn))
    max_fanin = max(len(g[0]) for g in C.gates)
    return C, max_fanin


def main():
    out = []
    # 1. 0-1 principle, exhaustive, 16 keys (one columnsort level: s=2, r=8)
    ops16 = build(4, 0)
    ok = all(apply_ops(ops16, bits) == sorted(bits) for bits in itertools.product((0, 1), repeat=16))
    out.append(f"[1] 0-1 principle, all 65536 inputs, 16 keys: {'PASS' if ok else 'FAIL'} ({len(ops16)} sorter ops)")
    assert ok

    # 2. random tests for larger sizes and several tau
    for e, tau in [(5, 3), (6, 3), (7, 3), (8, 3), (8, 4), (10, 3), (10, 5), (12, 4), (12, 6)]:
        ops = build(e, tau)
        N = 1 << e
        trials = 300 if e <= 10 else 60
        for _ in range(trials):
            arr = [random.randrange(4 * N) for _ in range(N)]
            assert apply_ops(ops, arr) == sorted(arr), (e, tau)
            arr01 = [random.randrange(2) for _ in range(N)]
            assert apply_ops(ops, arr01) == sorted(arr01), (e, tau)
        work = sum(len(op) for op in ops)
        assert work == W(e, tau), (e, tau, work, W(e, tau))
        maxop = max(len(op) for op in ops)
        out.append(f"[2] N=2^{e}, tau={tau}: sorts {2*trials} random inputs PASS; "
                   f"work W={work} (= recurrence), depth D={D(e, tau)}, W/N={work / N:.2f} <= 4^D={4 ** D(e, tau)}, "
                   f"largest sorter={maxop} keys")
        assert work <= N * 4 ** D(e, tau)

    # 3. full gate-level oracle circuits vs brute force ED
    # Gate 2 fix: (6, 4, 3) had 2^l = 16 < m = 64 keys, so no distinct input existed and the test
    # only checked the forced answer 0. Replaced by (6, 8, 4), which is also inside Prop. B (tau >= 4).
    for e, l, tau in [(4, 4, 0), (4, 6, 0), (5, 5, 3), (6, 8, 4)]:
        m = 1 << e
        assert (1 << l) >= m, "test needs 2^l >= m so that distinct inputs exist"
        C, kmax = build_ed_circuit(e, l, tau)
        gates_formula, k_formula = ed_circuit_size(e, l, tau)
        assert len(C.gates) == gates_formula, (len(C.gates), gates_formula)
        assert kmax <= k_formula
        trials = 400
        agree = 0
        n_distinct = 0
        for t in range(trials):
            if t % 2 == 0:  # force a collision
                keys = [random.randrange(1 << l) for _ in range(m)]
                i, j = random.sample(range(m), 2)
                keys[j] = keys[i]
            else:  # distinct if possible
                keys = random.sample(range(1 << l), m) if (1 << l) >= m else [random.randrange(1 << l) for _ in range(m)]
            xbits = [(k >> (l - 1 - b)) & 1 for k in keys for b in range(l)]
            val = C.eval(xbits)[-1]
            truth = int(len(set(keys)) == m)
            n_distinct += truth
            agree += int(val == truth)
        out.append(f"[3] gate-level ED circuit m={m}, l={l}: {len(C.gates)} gates (= formula), max fan-in {kmax}, "
                   f"n={m * l}, size/n={len(C.gates) / (m * l):.2f}; agrees with brute force on {agree}/{trials} "
                   f"inputs ({n_distinct} distinct, {trials - n_distinct} with a collision)")
        assert agree == trials

    # 4. large-n table from the recurrence
    gamma = math.log(4) / math.log(1.5)
    out.append(f"[4] gamma = log_(3/2) 4 = {gamma:.4f}")
    rows = []
    for e in (20, 30, 40, 60):
        m = 1 << e
        l = 2 * e  # l = 2 log2 m, as in the report
        n = m * l
        log2n = math.log2(n)
        for label, tau in [("n^(1/2)", None), ("n^(1/4)", None), ("n^(1/8)", None), ("2^sqrt(log n)", None), ("(log n)^2", None)]:
            if label.startswith("n^"):
                frac = {"n^(1/2)": 0.5, "n^(1/4)": 0.25, "n^(1/8)": 0.125}[label]
                tau = max(BASE_MIN_EXP, math.floor(frac * log2n - math.log2(l)))
            elif label == "2^sqrt(log n)":
                tau = max(BASE_MIN_EXP, math.floor(math.sqrt(log2n) - math.log2(l)) if math.sqrt(log2n) > math.log2(l) + BASE_MIN_EXP else BASE_MIN_EXP)
            else:
                tau = max(BASE_MIN_EXP, math.floor(2 * math.log2(log2n) - math.log2(l)))
            if tau >= e:
                continue
            gates, k = ed_circuit_size(e, l, tau)
            # counting limit for ANY sorter network with sorters of <= 2^tau keys, implemented as above
            lim = l * (math.lgamma(m + 1) / math.log(2)) / tau
            # Gate 2 fix: report whether the row really meets its fan-in target and lies inside Prop. B
            target = {"n^(1/2)": n ** 0.5, "n^(1/4)": n ** 0.25, "n^(1/8)": n ** 0.125,
                      "2^sqrt(log n)": 2 ** math.sqrt(log2n), "(log n)^2": log2n ** 2}[label]
            rows.append((e, n, label, tau, k, gates / n, lim / n, D(e, tau), k <= target, tau >= 4))
    out.append("     e   n(bits)      fan-in target   tau  actual fan-in   size/n   (limit for any sorting-network build)/n  depth  meets-target  in-PropB")
    for e, n, label, tau, k, ratio, limr, d, ok, inb in rows:
        out.append(f"    {e:3d}  {n:.3e}  {label:>14}  {tau:4d}  {k:13d}  {ratio:7.2f}   {limr:7.2f}  {d:3d}  {str(ok):>12}  {str(inb):>8}")

    # 5. bound check: size <= 4 n ((e-3)/(tau-3))^gamma + 2m for tau >= 4
    worst = 0
    for e in range(5, 80):
        for tau in range(4, e):
            m = 1 << e
            l = 1
            gates, _ = ed_circuit_size(e, l, tau)
            bound = 4 * m * l * ((e - 3) / (tau - 3)) ** gamma + 2 * m
            worst = max(worst, gates / bound)
            assert gates <= bound, (e, tau)
            # depth bound
            assert D(e, tau) <= math.ceil(math.log((e - 3) / (tau - 3)) / math.log(1.5) - 1e-12) or (e - 3) <= (tau - 3), (e, tau)
    out.append(f"[5] size <= 4n((e-3)/(tau-3))^gamma + 2m checked for all 5<=e<80, 4<=tau<e (max ratio {worst:.3f}); depth bound checked")
    print("\n".join(out))


if __name__ == "__main__":
    main()
