#!/bin/bash
# Five scoring configs on one fixed tiny cluster + pod sequence. Usage: bash experiments/audit2/run.sh [CLUSTER_DIR] [OUT_ROOT] [NODE_PERM]
#   defaults: data/audit_cluster  experiments/audit2  identity
# Deterministic: no shuffle, -tune 0 (default), inflation 1 (no effect), deschedule 0. FGCS_NODE_PERM fixes the node-name prefix
# permutation that otherwise comes from rand.Perm and decides ties (identity = node-a < node-b < node-c < node-d).
cd "$(dirname "$0")/../.." || exit 1
export SIMON_BIN=${SIMON_BIN:-./bin/simon_audit.exe}
PY=python3; python3 --version >/dev/null 2>&1 || PY=python
CLUSTER=${1:-data/audit_cluster}; OUT=${2:-experiments/audit2}; export FGCS_NODE_PERM=${3:-identity}
run () { # $1=name $2...=policy flag ; env toggles come from the caller
  local E=$1; shift
  local D="$OUT/$E"; rm -rf "$D"; mkdir -p "$D"
  export SIMON_DECISION_TRACE="$D/decision_trace.csv"
  $PY scripts/generate_config_and_run.py -d "$D" -e -b -f "$CLUSTER" "$@" -gpusel best -dimext share -norm max \
      --shuffle-pod=false -z "$D/snapshot/ds01" > "$D/terminal.out" 2>&1
  unset SIMON_DECISION_TRACE; echo "$E rc=$?"
}
run E1 -Zero 1
TBP_DISABLE_TIER=1 TBP_DISABLE_CEILING=1 TBP_DISABLE_LOOKAHEAD=1 run E2 -TBP 1000
TBP_DISABLE_TIER=1 TBP_DISABLE_LOOKAHEAD=1 run E3 -TBP 1000
TBP_DISABLE_TIER=1 TBP_DISABLE_CEILING=1 run E4 -TBP 1000
run E5 -TBP 1000
echo AUDIT2_DONE
