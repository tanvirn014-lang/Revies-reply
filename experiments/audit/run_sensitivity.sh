#!/bin/bash
# Ceiling/penalty sensitivity. usage: run_sensitivity.sh <name> <ceiling|off> <penalty> [seeds...]
# Same flags as run_audit.sh arm A (TierBinPackingScore 1000, -tune 1.3, shuffle on, identical seeds). Only TBP_CEILING_VALUE / TBP_PENALTY differ.
cd "$(dirname "$0")/../.." || exit 1
export SIMON_BIN=${SIMON_BIN:-./bin/simon_audit.exe}
PY=python3; python3 --version >/dev/null 2>&1 || PY=python
NAME=$1; CEIL=$2; PEN=$3; shift 3
SEEDS=("$@"); [ ${#SEEDS[@]} -eq 0 ] && SEEDS=(42 123 456 789 1011)
for SEED in "${SEEDS[@]}"; do
  D="experiments/audit/sens/$NAME/$SEED"; rm -rf "$D"; mkdir -p "$D"
  export SIMON_DECISION_TRACE="$D/decision_trace.csv"
  if [ "$CEIL" = off ]; then export SIMON_CEILING_OFF=1; else export TBP_CEILING_VALUE=$CEIL; fi
  export TBP_PENALTY=$PEN
  $PY scripts/generate_config_and_run.py -d "$D" -e -b -f data/openb_pod_list_default -TBP 1000 -gpusel best -dimext share -norm max \
      -tune 1.3 -tuneseed "$SEED" --shuffle-pod=true -z "$D/snapshot/ds01" > "$D/terminal.out" 2>&1
  $PY scripts/analysis.py -f -g "$D" >> "$D/terminal.out" 2>&1
  unset SIMON_DECISION_TRACE SIMON_CEILING_OFF TBP_CEILING_VALUE TBP_PENALTY
  $PY experiments/audit/sens_stats.py "$D" decision_trace.csv "$PEN" >> "$D/terminal.out" 2>&1 && rm -f "$D/decision_trace.csv"   # raw trace dropped (disk); .result kept
  echo "$NAME $SEED done"
done
echo "${NAME}_DONE"
