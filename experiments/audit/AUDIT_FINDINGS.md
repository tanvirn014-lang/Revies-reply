# Decision-level audit: TierBinPackingScore vs ZeroScore (seeds 42, 123, 456, 789, 1011)

**Evidence label: [NEW].** These are new runs made on 2026-12-21 with the audit build of this tree (`bin/simon_audit.exe`, built from the working tree on top of `90c66d9` plus the audit edits). They are **not** the runs behind the manuscript tables, and the manuscript's per-seed outputs are still unrecovered. Do not quote these numbers as reproductions of Tables 7/9.

## Setup (identical between arms except the score plugin)
- `data/openb_pod_list_default` (8,152 OpenB pods), `-tune 1.3 -tuneseed <seed> --shuffle-pod=true`, 1,213 GPU nodes, `-gpusel best -dimext share -norm max`.
- Arm A: `TierBinPackingScore` weight 1000 (live scorer `configuredRevisionScore`, default config 0.625/0.375/0, ceiling 0.85 x 0.40, look-ahead for >= 4 GPUs, tier on but no pod carries a preference). Arm B: new `ZeroScore` plugin (weight 1) returning 0 for every node. The generated scheduler YAML enables only the one plugin per arm.
- The tuned workload has about 10.8k scheduling decisions per seed (more than the 8,152 origin pods); the pod sequence is identical between arms in all 5 seeds (checked).
- `analysis.py` computes unscheduled / 8,152, which is not a valid admission rate here. Admission below uses decisions as the denominator.

## Headline (mean of 5 seeds; per-seed in `per_seed_comparison.csv`, `decision_audit_per_seed.csv`)
| Metric | Proposed | ZeroScore |
|---|---|---|
| Admission (admitted / decisions) | 71.04% (SD 0.22) | 76.69% (SD 0.34); higher in all 5 seeds |
| Rejected pods | about 3,132 | about 2,521 |
| Used nodes at the end | 1,213 | 1,213 (uninformative: every node used by the end in both arms) |
| Used GPU-milli | 5.296 M | 5.872 M (proposed leaves 9.8% less GPU in use) |
| Frag origin / bellman ratio | 98.9% / 98.8% | 98.9% / 98.0% (saturation-degenerate; ratio is the same) |
| Frag origin amount (milli) | 905,820 | 335,710 (about 2.7x more fragmented GPU-milli under the proposed policy) |
| Free GPU-milli in end snapshot | 14.7% | 5.5% |

In this setting ZeroScore wins on admission and absolute fragmented amount; the node-count metric cannot separate them. This agrees in direction with the manuscript's statement that the zero-score reference outperforms the proposal, but it is a different workload and configuration.

## Which mechanisms changed the selected node (proposed arm, mean of 5 seeds)
Method: for every decision I recomputed the winner under the real rule (max integer score, ties to the smallest node name) with the mechanism removed, from the logged `base`, `m_tier`, `lookahead_mult`. The recomputed winner equals the engine's actual selection in 100% of decisions.

| Mechanism | Activated | Changed the selected node |
|---|---|---|
| Soft ceiling (x0.40) | 19.7% of candidate rows; 58% of decisions have at least one penalised candidate; 21% of decisions select a penalised node | **33.4% of all decisions (57.2% of decisions where it was active)** |
| Look-ahead | fires in 0.6% of decisions (only pods >= 4 GPUs, about 45 of 7,680 scored decisions per seed) | **0.17% of decisions (about 14 per seed)**; 17-33% of those where it fired |
| Tier matching | m_tier = 1 in all rows (no preference annotation) | 0 |
| Integer rounding ties | 69.5% of decisions have more than one node tied at the max integer score (mean about 230 nodes tied); in 15.9% of decisions the tie was created by rounding (distinct raw scores collapsing to one integer); 53.7% were exact raw ties | The tie-break (smallest node name under the seeded random prefix) decides those placements |

Other facts: 36% of scored decisions (about 2,760 per seed) are fractional-GPU pods, for which the proposed scorer returns 0 for every node, so on them the proposed arm behaves exactly like ZeroScore (first-fit over the seeded random order). About 1,400 CPU-only pods per seed use the spread-first score `1 - s_cpu`.

Interpretation: the ceiling is the only heuristic that materially changes placement; look-ahead is almost inert at this workload (few pods >= 4 GPUs); tier matching is inert. This differs from Reviewer 4's guess in only one respect: the ceiling does change many decisions, but whether it is *harmful* is not shown by this audit (no run with the ceiling off was made in this experiment).

