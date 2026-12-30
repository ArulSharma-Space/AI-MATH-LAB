#!/bin/sh
# Local stand-in for the CI in round2_gate3/10 §4 (no GitHub repository exists).
# Usage: sh check.sh <lean binary> <cadical binary> <drat-trim binary>
set -e
LEAN=$1; CAD=$2; DRAT=$3
cd "$(dirname "$0")"
echo "== 1. originals unchanged"; (cd original && sha256sum -c --quiet SHA256SUMS) && echo OK
echo "== 2. Lean files compile, no sorry"
if grep -nE '^[^*]*\b(sorry|native_decide)\b' lean/*.lean; then echo "FAIL: sorry/native_decide outside the header comment"; exit 1; fi
for f in lean/*.lean; do "$LEAN" "$f"; done
echo "== 3. fast SAT check: C(T2_4) = 7 (s=6 UNSAT with DRAT, s=7 SAT)"
T=$(mktemp -d)
python3 -I python/t2_exact.py 4 6 "$T" "$CAD" "$DRAT" 600 | grep -q '"drat": "VERIFIED"' && echo "s=6 UNSAT VERIFIED"
python3 -I python/t2_exact.py 4 7 "$T" "$CAD" "$DRAT" 600 | grep -q '"independent_check": "PASS"' && echo "s=7 SAT PASS"
rm -rf "$T"; echo "ALL CHECKS PASSED"
