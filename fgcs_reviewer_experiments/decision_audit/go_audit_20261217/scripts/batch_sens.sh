#!/bin/bash
cd /c/Users/HP/Documents/SM_Naim/kubernetes-scheduler-simulator
A=fgcs_reviewer_experiments/decision_audit/go_audit_20261217; I=$A/bin/simon_instr.exe
for n in c70_p40 c80_p40 c85_p40 c90_p40 c95_p40 c85_p20 c85_p60 c85_p80; do
  while [ $(jobs -r | wc -l) -ge 4 ]; do sleep 1; done
  $A/scripts/run_one.sh $I tbp_sens_$n 42 seed42_sens_$n 0 >/dev/null &
done; wait; echo done > $A/runs/SENS_DONE.txt
