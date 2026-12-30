#!/usr/bin/env python3
"""Gate 2: certify, for each of the 32 symmetric 4-input functions, the UNSAT answer at s = size-1
(fixed encoding, symmetric=True), with CaDiCaL proofs checked by rup_check.py. The SAT side
(an explicit circuit of the reported size) is taken from circ_audit.json and was independently evaluated."""
import json, sys
sys.path.insert(0, sys.argv[1])
import circ_fixed as C1
_argv = sys.argv; sys.argv = [_argv[0], _argv[1], 'unused.json', '3000000']
from circ_unsat_certify import certify  # parses argv at import time
sys.argv = _argv
audit = json.load(open(sys.argv[2]))["sym4"]
out = []
for key, row in audit.items():
    size = row["fixed"]["size"]
    if size is None or size <= 1:
        out.append(dict(case=key, size=size, certified="n/a (size 0 or 1)")); print(out[-1], flush=True); continue
    vec = [int(c) for c in key]
    r = certify(f"sym4 {key}: no circuit with {size-1} gates", C1, 4, lambda t, v=vec: v[bin(t).count('1')], size - 1, True)
    r["size"] = size; out.append(r)
json.dump(out, open(sys.argv[3], "w"), indent=1)
