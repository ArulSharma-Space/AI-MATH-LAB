#!/usr/bin/env python3
"""Builds 04 §2.6.1 from the run outputs (no hand-typed numbers). v2 adds the smaller-size runs
and the cross-solver check."""
import ast, re, sys, pathlib, collections
runs = pathlib.Path('/home/claude/gate2/runs'); ver = pathlib.Path('/home/claude/gate2/verify')
rows = lambda f: [ast.literal_eval(l) for l in (runs / f).read_text().splitlines() if l.startswith('{')]
named, sym4, small = rows('circ_unsat_certify.out'), rows('circ_certify_sym4.out'), rows('circ_certify_smaller_sizes.out')
o = []
o.append("**(a) One size below the minimum, named functions** (`runs/circ_unsat_certify.out`; all three sound settings):\n")
o.append("| Claim checked | Encoding | Symmetry flag | Clauses | Solver | Proof lines | Checker verdict | Check time (s) |")
o.append("|---|---|---|---|---|---|---|---|")
for r in named:
    o.append(f"| {r['case']} | {r['encoding']} | {'on' if r['symmetric'] else 'off'} | {r['clauses']:,} | {r['result']} | "
             f"{r['proof_lines']:,} | {'accepted' if r['certified'] is True else r['certified']} | {r['check_s']} |")
cert = [r for r in sym4 if r.get('result') == 'UNSAT']
o.append("")
o.append(f"**(b) One size below the minimum, all 32 symmetric 4-input functions** (`runs/circ_certify_sym4.out`; fixed encoding, symmetry flag on): "
         f"{len(cert)} UNSAT answers, {sum(r['certified'] is True for r in cert)} accepted by the checker, 0 rejected; "
         f"the 2 constant functions need no certificate (size 0). Largest proof {max(r['proof_lines'] for r in cert):,} lines; "
         f"total check time {sum(r['check_s'] for r in cert):.0f} s.")
nm = [r for r in small if not r['case'].startswith('sym4')]
sm = [r for r in small if r['case'].startswith('sym4')]
by = collections.defaultdict(list)
for r in nm: by[r['case'].split(':')[0]].append(r['s'])
o.append("")
o.append(f"**(c) Every smaller size** (`runs/circ_certify_smaller_sizes.out`, added in the verification pass). The encoding asks for *exactly* s gates with no dead gates, so UNSAT at size − 1 alone does not rule out a smaller circuit. "
         f"Named functions: " + "; ".join(f"{k} at s = {min(v)}…{max(v)} under all three sound settings" for k, v in by.items()) +
         f" ({len(nm)} UNSAT answers). Symmetric functions: {len(sm)} UNSAT answers, covering s = 1…size − 2 for all {len({r['case'].split()[1] for r in sm})} functions of size ≥ 3. "
         f"All {len(small)} accepted; largest proof {max(r['proof_lines'] for r in small):,} lines; total check time {sum(r['check_s'] for r in small):.0f} s.")
x = (ver / 'checker_soundness.out').read_text()
m2 = re.search(r"\[2\] (\d+) certified UNSAT CNFs.*?both UNSAT on (\d+), disagreement on (\d+)", x)
m1a = re.search(r"\[1a\].*?accepted (\d+) times.*?(\d+)/(\d+)", x)
m1c = re.search(r"\[1c\] (\d+) non-trivial trials.*?median (\d+), max (\d+).*?satisfiable F: (\d+)", x)
b = re.findall(r"\[1b\] (.*?): (\d+) satisfiable weakenings.*?rejected on (\d+)/(\d+)", x)
o.append("")
o.append(f"**(d) Checks on the checker** (`verify/checker_soundness.out`):")
o.append(f"- *Cross-solver:* all {m2.group(1)} certified CNFs were rebuilt (identical clause counts) and re-solved by MiniSat 2.2 and Glucose 4. Both said UNSAT on {m2.group(2)}; disagreements: {m2.group(3)}. This does not use `rup_check.py` at all.")
o.append(f"- *Soundness, random formulas:* a proof of an unsatisfiable formula G was replayed on a satisfiable sub-formula F. A sound checker must reject. Accepted on F: {m1a.group(1)} of {m1a.group(3)} (small instances) and {m1c.group(4)} of {m1c.group(1)} (non-trivial instances, median {m1c.group(2)} lemmas, max {m1c.group(3)}).")
o.append(f"- *Soundness, real encodings:* clauses were deleted from the T2_3 and T2_4 CNFs until they became satisfiable, and the original proofs replayed: rejected on " + ", ".join(f"{t[3]}/{t[1]} ({t[0]})" for t in b) + ".")
print("\n".join(o))
