#!/bin/bash
# Gate 2 verification pass: recompile every Lean file of the audit under both toolchains,
# record exit status, and compare #print axioms output with the earlier logs.
export PATH="$HOME/.elan/bin:$PATH"
cd /home/claude/gate2/work/lean
out=/home/claude/gate2/verify/lean_reverify.out
: > $out
echo "lean (default): $(lean --version)" >> $out
echo "lean +v4.33.0:  $(lean +leanprover/lean4:v4.33.0 --version)" >> $out
echo "elan: $(elan --version)" >> $out
for tc in v4.37.1 v4.33.0; do
  for f in PvNP.lean PvsNP_Round1.lean PvNP_axioms_audit.lean PvsNP_Round1_axioms_audit.lean PvNP_patched.lean PvsNP_Round1_patched.lean; do
    s=$(date +%s.%N)
    res=$(lean +leanprover/lean4:$tc "$f" 2>&1); rc=$?
    e=$(date +%s.%N)
    nerr=$(printf '%s\n' "$res" | grep -c "error")
    nwarn=$(printf '%s\n' "$res" | grep -c "warning")
    printf '%s\n' "$res" > /home/claude/gate2/verify/lean_${tc}_${f%.lean}.out
    printf '%-8s %-34s exit=%s errors=%s warnings=%s wall=%.1fs\n' "$tc" "$f" "$rc" "$nerr" "$nwarn" "$(echo "$e - $s" | bc)" >> $out
  done
done
echo "--- mutants (v4.37.1): every one must fail" >> $out
for m in mut/*.lean; do
  res=$(lean "$m" 2>&1); rc=$?
  printf '%-45s exit=%s errors=%s\n' "$(basename $m)" "$rc" "$(printf '%s\n' "$res" | grep -c error)" >> $out
done
echo "--- audit copies = original + appended lines only?" >> $out
for p in "PvNP.lean PvNP_axioms_audit.lean" "PvsNP_Round1.lean PvsNP_Round1_axioms_audit.lean"; do
  set -- $p
  n=$(wc -l < $1); if head -n $n $2 | cmp -s - $1; then echo "$2: first $n lines identical to $1; appended: $(tail -n +$((n+1)) $2 | grep -c '#print axioms') #print-axioms lines" >> $out; else echo "$2: DIFFERS from $1 within the original lines" >> $out; fi
done
echo "--- originals byte-identical to mirrors?" >> $out
cmp -s PvNP.lean ../../pvnp/PvNP.lean && echo "work/lean/PvNP.lean == pvnp/PvNP.lean" >> $out
cmp -s PvsNP_Round1.lean ../../round1_originals/PvsNP_Round1.lean && echo "work/lean/PvsNP_Round1.lean == round1_originals/PvsNP_Round1.lean" >> $out
echo "--- escape-hatch scan of originals" >> $out
grep -nE "sorry|admit|native_decide|implemented_by|@\[extern|unsafe|partial def|opaque|ofReduceBool|skipKernelTC|^axiom|[^a-zA-Z_]axiom " ../../pvnp/PvNP.lean ../../round1_originals/PvsNP_Round1.lean >> $out || echo "(no matches)" >> $out
echo "--- compare axiom printouts with earlier logs" >> $out
for pair in "v4.37.1_PvNP_axioms_audit lean_PvNP_axioms_audit" "v4.33.0_PvNP_axioms_audit lean_PvNP_axioms_audit_v4.33.0" "v4.37.1_PvsNP_Round1_axioms_audit lean_PvsNP_Round1_axioms_audit" "v4.33.0_PvsNP_Round1_axioms_audit lean_PvsNP_Round1_axioms_audit_v4.33.0" "v4.37.1_PvNP_patched lean_PvNP_patched_v4.37.1" "v4.37.1_PvsNP_Round1_patched lean_PvsNP_Round1_patched_v4.37.1" "v4.33.0_PvNP_patched lean_PvNP_patched_v4.33.0" "v4.33.0_PvsNP_Round1_patched lean_PvsNP_Round1_patched_v4.33.0" "v4.37.1_PvsNP_Round1 lean_compile_PvsNP_Round1_v4.37.1"; do
  set -- $pair
  if diff -q <(grep "axioms" /home/claude/gate2/verify/lean_$1.out) <(grep "axioms" /home/claude/gate2/runs/$2.out) >/dev/null; then echo "same as earlier log: $1" >> $out; else echo "DIFFERENT from earlier log: $1" >> $out; fi
done
