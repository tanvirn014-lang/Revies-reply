# Ceiling / penalty sensitivity [NEW]

Question: are the 0.85 ceiling and 0.40 penalty responsible for the consolidation-fragmentation trade-off? This is a sensitivity analysis on the same five
workload seeds, not parameter validation; **no setting is claimed optimal**. Same harness as the decision-level audit (OpenB 8,152-pod list, `-tune 1.3`, 1,213 GPU nodes,
shuffle on, `-TBP 1000`, `-gpusel best -dimext share -norm max`); only `TBP_CEILING_VALUE` / `TBP_PENALTY` (or `SIMON_CEILING_OFF`) differ. Not the manuscript runs.

S2 (0.85/0.40) reuses the existing `TBP/` runs and S6 (disabled, penalty 1.0) the existing `TBP_noceil/` runs (same code and flags). A fresh S2 re-run on seed 42 reproduced
the original result file exactly (`sens/S2chk/`), so reuse is justified. 20 new runs (S1, S3, S4, S5 x 5 seeds). Files: `ceiling_sensitivity_results.csv` (per seed), `ceiling_sensitivity_summary.csv`,
four plots `ceiling_sensitivity_{task_admission,gpu_demand_admission,active_nodes,fragmentation}.png`, scripts `run_sensitivity.sh`, `sens_stats.py`, `build_sensitivity.py`.

| Config (ceiling/penalty) | Task adm. % | GPU-demand adm. % | Active nodes | Frag. origin ratio % | Frag. GPU-milli | Ceiling active (rows %) | Ceiling changes winner (% decisions) |
|---|---|---|---|---|---|---|---|
| S1 0.75/0.40 | 71.10 | 65.64 | 1213 | 98.79 | 899,655 | 20.0 | 35.0 |
| S2 0.85/0.40 (current) | 71.04 | 65.58 | 1213 | 98.90 | 905,820 | 19.7 | 33.4 |
| S3 0.95/0.40 | 71.11 | 65.65 | 1213 | 98.93 | 900,317 | 19.6 | 29.6 |
| S4 0.85/0.20 | 73.24 | 67.92 | 1213 | 98.40 | 715,622 | 27.1 | 49.3 |
| S5 0.85/0.60 | 72.43 | 67.25 | 1213 | 99.22 | 775,204 | 15.1 | 11.5 |
| S6 disabled | 72.87 | 67.75 | 1213 | 99.00 | 733,181 | 0 | 0 |

Means of 5 seeds (SD about 0.2-0.4 pp for admission). ZeroScore reference from the earlier audit: task admission 76.69%.

What the data show
- Moving the ceiling threshold alone (0.75 / 0.85 / 0.95 at penalty 0.40) changes admission by at most 0.07 pp, within seed noise, although the threshold changes how often the ceiling is active (51-63% of decisions) and changes the chosen node in 30-35% of decisions.
- Penalty strength matters more, but not monotonically: admission is 73.2% at 0.20, 71.0% at 0.40, 72.4% at 0.60 and 72.9% with the ceiling off. With only these five configurations I cannot say why the curve is non-monotonic, and I did not test an explanation.
- The current setting (0.85/0.40) is not the best of the six on admission or fragmented GPU-milli, and no setting reaches ZeroScore's 76.69%. The consolidation-fragmentation gap therefore is not removed by varying these two parameters over this grid.
- Active-node count is 1,213 in every run (saturated), so it cannot separate configurations; the same holds for nodes with any GPU allocated. The origin fragmentation ratio is ~99% in all runs; the fragmented GPU-milli column is the more informative measure.
- Limits: five seeds, one topology, a six-point grid, same workloads used to compare. Descriptive only.
