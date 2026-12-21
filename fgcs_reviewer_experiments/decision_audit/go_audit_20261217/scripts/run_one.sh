#!/bin/bash
# usage: run_one.sh <binary> <config-name> <seed> <runtag> [trace=0|1] [perm-mode]
# Runs simon apply for one (policy, seed); never overwrites an existing run directory.
A=fgcs_reviewer_experiments/decision_audit/go_audit_20261217
BIN=$1; CFG=$2; SEED=$3; TAG=$4; TR=${5:-0}; PERM=${6:-}
D=$A/runs/$TAG; [ -e "$D" ] && { echo "exists: $D"; exit 1; }
mkdir -p $D
WL=$A/runs/workload_seed$SEED
[ -d $WL ] || python -I $A/scripts/gen_workload.py $SEED $WL > $A/runs/workload_seed$SEED.log
python -I $A/scripts/cluster_config.py $WL $SEED $D/cluster.yaml
[ "$TR" = 1 ] && export FGCS_DECISION_TRACE=$D/trace.jsonl
[ -n "$PERM" ] && export FGCS_NODE_PERM=$PERM
$BIN apply -f $D/cluster.yaml -s $A/configs/scheduler_$CFG.yaml > $D/stdout.txt 2> $D/stderr.txt
echo "exit=$?" > $D/exit.txt
grep "is scheduled to node" $D/stderr.txt | sed -E 's/^.*pod\(([^)]*)\) is scheduled to node\(([^)]*)\).*$/\1 \2/' > $D/placements.txt
grep -c . $D/placements.txt
