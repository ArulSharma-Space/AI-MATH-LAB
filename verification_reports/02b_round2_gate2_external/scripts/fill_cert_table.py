#!/usr/bin/env python3
"""Builds the markdown certification table for 04 §2.6.1 from the run outputs (no hand-typed numbers)."""
import ast, json, sys, pathlib
runs = pathlib.Path(sys.argv[1])

def rows_from(path):
    p = runs / path
    if not p.exists():
        return []
    return [ast.literal_eval(l) for l in p.read_text().splitlines() if l.startswith("{")]

named = rows_from("circ_unsat_certify.out")
sym4 = rows_from("circ_certify_sym4.out")
meta = {}
for name in ("circ_unsat_certify", "circ_certify_sym4"):
    m = runs / f"{name}.meta"
    meta[name] = dict(l.split(": ", 1) for l in m.read_text().splitlines() if ": " in l) if m.exists() else {}

out = []
out.append("**Named functions** (`runs/circ_unsat_certify.out`):\n")
out.append("| Claim checked | Encoding | Symmetry flag | Clauses | Solver result | Proof lines | Checker | Check time (s) |")
out.append("|---|---|---|---|---|---|---|---|")
for r in named:
    out.append(f"| {r['case']} | {r['encoding']} | {r['symmetric']} | {r['clauses']:,} | {r['result']} | "
               f"{r.get('proof_lines', 0):,} | {'accepted' if r.get('certified') is True else r.get('certified')} | {r.get('check_s', '')} |")
done_named = {(r['case'], r['encoding'], r['symmetric']) for r in named}
expected = [("T2_4 needs > 6 gates", "circ_norule", False)]
for case, enc, sym in expected:
    if (case, enc, sym) not in done_named:
        st = meta["circ_unsat_certify"]
        out.append(f"| {case} | {enc} | {sym} | — | — | — | **not completed**: stopped by the auditor at "
                   f"{st.get('end_utc', 'the end of the session')} (solve plus check of the rule-free encoding ran > 25 min) | — |")
out.append("")
cert = [r for r in sym4 if r.get("result") == "UNSAT"]
ok = [r for r in cert if r.get("certified") is True]
na = [r for r in sym4 if "n/a" in str(r.get("certified"))]
out.append(f"**All 32 symmetric 4-input functions** (`runs/circ_certify_sym4.out`; fixed encoding, symmetry flag on, s = size − 1): "
           f"{len(sym4)} of 32 processed; {len(ok)} UNSAT answers accepted by the checker; {len(na)} not applicable (size 0); "
           f"{len(cert) - len(ok)} rejected; largest proof {max((r['proof_lines'] for r in cert), default=0):,} lines; "
           f"total check time {sum(r.get('check_s', 0) for r in cert):.0f} s.")
missing = 32 - len(sym4)
if missing:
    out.append(f"\n{missing} functions were not reached before the run was stopped; their minimum sizes remain at level 3 "
               f"(UNSAT under a sound encoding, solver answer only).")
print("\n".join(out))