## Why ZeroScore admits more (evidence and limits)
1. **All rejections are CPU/memory failures on every node** (`Insufficient cpu` on all 1,213 nodes; no GPU-insufficiency messages in any seed). The workload is resource-saturated.
2. **End-state stranding (`snapshot_strand_summary.csv`, 5 seeds):** the proposed arm ends with 14.7% of GPU-milli free versus 5.5% for ZeroScore, and about 90% of the proposed arm's free GPU-milli sits on nodes with less than 8,000 milli-CPU left (ZeroScore: about 78% of a much smaller amount). The proposed arm also ends with more total CPU free (22.6% vs 16.5%). So the proposed placements misalign CPU and GPU: GPUs stay idle on CPU-exhausted nodes while CPU stays free on nodes without free GPUs.
3. **Pods that only the proposed arm rejects** (about 615 per seed): none are CPU-only; about 58% are whole-GPU and 42% fractional-GPU pods. Every one has at least one earlier divergent placement on the node where ZeroScore placed it (mean about 6.6). This is expected under heavy divergence (about 76% of pods land on different nodes) and is **not** causal evidence on its own (`rejected_pod_divergence.csv`).
4. **Not shown:** which heuristic causes the stranding. Hypothesis (untested): the CPU term (weight 0.375) in the percentage-fill score and the spread-first CPU-only rule push CPU load away from where free GPUs remain. A counterfactual (ceiling off, CPU weight 0, CPU-only rule changed) was not run, and the end-state snapshot is a necessary-condition check, not a decision-sequence proof.

## Divergence between arms
Selected node differs for 99.7% of pods admitted by both arms (75.97-77.0% of all pods when rejected ones are counted as differing); the first divergence occurs at decision 1-3. Rejected only by proposed: 592-632 pods per seed; rejected only by ZeroScore: 1-8 per seed; rejected by both: about 2,500.

## Caveats
- `recompute_mismatch_rows` (about 740-1,600 of about 4.4 M rows per seed, 0.02-0.04%): all are CPU-only pods at an exact x.5 rounding boundary, where the logged integer differs by 1 from my recomputation (floating-point order in the penalty product). Counterfactual winners can differ from truth in a handful of those decisions; the engine's own actual winner matches in 100%.
- Active-node count and fragmentation ratio are saturated (all 1,213 nodes used; ratios about 99%), so they do not discriminate the arms; use admission, GPU-milli used, and fragmented amount.
- One workload family, five seeds, one parameter setting; no ceiling-off or CPU-weight-off arms.
- Trace files are about 0.43 GB per run (4.7 GB total); they are under `experiments/audit/` and can be removed after summarising.

## Source changes made for this audit (all uncommitted)
`pkg/simulator/plugin/decision_trace.go` (new), `pkg/simulator/plugin/zero_score.go` (new), `pkg/simulator/plugin/revision_tbp_config.go` (traced wrapper, logic unchanged), `pkg/simulator/plugin/tier_bin_packing_score.go` (call traced variant), `pkg/simulator/simulator.go` (registry, result logging), `pkg/simulator/core.go` (init/close), `pkg/type/const.go`, `scripts/generate_config_and_run.py` (`Zero` policy, optional `SIMON_BIN`). Earlier-stage audit edits (`FGCS_DECISION_TRACE`, `FGCS_NODE_PERM`) are also still uncommitted.

## Files
`run_audit.sh`, `summarize.py`, `snapshot_strand.py`; `TBP/<seed>/decision_trace_proposed.csv(.result)`, `ZeroScore/<seed>/decision_trace_zero_score.csv(.result)`; `decision_audit_summary.csv` (long), `decision_audit_per_seed.csv` (wide), `per_seed_comparison.csv`, `rejected_pod_divergence.csv`, `per_pod_divergence_<seed>.csv`, `snapshot_strand_summary.csv`, `logs/`.

## Addendum: ceiling-off ablation [NEW] (arm C)

Arm C = TierBinPackingScore with the 0.85 ceiling penalty disabled (`SIMON_CEILING_OFF=1`; all else identical to arm A; seeds 42/123/456/789/1011; `run_ceiling_off.sh`, `summarize_ceiling_off.py`, `ceiling_off_summary.csv`, `ceiling_off_per_seed.csv`). Same harness as above, not the manuscript runs. Default behaviour is unchanged when the variable is unset.

| mean of 5 seeds | A proposed | C ceiling off | B ZeroScore |
|---|---|---|---|
| Admission (decisions) | 71.04% | 72.87% | 76.69% |
| Rejected pods | 3132 | 2934 | 2521 |
| Fragmented GPU-milli (origin) | 905,820 | 733,181 | 335,710 |
| Free GPU-milli at end | 14.7% | 11.9% | 5.5% |
| Free GPU on nodes with <8000 mCPU left | ~90% | ~86.7% | ~78% |

- Removing the ceiling raises admission in all 5 seeds (+1.8 pp), about one third of the 5.65 pp gap to ZeroScore. ZeroScore is still higher in every seed.
- So the ceiling is harmful but is not the main cause. Most of the shortfall, and most of the CPU/GPU stranding, remains with the ceiling off.
- Selected nodes of C differ from A in about 97% of jointly admitted pods, and from B in about 99.8%.
- Not tested: which remaining part (CPU term in the fill score, spread-first rule for CPU-only pods, rounding ties, look-ahead) accounts for the rest. No such arm was run.
