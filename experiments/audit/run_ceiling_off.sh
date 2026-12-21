#!/bin/bash
# Ablation arm C: TierBinPackingScore with the 0.85 ceiling penalty disabled (SIMON_CEILING_OFF=1). Everything else identical to run_audit.sh arm A.
cd "$(dirname "$0")/../.." || exit 1
export SIMON_BIN=${SIMON_BIN:-./bin/simon_audit.exe}
PY=python3; python3 --version >/dev/null 2>&1 || PY=python
SEEDS=("$@"); [ ${#SEEDS[@]} -eq 0 ] && SEEDS=(42 123 456 789 1011)
for SEED in "${SEEDS[@]}"; do
  EXPDIR="experiments/audit/TBP_noceil/${SEED}"
  mkdir -p "$EXPDIR"; : > "$EXPDIR/terminal.out"
  export SIMON_DECISION_TRACE="$EXPDIR/decision_trace_noceil.csv"
  export SIMON_CEILING_OFF=1
  $PY scripts/generate_config_and_run.py -d "$EXPDIR" -e -b -f data/openb_pod_list_default -TBP 1000 \
    -gpusel best -dimext share -norm max -tune 1.3 -tuneseed "$SEED" --shuffle-pod=true -z "$EXPDIR/snapshot/ds01" | tee -a "$EXPDIR/terminal.out"
  $PY scripts/analysis.py -f -g "$EXPDIR" | tee -a "$EXPDIR/terminal.out"
  unset SIMON_DECISION_TRACE SIMON_CEILING_OFF
done
echo CEILOFF_DONE
