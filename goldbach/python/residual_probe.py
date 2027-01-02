#!/usr/bin/env python3
"""AI-MATH-LAB, Goldbach track, Session 2 (S02): the binary minor-arc residual, measured.

For every even n <= N (N a power of two) this computes
  r(n)   = #{(p, q) primes : p + q = n}            ordered pairs; exact (FFT of the prime indicator, rounded)
  R(n)   = sum_{p + q = n} log p * log q           ordered, log-weighted (FFT in float64)
  S(n)   = 2*C2 * prod_{p | n, p > 2} (p-1)/(p-2)  singular series of the binary problem
  rho(n) = R(n) / (S(n) * n) - 1                   normalised residual ("B(n)/(S(n)J(n))" in S01, with J(n) = n)
and splits R = R_maj + R_min by a discrete circle method on Z/MZ, M = 2N:
  R(n) = (1/M) sum_k Shat(k)^2 e(nk/M)   exactly for 1 <= n < 2N, where Shat = DFT of a(m) = log m [m prime, m <= N];
  major arcs at level P = bins k with |k/M - a/q| <= P/(qN) for some q <= P, gcd(a, q) = 1.
It also computes the truncated singular series S(n, P) = sum_{q <= P} mu(q)^2 c_q(n)/phi(q)^2 for every n in (N/2, N].

Usage:   python3 -I residual_probe.py N OUTDIR P1 [P2 ...]
Example: python3 -I residual_probe.py 67108864 goldbach/experiments/2027-01-02_S02_residual_probe 10 30 100 300 1000
Memory: peak about 4 GB at N = 2^26 (the full spectrum is freed after R(n) is formed). Every number printed is a finite computation and proves nothing about n > N.
"""
import json
import math
import os
import platform
import sys
import time

import numpy as np
from scipy import fft as sfft

C2 = 0.66016181584686957392781211001455577843  # twin-prime constant prod_{p>2} (1 - 1/(p-1)^2)
W = os.cpu_count() or 1
T0 = time.time()


def say(*a):
    print(f"[{time.time() - T0:7.1f}s]", *a, flush=True)


def sieve(N):
    s = np.ones(N + 1, dtype=bool)
    s[:2] = False
    s[4::2] = False
    for i in range(3, math.isqrt(N) + 1, 2):
        if s[i]:
            s[i * i::2 * i] = False
    return s


def mu_phi(P):
    mu = np.ones(P + 1, dtype=np.int64)
    phi = np.arange(P + 1, dtype=np.int64)
    mu[0] = 0
    for p in range(2, P + 1):
        if phi[p] == p:  # untouched so far, so p is prime
            phi[p::p] -= phi[p::p] // p
            mu[p::p] *= -1
            mu[p * p::p * p] = 0
    return mu, phi


def divisors(q):
    return [d for d in range(1, q + 1) if q % d == 0]


def singular_series_even(N, isp):
    """S(2k) for k = 0..N/2 (entry 0 is nan)."""
    K = N // 2
    f = np.full(K + 1, 2.0 * C2)
    ps = np.flatnonzero(isp[: K + 1])
    for p in ps[ps > 2]:
        f[p::p] *= (p - 1.0) / (p - 2.0)
    f[0] = np.nan
    return f


