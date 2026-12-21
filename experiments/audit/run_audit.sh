#!/bin/bash
# Decision-level audit: arm A = TierBinPackingScore (1000), arm B = ZeroScore (1). Only the score policy differs.
# Usage: bash experiments/audit/run_audit.sh [seed ...]   (default: 42 123 456 789 1011)
cd "$(dirname "$0")/../.." || exit 1
export SIMON_BIN=${SIMON_BIN:-./bin/simon_audit.exe}   # Windows build of this tree (bin/simon is the archived Linux ELF; not overwritten)
PY=python3; python3 --version >/dev/null 2>&1 || PY=python   # python3 may be a non-working Store alias on Windows
SEEDS=("$@"); [ ${#SEEDS[@]} -eq 0 ] && SEEDS=(42 123 456 789 1011)
run_arm () { # $1=arm dir name  $2=trace file  $3...=policy flags
  local ARM=$1 TRACE=$2 SEED=$3; shift 3
  local EXPDIR="experiments/audit/${ARM}/${SEED}"
  mkdir -p "$EXPDIR"; : > "$EXPDIR/terminal.out"
  export SIMON_DECISION_TRACE="$EXPDIR/$TRACE"     # exported so the simon child process inherits it
  $PY scripts/generate_config_and_run.py -d "$EXPDIR" -e -b \
    -f data/openb_pod_list_default "$@" -gpusel best -dimext share -norm max \
    -tune 1.3 -tuneseed "$SEED" --shuffle-pod=true -z "$EXPDIR/snapshot/ds01" \
    | tee -a "$EXPDIR/terminal.out"
  $PY scripts/analysis.py -f -g "$EXPDIR" | tee -a "$EXPDIR/terminal.out"
  unset SIMON_DECISION_TRACE
}
for SEED in "${SEEDS[@]}"; do
  run_arm TBP       decision_trace_proposed.csv   "$SEED" -TBP 1000
  run_arm ZeroScore decision_trace_zero_score.csv "$SEED" -Zero 1
done
echo AUDIT_DONE
