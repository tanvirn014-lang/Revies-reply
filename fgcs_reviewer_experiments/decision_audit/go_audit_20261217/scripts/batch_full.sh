#!/bin/bash
cd /c/Users/HP/Documents/SM_Naim/kubernetes-scheduler-simulator
A=fgcs_reviewer_experiments/decision_audit/go_audit_20261217; I=$A/bin/simon_instr.exe
j() { while [ $(jobs -r | wc -l) -ge 4 ]; do sleep 1; done; }
for s in 123 456 789 1011; do for c in tbp_001 tbp_010 tbp_100 tbp_101 tbp_110; do j; $A/scripts/run_one.sh $I $c $s seed${s}_${c}_instr_off 0 >/dev/null & done; done
for s in 42 123 456 789 1011; do for c in 80 85 90; do for p in 20 40 60; do j; $A/scripts/run_one.sh $I tbp_grid_c${c}_p${p} $s seed${s}_grid_c${c}_p${p} 0 >/dev/null & done; done; done
wait; echo done > $A/runs/FULL_DONE.txt
