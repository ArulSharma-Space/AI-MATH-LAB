#!/bin/bash
# usage: run_logged.sh <name> <timeout_seconds> <workdir> <command...>
# Runs a command in <workdir>, records command, UTC start/end, wall time, exit status.
name=$1; to=$2; wd=$3; shift 3
log=/home/claude/gate2/runs/$name.out; meta=/home/claude/gate2/runs/$name.meta
cd "$wd"
{ echo "command: $*"; echo "workdir: $wd"; echo "timeout_s: $to"; echo "start_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)"; } > "$meta"
s=$(date +%s.%N)
timeout "$to" "$@" > "$log" 2>&1
rc=$?
e=$(date +%s.%N)
{ echo "end_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)"; echo "exit_status: $rc"; printf "wall_s: %.1f\n" "$(echo "$e - $s" | bc)"; } >> "$meta"
