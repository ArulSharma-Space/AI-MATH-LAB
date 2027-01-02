#!/usr/bin/env python3
"""AI-MATH-LAB, Goldbach track, Session 1 (S01) computation, reproduced as a script.

1. Checks that every even n in [4, N] is a sum of two primes (sieve, then a vectorised scan
   over primes p = 2, 3, 5, ... removing every even n for which n - p is prime).
2. Records the largest "least Goldbach prime" met, and the first n that needed it.
3. Prints exact unordered Goldbach counts G(n) = #{p <= q primes : p + q = n} next to the
   Hardy-Littlewood prediction  C2 * prod_{p | n, p > 2} (p-1)/(p-2) * integral_2^{n-2} dt / (ln t ln(n-t)).

This is the computation quoted in S01 section F. Logic is unchanged from the chat session;
only np.trapz was renamed np.trapezoid (NumPy 2) and the bound N became an argument.
Usage: python3 -I verify_scan.py [N]      (default N = 10**8; about 3 s and 0.5 GB of RAM)
A finite check: it proves nothing about n > N.
"""
import sys
import time

import numpy as np

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**8
t = time.time()
s = np.ones(N + 1, dtype=bool)
s[:2] = False
for i in range(2, int(N**0.5) + 1):
    if s[i]:
        s[i * i::i] = False
primes = np.nonzero(s)[0]
evens = np.arange(4, N + 1, 2)
unres = evens.copy()
worst = (0, 0)
for p in primes:
    q = unres - p
    ok = s[q]
    if ok.any():
        done = unres[ok]
        if p > worst[0]:
            worst = (int(p), int(done[0]))
    unres = unres[~ok]
    if unres.size == 0:
        break
print("checked all even n in [4, %d]" % N)
print("counterexamples:", unres.size)
print("largest 'smallest prime needed':", worst, "time %.1fs" % (time.time() - t))

C2 = 0.6601618158


def r(n):
    ps = primes[primes <= n // 2]
    return int(s[n - ps].sum())


def hl(n):
    f = 1.0
    m = n
    while m % 2 == 0:
        m //= 2
    d = 3
    while d * d <= m:
        if m % d == 0:
            f *= (d - 1) / (d - 2)
            while m % d == 0:
                m //= d
        d += 2
    if m > 1:
        f *= (m - 1) / (m - 2)
    ts = np.linspace(2, n - 2, 20001)
    integ = np.trapezoid(1 / (np.log(ts) * np.log(n - ts)), ts)
    return C2 * f * integ  # unordered pairs


print("n  G(n)  Hardy-Littlewood")
for n in [100, 1000, 10000, 100000, 1000000, 10000000, 30030000, 99999998]:
    if n <= N:
        print(n, r(n), round(hl(n)))