def truncated_singular_series(k0, k1, P, mu, phi):
    """S(n, P) for n = 2k, k0 <= k < k1, via c_q(n) = sum_{d | (q, n)} d mu(q/d):
    S(n, P) = sum_{d <= P, d | n} coef[d],  coef[d] = d * sum_{m : dm <= P} mu(dm)^2 mu(m) / phi(dm)^2."""
    coef = np.zeros(P + 1)
    for q in range(1, P + 1):
        if mu[q] == 0:
            continue
        inv = 1.0 / float(phi[q]) ** 2
        for d in divisors(q):
            coef[d] += d * mu[q // d] * inv
    acc = np.zeros(k1 - k0)
    for d in range(1, P + 1):
        if coef[d] == 0.0:
            continue
        step = d // 2 if d % 2 == 0 else d  # d | 2k  <=>  step | k
        first = -(-k0 // step) * step
        acc[first - k0::step] += coef[d]
    return acc


def major_mask(M, N, P):
    """Boolean mask over rfft bins 0..M/2 (alpha = k/M in [0, 1/2]) of the major arcs at level P.
    The arcs grow with P, so the mask at level P contains the mask at every smaller level."""
    half = M // 2
    mask = np.zeros(half + 1, dtype=bool)
    for q in range(1, P + 1):
        a = np.arange(0, q // 2 + 1, dtype=np.int64)
        a = a[np.gcd(a, q) == 1]
        c = a * (M / q)
        h = P * M / (q * N)
        lo = np.clip(np.ceil(c - h), 0, half).astype(np.int64)
        hi = np.clip(np.floor(c + h), 0, half).astype(np.int64)
        for l, u in zip(lo.tolist(), hi.tolist()):
            mask[l:u + 1] = True
    return mask


def circle_mass(absvals, idx, half, M):
    """(1/M) * sum over the whole circle of |Shat|^2, from half-spectrum values |Shat_k|^2 at bins idx (sorted)."""
    tot = 2.0 * float(np.sum(absvals))
    if idx.size and idx[0] == 0:
        tot -= float(absvals[0])
    if idx.size and idx[-1] == half:
        tot -= float(absvals[-1])
    return tot / M


def st(x):
    x = np.asarray(x, dtype=np.float64)
    return {"min": float(np.min(x)), "max": float(np.max(x)), "mean": float(np.mean(x)), "std": float(np.std(x))}


def main():
    N = int(sys.argv[1])
    out = sys.argv[2]
    Ps = sorted(int(v) for v in sys.argv[3:])
    assert N >= 64 and N & (N - 1) == 0, "N must be a power of two"
    assert all(2 * P * P < N for P in Ps), "major arcs must be disjoint (2 P^2 < N)"
    os.makedirs(out, exist_ok=True)
    M, half = 2 * N, N
    J = {"N": N, "M": M, "P_levels": Ps, "python": platform.python_version(),
         "numpy": np.__version__, "scipy": __import__("scipy").__version__}
    say(f"N = {N}, M = {M}, FFT workers = {W}")

    isp = sieve(N)
    primes = np.flatnonzero(isp)
    J["pi_N"] = int(primes.size)
    say(f"sieve: pi(N) = {primes.size}")

    # 1. exact ordered counts r(n), n even
    X = sfft.rfft(isp.astype(np.float64), n=M, workers=W)
    X *= X
    r_full = sfft.irfft(X, n=M, workers=W, overwrite_x=True)
    del X
    r_raw = r_full[: N + 1:2].copy()
    del r_full
    J["r_fft_max_rounding_error"] = float(np.max(np.abs(r_raw - np.rint(r_raw))))
    r_even = np.rint(r_raw).astype(np.int64)
    del r_raw
    fails = np.flatnonzero(r_even[2:] == 0)
    J["goldbach_counterexamples_4_to_N"] = int(fails.size)
    J["min_r_over_n_ge_10"] = {"r": int(np.min(r_even[5:])), "n": int(2 * (5 + np.argmin(r_even[5:])))}
    say(f"r(n) by FFT: max rounding error {J['r_fft_max_rounding_error']:.2e}; "
        f"even n in [4, N] with no representation: {fails.size}")
    table = []
    for n in [100, 1000, 10**4, 10**5, 10**6, 10**7, 30030000]:
        if n <= N:
            G = (int(r_even[n // 2]) + int(isp[n // 2])) // 2
            table.append({"n": n, "G_unordered": G})
    J["S01_table_recheck"] = table
    say("unordered G(n) at the S01 table points: " + ", ".join(f"{t['n']}: {t['G_unordered']}" for t in table))
    rng = np.random.default_rng(20270102)
    sample = [t["n"] for t in table] + [N, N - 2, N // 2 + 2, 60119912] + [int(v) for v in 2 * rng.integers(N // 4, N // 2, 12)]
    sample = sorted(set(v for v in sample if 4 <= v <= N))
    r_at = {n: int(r_even[n // 2]) for n in sample}
    del r_even

    # 2. log-weighted S and R
    a = np.zeros(N + 1)
    a[primes] = np.log(primes)
    sum_a2 = float(np.dot(a, a))
    S = sfft.rfft(a, n=M, workers=W)
    del a
    S *= S  # S now holds Shat^2, so |S_k| = |Shat_k|^2
    tot = 0.0
    for s0 in range(0, half + 1, 1 << 22):
        tot += float(np.abs(S[s0:s0 + (1 << 22)]).sum())
    mass_total = (2 * tot - abs(S[0]) - abs(S[half])) / M
    R_full = sfft.irfft(S, n=M, workers=W)
    R_even = R_full[: N + 1:2].copy()
    del R_full
    J["parseval"] = {"sum_log2_p": sum_a2, "circle_L2_mass": mass_total, "rel_diff": abs(mass_total - sum_a2) / sum_a2}
    say(f"Parseval check: sum log^2 p = {sum_a2:.6e}, circle L2 mass = {mass_total:.6e}")
    Pmax = max(Ps)
    mask_max = major_mask(M, N, Pmax)
    idx_max = np.flatnonzero(mask_max)
    S_sparse = S[idx_max].copy()  # keep only the major-arc bins of the largest level
    del S
    say(f"kept {idx_max.size} major-arc bins at level P = {Pmax}; freed the full spectrum")

    chk = []
    for n in sample:
        ps = primes[primes <= n - 2]
        ok = isp[n - ps]
        rd = int(ok.sum())
        Rd = float(np.dot(np.log(ps[ok]), np.log(n - ps[ok])))
        chk.append({"n": n, "r_direct": rd, "r_fft": r_at[n], "R_direct": Rd, "R_fft": float(R_even[n // 2]),
                    "R_rel_err": abs(Rd - R_even[n // 2]) / Rd})
    J["direct_crosscheck"] = chk
    J["direct_crosscheck_all_r_equal"] = all(c["r_direct"] == c["r_fft"] for c in chk)
    J["direct_crosscheck_max_R_rel_err"] = max(c["R_rel_err"] for c in chk)
    say(f"direct cross-check at {len(chk)} points: r equal = {J['direct_crosscheck_all_r_equal']}, "
        f"max rel. error in R = {J['direct_crosscheck_max_R_rel_err']:.2e}")

    # 3. singular series and the normalised residual
    Sg = singular_series_even(N, isp)
    nn = 2.0 * np.arange(N // 2 + 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        rho = R_even / (Sg * nn) - 1.0
        E = (R_even - Sg * nn) / np.sqrt(nn)
    rho[:2] = np.nan
    E[:2] = np.nan
    say("singular series done")

    # 4. dyadic blocks (2^j, 2^(j+1)]
    blocks = []
    for j in range(2, int(math.log2(N))):
        k0, k1 = 2 ** (j - 1) + 1, 2 ** j + 1
        rb, Eb = rho[k0:k1], E[k0:k1]
        i = int(np.argmin(rb))
        blocks.append({"block": f"(2^{j}, 2^{j + 1}]", "count": int(k1 - k0),
                       "min_rho": float(rb[i]), "argmin_n": int(2 * (k0 + i)),
                       "max_rho": float(np.max(rb)), "mean_rho": float(np.mean(rb)), "std_rho": float(np.std(rb)),
                       "std_E": float(np.std(Eb)), "max_abs_E": float(np.max(np.abs(Eb))),
                       "empirical_delta": float(1 + rb[i])})
    J["blocks"] = blocks
    say("block table:")
    print(f"{'block':>16} {'count':>9} {'min rho':>10} {'argmin n':>10} {'max rho':>9} {'std rho':>9} {'std E':>7} {'max|E|':>7}")
    for b in blocks:
        print(f"{b['block']:>16} {b['count']:>9} {b['min_rho']:>10.5f} {b['argmin_n']:>10} {b['max_rho']:>9.5f} "
              f"{b['std_rho']:>9.2e} {b['std_E']:>7.2f} {b['max_abs_E']:>7.2f}")
    del E

    # 5. top block (N/2, N]
    k0, k1 = N // 4 + 1, N // 2 + 1
    rho_t, Sg_t, n_t, R_t = rho[k0:k1].copy(), Sg[k0:k1].copy(), nn[k0:k1].copy(), R_even[k0:k1].copy()
    order = np.argsort(rho_t)
    J["top_block"] = {
        "range": f"({N // 2}, {N}]", "count": int(k1 - k0),
        "sum_rho2_chebyshev_bound": float(np.sum(rho_t ** 2)),
        "sum_rho4_markov_bound": float(np.sum(rho_t ** 4)),
        "corr_rho_vs_S": float(np.corrcoef(rho_t, Sg_t)[0, 1]),
        "hardest_n": [{"n": int(n_t[i]), "rho": float(rho_t[i]), "S": float(Sg_t[i])} for i in order[:10]],
        "easiest_n": [{"n": int(n_t[i]), "rho": float(rho_t[i]), "S": float(Sg_t[i])} for i in order[-5:]],
        "S_range": st(Sg_t),
    }
    say(f"top block: sum rho^2 = {J['top_block']['sum_rho2_chebyshev_bound']:.3f}, "
        f"sum rho^4 = {J['top_block']['sum_rho4_markov_bound']:.3e}, corr(rho, S) = {J['top_block']['corr_rho_vs_S']:.4f}")
    iS = int(np.argmax(Sg_t))
    sel = {"max S(n) in block": int(n_t[iS]), "n = N (S minimal)": N, "hardest n": int(n_t[order[0]]),
           "S01 least-prime record": 60119912 if N // 2 < 60119912 <= N else None}
    sel = {k: v for k, v in sel.items() if v}
    J["selected_n"] = {k: {"n": v, "S": float(Sg[v // 2]), "R_over_n": float(R_even[v // 2] / v)} for k, v in sel.items()}
    del rho, Sg, nn, R_even, isp, primes
    main_t = Sg_t * n_t

    # 6. discrete circle method at each level P
    mu, phi = mu_phi(Pmax)
    circle = []
    for P in Ps:
        mask = major_mask(M, N, P)
        assert not np.any(mask & ~mask_max), "major arcs must be nested in P"
        keep = mask[idx_max]
        idx, vals = idx_max[keep], S_sparse[keep]
        del mask
        mass_maj = circle_mass(np.abs(vals), idx, half, M)
        mass_min = mass_total - mass_maj
        pred_maj = N * sum(float(mu[q] ** 2) / float(phi[q]) * (1 - q / (math.pi ** 2 * P)) for q in range(1, P + 1))
        T = np.zeros(half + 1, dtype=np.complex128)
        T[idx] = vals
        Rmaj = sfft.irfft(T, n=M, workers=W, overwrite_x=True)[2 * k0: N + 1:2].copy()
        del T
        Rmin = R_t - Rmaj
        SgP = truncated_singular_series(k0, k1, P, mu, phi)
        tail = (Sg_t - SgP) * n_t
        row = {
            "P": P,
            "major_arc_measure": (2.0 * idx.size - (idx[0] == 0) - (idx[-1] == half)) / M,
            "L2_mass_major_over_total": mass_maj / mass_total,
            "L2_mass_major_predicted_over_total": pred_maj / mass_total,
            "L2_mass_minor_over_N": mass_min / N,
            "main_term_over_N_min": float(np.min(main_t) / N),
            "Rmin_over_main": st(Rmin / main_t),
            "Rmaj_over_main_minus_1": st(Rmaj / main_t - 1),
            "Rmaj_over_n_min": float(np.min(Rmaj / n_t)),
            "frac_Rmin_negative": float(np.mean(Rmin < 0)),
            "max_abs_Rmin_over_n": float(np.max(np.abs(Rmin) / n_t)),
            "cancellation_factor": float(np.max(np.abs(Rmin)) / mass_min),
            "truncated_S_over_S": st(SgP / Sg_t),
            "corr_Rmin_vs_singular_tail": float(np.corrcoef(Rmin, tail)[0, 1]),
            "Rmin_minus_tail_over_main": st((Rmin - tail) / main_t),
            "Rmaj_minus_SgP_n_over_n": st((Rmaj - SgP * n_t) / n_t),
            "selected": {k: {"S_nP": float(SgP[v // 2 - k0]), "Rmaj_over_n": float(Rmaj[v // 2 - k0] / v),
                             "Rmin_over_n": float(Rmin[v // 2 - k0] / v)} for k, v in sel.items()},
        }
        circle.append(row)
        say(f"P = {P:5d}: major measure {row['major_arc_measure']:.4f}; L2 major/total {row['L2_mass_major_over_total']:.4f} "
            f"(pred {row['L2_mass_major_predicted_over_total']:.4f}); minor L2/N {row['L2_mass_minor_over_N']:.2f}; "
            f"max|Rmin|/n {row['max_abs_Rmin_over_n']:.4f}; cancellation {row['cancellation_factor']:.2e}; "
            f"Rmin/main in [{row['Rmin_over_main']['min']:.4f}, {row['Rmin_over_main']['max']:.4f}]; "
            f"corr(Rmin, tail) {row['corr_Rmin_vs_singular_tail']:.3f}")
        del Rmaj, Rmin, SgP, tail
    J["circle_method"] = circle
    J["seconds"] = time.time() - T0
    with open(os.path.join(out, "summary.json"), "w") as fh:
        json.dump(J, fh, indent=1)
    say("wrote summary.json")


if __name__ == "__main__":
    main()
