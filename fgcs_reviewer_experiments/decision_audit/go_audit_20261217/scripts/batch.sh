#!/bin/bash
cd /c/Users/HP/Documents/SM_Naim/kubernetes-scheduler-simulator
A=fgcs_reviewer_experiments/decision_audit/go_audit_20261217; I=$A/bin/simon_instr.exe
jobs_run() { while [ $(jobs -r | wc -l) -ge 4 ]; do sleep 1; done; }
# 1) factorial + ZeroScore, seed 42 (trace on for divergence use)
for c in tbp_001 tbp_010 tbp_011 tbp_100 tbp_101 tbp_110 tbp_111; do jobs_run; $A/scripts/run_one.sh $I $c 42 seed42_${c}_instr_on 1 >/dev/null & done
# 2) other seeds: zeroscore, 000, 011, 111 (additional evidence; trace off)
for s in 123 456 789 1011; do for c in zeroscore tbp_000 tbp_011 tbp_111; do jobs_run; $A/scripts/run_one.sh $I $c $s seed${s}_${c}_instr_off 0 >/dev/null & done; done
# 3) node-order sensitivity, seed 42
for p in identity reverse seed:1 seed:2 seed:3; do for c in zeroscore tbp_000; do jobs_run; $A/scripts/run_one.sh $I $c 42 seed42_${c}_perm_${p/:/}  0 $p >/dev/null & done; done
wait; echo ALLDONE > $A/runs/BATCH_DONE.txt
