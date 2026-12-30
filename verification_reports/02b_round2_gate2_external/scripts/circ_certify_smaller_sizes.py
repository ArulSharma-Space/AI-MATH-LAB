#!/usr/bin/env python3
"""Gate 2 (verification pass): certify UNSAT for EVERY s from 1 to size-2, so that "no circuit with
fewer gates" is certified at all smaller sizes, not only at size-1. (The encoding asks for exactly s
gates with no dead gates, so UNSAT at size-1 alone does not exclude smaller circuits.)
Same CNF builders (circ_fixed, circ_norule), CaDiCaL 1.5.3 proofs, same checker rup_check.py."""
import json, sys
sys.path.insert(0, sys.argv[1])
import circ_fixed as C1, circ_norule as C2
_argv = sys.argv; sys.argv = [_argv[0], _argv[1], 'unused.json', '3000000']
from circ_unsat_certify import certify
sys.argv = _argv
audit = json.load(open(sys.argv[2]))["sym4"]
out = []
vec_of = {"T2_3": [0, 0, 1, 1], "T2_4": [0, 0, 1, 1, 1], "XOR_4": [0, 1, 0, 1, 0]}
named = [("T2_3", 3, 4), ("T2_4", 4, 7), ("XOR_4", 4, 3)]
for name, n, size in named:
    v = vec_of[name]
    for s in range(1, size - 1):
        for mod, symflag in ((C1, True), (C1, False), (C2, False)):
            out.append(certify(f"{name}: no circuit with {s} gates", mod, n, lambda t, v=v: v[bin(t).count('1')], s, symflag))
for key, row in audit.items():
    size = row["fixed"]["size"]
    if size is None or size <= 2:
        continue
    vec = [int(c) for c in key]
    for s in range(1, size - 1):
        r = certify(f"sym4 {key}: no circuit with {s} gates", C1, 4, lambda t, v=vec: v[bin(t).count('1')], s, True)
        r["size"] = size; out.append(r)
json.dump(out, open(sys.argv[3], "w"), indent=1)
bad = [r for r in out if r.get("result") != "UNSAT" or r.get("certified") is not True]
print(f"SUMMARY: {len(out)} UNSAT claims checked; {len(out) - len(bad)} certified; {len(bad)} not certified", flush=True)
