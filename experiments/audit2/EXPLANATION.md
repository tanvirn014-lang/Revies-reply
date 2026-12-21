# Controlled 4-node / 14-pod experiment: why the scoring policies place pods differently  [NEW]

Hand-built toy cluster, not the manuscript workload. Nothing here reproduces the manuscript's tables and nothing here estimates
performance at scale. Topology and pod order were fixed before running and were not adjusted afterwards.

**Setup.** `data/audit_cluster/`: node-a 8 GPU V100M32 (64 cores), node-b 8 GPU V100M16 (32 cores), node-c 4 GPU P100 (64 cores), node-d 2 GPU P100 (32 cores).
14 pods in creation-time order (GPUs: 1,1,1,2,4,1,1,2,1,1,2,8,1,4), no deletions, no shuffle, `-tune 0`, no deschedule.
`FGCS_NODE_PERM=identity` fixes the node-name prefix (otherwise random) so ties resolve to node-a < node-b < node-c < node-d.
E1 `-Zero 1`; E2 `-TBP 1000` with tier, ceiling and look-ahead disabled; E3 ceiling only; E4 look-ahead only; E5 full proposed.
In E2-E4 the tier multiplier is disabled (E3/E4 interpreted as "without tier"). Files: `placement_trace_table.md/csv`, `divergence_scores.md`, `terminal_state.md`, `first_divergence.txt`.

## What happened (topology A, identity tie-break)

Terminal state: E1 admits 12/14 (rejects p12 8-GPU and p14 4-GPU); E2, E3, E4, E5 each admit 13/14 (reject only p12). All four BP variants end with 0 free GPUs on every node.
The 8-GPU pod p12 is rejected by every config, because by step 12 no node has 8 free GPUs in any run.

1. **E1 vs the BP variants diverge from step 1 (p01).** All candidates score 0, so the lexicographically smallest feasible node wins: ZeroScore puts p01,p02,p03,p04 on node-a (first-fit). E2-E5 score by fill: node-d (s_gpu 0.50) 36 beats node-c 18, node-b 13, node-a 10, so they fill the small nodes first (p01,p02 -> node-d; p03,p04 -> node-c). Mechanism: scoring vs zero-score tie-breaking. E1 then runs out of a 4-GPU-capable node: p14 (4 GPU) is rejected in E1 only.
2. **E2/E4 vs E3/E5 diverge at step 6 (p06) and again at step 9 (p09).** At step 6 node-c would be filled to s_gpu 1.00. E2 scores it 72 (node-b 63). E3 and E5 apply the 0.40 ceiling penalty to node-c (1.00 > 0.85, base 0.7188 -> 29), so node-b (63) wins. Mechanism: **ceiling**. The ceiling here penalises the perfect-fit placement. Step 9 is downstream of step 6 (the clusters already differ): E2/E4 fill node-b completely (s_gpu 1.00, score 100 vs node-a 10); E3/E5 have only node-a and node-c as candidates and node-c's penalised fill score (29) still beats node-a (10), so they fill node-c. The ceiling is active in that E3/E5 decision too, but step 9 is not an independent divergence.
   Steps 6 and 9 are the only steps where E3 differs from E2 and E5 from E4; from step 10 on all four BP variants coincide again.
3. **Look-ahead changed nothing.** It was active only for the 4-GPU pod p05 (multiplier 1.10 on both candidates, node-a and node-b, since both leave remainder 4), so the order of candidates did not change; E4 equals E2 at every step. p12 and p14 had at most one feasible node, and the Kubernetes scheduler does not call score plugins when a single node remains, so there is no trace for them.
4. **Tier had no effect in topology A**: the pods carry no `fgcs.example/soft-gpu-preference` annotation, so m_tier = 1.0 for every candidate in E5 (this is also true for the OpenB workload in the earlier audit). E5 = E3 at every step.

**Sensitivity to the tie-break order.** With `FGCS_NODE_PERM=reverse` (node-d first among ties) E1 gives exactly the same placements as E2 and admits 13/14 (`perm_reverse/`). So the E1-versus-BP differences in point 1 depend on which node name sorts first; they are not a property of the zero score as such. The ceiling divergence (point 2) is independent of the tie-break order (same steps in both runs).

## Topology variant B (`data/audit_cluster_tier`, `tier_variant/`)
Same nodes and pod order, plus soft GPU preferences fixed in advance by pod size (1 GPU -> P100, 2 -> V100M16, 4 and 8 -> V100M32). Result: E5 differs from E3 at step 4 (p04, 2 GPU): tier multiplier node-c 0.45 (P100 for a V100M16 preference), node-a 0.867, node-b 1.00, so node-b (25) wins over node-c (24 after the multiplier; 54 without). Mechanism: **tier**. Placements then diverge further, but the terminal result is the same: 13/14 admitted, p12 rejected, 0 free GPUs everywhere (`tier_variant/terminal_state.md`).

## Conclusion / caveats
- Concrete divergence sequence: zero-score vs BP at p01 (tie-break vs fill score); ceiling at p06 and p09; tier at p04 in variant B only; look-ahead never.
- In this toy, the proposed policy's extra mechanisms do not change how many pods are admitted. The ceiling reorders placements without changing the terminal count. This toy does not reproduce a zero-score admission advantage, so it does not explain the large-scale result; it only shows the mechanisms at decision level.
- 14 pods and 4 nodes, single run per config (deterministic). No statistics.
