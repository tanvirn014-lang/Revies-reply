# FGCS Reviewer Response Evidence Report

Audit date: 2026-12-17. Repo: `smnaimcs/kubernetes-scheduler-simulator`, branch `revision/fgcs-auditable-evaluation`, HEAD `90c66d9d9296e0432c0f0fdc79779d8aa5f5782a` ("rev 2").
All new outputs: `fgcs_reviewer_experiments/decision_audit/go_audit_20261217/` (the pre-existing Python-audit files in `decision_audit/` were left untouched).
Convention: **[MS]** = manuscript-reported value given in the task brief; **[V]** = independently verified here; **[NEW]** = new experiment, not part of the original manuscript.

---

## 1. Executive Summary

**Most important findings (read these first).**

1. **The Go experiment behind Tables 7/9 and the factorial is not in the repository.** No file in the repo contains 274.0, 249.4, 22.75, 356.2 or the per-seed Table 9 values. There is no Go runner, no ZeroScore config and no factorial script. The only archived "E1–E10" results are from a **pure-Python simulator** (`fgcs_reviewer_experiments/scripts/simulator.py`, `README.md` line "E1–E10 quantitative results use the pure-Python score simulator"). The submitted PDF `FGCS-S-26-04466_manuscript.pdf` contains no ZeroScore. Consequently Tables 7/9 and the factorial **cannot be verified against archived artifacts**.
2. **I rebuilt a Go-level harness** (1,213 OpenB GPU nodes, 500 synthetic pods per seed, seeds 42/123/456/789/1011, ZeroScore and all eight 000–111 configurations) and ran it with the real Go scheduler. The **qualitative** pattern in the manuscript reproduces: ZeroScore admits 100% and uses fewer active nodes than every proposed variant, and even config 000 is far behind ZeroScore. **Quantitatively it does not match** (see §5). I therefore do **not** call this a reproduction of the manuscript numbers; the workload generator used by the manuscript is not identified in the repo.
3. **Table 9, seed 789, ZeroScore is internally inconsistent [V, arithmetic]:** it repeats seed 456's `263 / 20.321%`. With those values the ZeroScore active-node mean would be 253.6 (SD 9.5), not the 249.4 ± 9.0 of Table 7. The Table 7 mean and SD are reproduced exactly only if seed 789 = **242** active nodes (fragmentation ≈ 20.88%). This looks like a copy-paste error; check against the raw logs.
4. **Mechanism of the ZeroScore result (source-verified + trace-supported).** "ZeroScore" is not a plugin: with all score plugins disabled, every feasible node gets score 1 (`generic_scheduler.go:480-491`), and `selectHost` picks the **smallest node name** among ties (`generic_scheduler.go:187-212`). Node names are rewritten to `"%04d-"+name` with a **seeded random permutation** (`simulator.go:484-488`). So Go-ZeroScore is **first-fit over a seeded random node order**. It is a strong consolidator because it fills a node before touching another.
5. **Config 000 is not "no mechanism".** It is a post-placement percentage-fill score `0.625·s_gpu + 0.375·s_cpu`, with the 1.5× CPU-only-node bonus still on, rounded to an integer 0–100. It favours nodes that become *proportionally* fullest, i.e. small nodes. In seed 42 config 000 activates **all 24 one-GPU and all 54 four-GPU nodes** versus 5 and 5 for ZeroScore, and 126 eight-GPU nodes versus 152 (`capacity_mix_seed42.txt`). This is consistent with the hypothesis that percentage scoring favours small nodes, but a counterfactual (capacity-aware score) was **not** run, so it remains a supported hypothesis, not a proven cause.
6. **ZeroScore depends on the (random) node ordering**: across six prefix permutations (seed 42) ZeroScore active nodes range **250–283** and fragmentation 20.1–22.5%. Config 000 is stable (363–370). The 117-node gap between 000 and ZeroScore is far larger than this spread, so the ZeroScore advantage over 000 is not a node-order artifact; but ZeroScore's absolute numbers are order-dependent.
7. **Ceiling/penalty were never swept in Go.** Existing sweeps (`revision/results/E4_sensitivity.csv`, `fgcs_reviewer_experiments/results/processed/E5_weight_sensitivity.csv`) come from the Python simulator. A 5-seed Go grid (**[NEW]**, ceiling 0.80/0.85/0.90 × penalty 0.2/0.4/0.6) shows a plateau around 0.85/0.40 (about 280–290 nodes) but strong sensitivity elsewhere: penalty 0.6 → about 311; ceiling 0.90 with penalty 0.2/0.4 → 232.8/246.2 active nodes, at or below ZeroScore's 250.0. So the "ZeroScore beats us" result is parameter-dependent.
8. **Reproducibility of the archived binary is not established.** `bin/simon` (SHA-256 `a6bb80f6…76d0a9`) is a Linux ELF built with go1.22.2 from `/home/smnaim/FGCS_Experiment_Handoff/revision_handoff/simulator` — a tree that is **not** in this repo. It is not byte-reproducible here (Windows host, Go 1.27.3), and I could not execute it. It does contain the revision config strings (`cpuNodeBonus`, `fgcs.example/soft-gpu-preference`).

**Unresolved:** what "probe fragmentation" maps to; the manuscript workload definition; archived Go raw logs; running the archived binary; LaTeX source (R1 glitches). See §12.

---

## 2. Repository and Build Provenance

| Item | Value |
|---|---|
| Repo state | The task said it was already cloned; the folder was empty, so I cloned and checked out `revision/fgcs-auditable-evaluation` (tracks `origin/...`). |
| HEAD | `90c66d9d9296e0432c0f0fdc79779d8aa5f5782a` |
| `git status --short` at start | empty (clean); no ignored files present |
| Go toolchain | `go1.27.3 windows/amd64`; `go.mod` says `go 1.15`; built with `-mod=vendor` |
| Build command | `go build -mod=vendor -o <out>/simon_head.exe ./cmd` (33 s) |
| Tests | `go test -mod=vendor ./pkg/simulator/plugin/ ./pkg/type/` pass; new `TestFgcsOverridePermIsValidPermutation` passes |

### Provenance table

| Artifact | Location | Hash / id | What it establishes | Limitation |
|---|---|---|---|---|
| Archived binary | `bin/simon` | SHA-256 `a6bb80f64f61d4fe3e77f61fd5e7c892d7c9cb6e2f5cb497b4780818bb76d0a9` | Linux ELF, `go1.22.2`, module `(devel)`, contains `cpuNodeBonus` and `fgcs.example/soft-gpu-preference` strings, i.e. built from revision-config code. Last committed in `90c66d9`. | Built from `/home/smnaim/FGCS_Experiment_Handoff/revision_handoff/simulator` (not in repo); no VCS stamp; SHA-256 not documented anywhere; could not be executed on this machine. |
| HEAD build (original source) | `go_audit_20261217/bin/simon_head.exe` | `64e068d4…ebef9bd1e5` | Build of unmodified HEAD source | Different OS/toolchain than archived binary; hash cannot match. |
| Instrumented build | `go_audit_20261217/bin/simon_instr.exe` | `1890378d…fded55d71` | HEAD + audit instrumentation (§6) | Audit-only. |
| Source patch | `go_audit_20261217/source_modifications.patch` | — | The only source edits made | — |
| Workloads (seeds 42/123/456/789/1011) | `go_audit_20261217/runs/workload_seed*/pod/pods.yaml` | `fdf258f9…`(42) `d9c746c6…`(123) `4b861a10…`(456) `3eae7328…`(789) `6022b03a…`(1011) | Generated by the repo's own `fgcs_reviewer_experiments/scripts/workload_generator.py::generate_synthetic_workload` | **Assumption:** that this is the manuscript's generator. Not documented. |
| Cluster | `data/node_yaml/openb_node_list_gpu_node.yaml` copied to `runs/workload_seed42/node/nodes.yaml` | `9a209aa0…` | 1,213 GPU nodes, 6,212 GPUs; histogram {1 GPU:24, 2:518, 4:54, 8:617} | CPU-only nodes (310, in `openb_node_list_all_node.csv`) are not used. |
| Scheduler configs | `go_audit_20261217/configs/scheduler_*.yaml` | zeroscore `7d94c12e…`, 000 `a2caa307…`, 011 `e64ab542…` | Exact wiring used | Written by me; no archived Go configs exist for the manuscript runs. |
| Per-run results | `go_audit_20261217/summary_all_runs.csv`, `aggregate_5seeds.csv`, `runs/*/` | placement SHA per run in CSV | New Go results | **[NEW]** |
| Prior Python audit | `decision_audit/*.md|csv|py`, `traces/` | — | Python-simulator audit | **Not** Go; see §5 for why it must not be mixed with Go results. |

**Source-to-binary relationship.** Cannot be established. Requirements for an exact rebuild (go1.22.2, Linux/amd64, same flags, the `revision_handoff` tree, documented SHA-256) are missing. Not attempted: installing go1.22.2 would require a download, and the archived binary's source tree is absent. Recommendation in §9/§10.

---

## 3. Go Scheduling Implementation

### 3.1 Proposed policy

**Call path.** `TierBinPackingScorePlugin.Score()` (`pkg/simulator/plugin/tier_bin_packing_score.go:209-229`) → builds `nodeRes`, `podRes`, optionally memory fraction (only if `MemoryWeight>0`, lines 217-225), reads annotation `fgcs.example/soft-gpu-preference` (line 226) → **`configuredRevisionScore()`** (`revision_tbp_config.go:40-80`).
`calculateTierBinPackingScore()` (`tier_bin_packing_score.go:245-316`) is the legacy scorer; it is **not called by `Score()`**, only by `tier_bin_packing_score_test.go`. The long header comment (lines 19-181) describes the legacy scorer (including a tier multiplier driven by the pod's GPU model) and is **not** what runs.

**Exact formula executed** (`configuredRevisionScore`), with `n.GpuNumber`, `numFree` = GPUs whose `MilliGpuLeft == 1000`:

```
s_gpu = (n.GpuNumber - numFree(n) + p.GpuNumber) / n.GpuNumber        (0 if n.GpuNumber==0)       [l.45-47]
s_cpu = (CPUcap - CPUleft + p.MilliCpu) / CPUcap                       (0 if CPUcap==0)             [l.48-50]
base  = wG*s_gpu + wC*s_cpu + wM*mem                                    [l.51]
if p.GpuNumber == 0:  base = 1 - s_cpu;  if CPUNodeBonus && n.GpuNumber==0: base *= 1.5   [l.52-57]
if Tier:    base *= TierMultiplier(tier(annotation), tier(node GPU model))               [l.58-62]
if Ceiling and max(s_gpu, s_cpu, mem) > ceilingValue:  base *= penalty                    [l.63-65]
if Lookahead and p.GpuNumber >= activation:                                              [l.66-78]
     r = numFree(n) - p.GpuNumber;  r<0 → return 0
     r==0 → *1.15 ;  r % remainder == 0 → *1.10 ;  else → *0.90
score = int64( clamp( round(base*100), 0, 100 ) )                                          [l.79]
if p.GpuNumber>0 && p.MilliGpu != 1000: return 0 (unsupported, l.41-43)
```

Defaults (`LegacyRevisionConfig`, `revision_tbp_config.go:25-27`): `wG=.625, wC=.375, wM=0, Tier=Ceiling=Lookahead=CPUNodeBonus=true, ceilingValue=.85, penalty=.40, activation=4, remainder=4`. The plugin is registered with weight 1000 in the YAMLs, so final framework scores are `score×1000`.

Answers to the audit questions (A1–A11):

| # | Answer |
|---|---|
| 1–3 | Formula above. |
| 4 | Config 000 (`tier:false, ceiling:false, lookahead:false`) leaves **active**: the weighted post-placement fill score; the 1.5× CPU-only-node bonus (only when `cpuNodeBonus:true`, which I kept at the legacy default; it only affects CPU-only pods and CPU-only nodes, and no CPU-only nodes exist in this 1,213-node cluster, so inactive here); integer rounding to 0–100; the clamp; the `r<0 → 0` guard is skipped (look-ahead off). |
| 5 | It reduces to a base weighted-utilisation score, **but** that base is a percentage-fill (bin-packing-by-fraction) score, rounded to 101 integer levels. Rounding creates large tie sets (383 of 493 seed-42 decisions have >1 top-scoring node). CPU-only pods use `1 - s_cpu` (spread-first), not the weighted base. |
| 6 | Active at 000: rounding/clamp. Inactive: bonus (no CPU-only nodes), penalty, look-ahead, tier. |
| 7 | See defaults above. |
| 8 | **Post-placement** fractions (`+p.GpuNumber`, `+p.MilliCpu`). |
| 9 | GPU and CPU jointly; memory only if `wM>0` (default 0). With `wM=0` memory is **ignored by the score and by the ceiling** (`mem` stays 0). Memory feasibility is still enforced by the NodeResourcesFit filter. |
| 10 | **Yes.** Capacity enters only through the denominators `n.GpuNumber` and `CPUcap`, so a node's size changes its score at identical absolute load (e.g. seed-42 first decision: a 2-GPU/64-core node scores 81, a 2-GPU/104-core node 74 for the same pod). |
| 11 | Infeasible nodes are removed by the Filter phase and never scored. Boundary: score clamped to [0,100]; zero-capacity denominators give 0; `r<0` returns 0; missing node resource returns an error status (`tier_bin_packing_score.go:211-213`). |

**Tier matching.** Applied only if the pod carries `fgcs.example/soft-gpu-preference` (`tier_bin_packing_score.go:226`); with no annotation `GpuTypeToTier("")` returns unknown and the multiplier is 1.0 (`pkg/type/gpu_tier.go:21-22,81-83`). So tier matching is **inert** on any workload without the annotation. **[V]** seed 42: config 100 ≡ 000 and 101 ≡ 001 (identical placement SHAs). Note that the Python generator *does* sample `gpu_spec`, but my YAML conversion deliberately emitted no annotation (manuscript: primary workload has none).

### 3.2 ZeroScore

| Question | Answer (source) |
|---|---|
| Implementation / registration | **No plugin named ZeroScore exists in the Go code** (`git grep` finds it only in the Python audit files). It is a scheduler config that disables all score plugins and enables none (`configs/scheduler_zeroscore.yaml`). |
| Score of feasible nodes | `prioritizeNodes`: `if len(g.extenders)==0 && !fwk.HasScorePlugins()` → every node gets **Score 1** (`vendor/.../core/generic_scheduler.go:480-491`). Confirmed in trace: `max=1, nTies=1080`. |
| Infeasible nodes | Removed in `findNodesThatFitPod` (Filter) and never scored. |
| Selection rule | `selectHost` (`generic_scheduler.go:187-212`): keep the highest score; on equal score keep the **lexicographically smallest node name** (`if ns.Name < selected`, line 201; the source comment at line 200 says so). So "lexicographic" **is** source-established, but over the *rewritten* names. |
| Iteration order | Irrelevant to the result (a min over names). Observed: the feasible-list order differed between runs/policies (e.g. first three candidates), yet placements were byte-identical. |
| Random seed | Yes, indirectly. `core.go:102` calls `rand.Seed(WorkloadTuningConfig.Seed)`; then `syncClusterResourceList` sorts nodes by original name and prefixes each with `fmt.Sprintf("%04d-", rand.Perm(n)[i])` (`simulator.go:480-488`). The prefix, not the original name, decides ties. |
| Node naming / creation order | Original name order determines which node gets which prefix only through the permutation; creation order follows the sorted order. |
| Single-feasible shortcut | If exactly one node passes the filters, scoring is skipped (`generic_scheduler.go:158-164`). |
| Pod order | `shufflePod:false` → sorted by creation-time annotation, then name (`simulator.go:846-880`); my pods carry no timestamp annotation so order = name = generator order. |

### 3.3 GPU allocation

- **Node selection** = Filter → Score → `selectHost` (above). Filter for GPU pods is `Open-Gpu-Share.Filter` (`open_gpu_share.go`), which also applies a **hard GPU-model filter** `IsNodeAccessibleToPodByType` (only relevant if a pod carries a GPU-model annotation; mine do not).
- **GPU-ID allocation.** Reserve → `updatePodGpuAnno` → `allocateGpuId` (`open_gpu_share.go:225-266`) → the function registered for `gpuSelMethod`. For TBP I set `gpuSelMethod: TierBinPackingScore`, mapped to `allocateGpuIdBasedOnTierBinPacking` (`tier_bin_packing_score.go:318-320`) → `simontype.AllocateExclusiveGpuId` (`pkg/type/resource.go:348-368`): **the first N whole-free GPU indices in ascending order**. For ZeroScore I used `best`, which for whole-GPU pods also calls `AllocateExclusiveGpuId` (`open_gpu_share.go:281-283`). So GPU-ID choice is identical across policies and is **not tier-aware**; it cannot cause a difference between policies.
- Exclusive vs shared: scorer assumes exclusive whole GPUs (returns 0 for `MilliGpu != 1000`); the workload is whole-GPU only (`gpu_milli: 1000`), so assumptions are consistent. The allocator panics if too few free GPUs (`resource.go:363-365`); no panic occurred.
- The first smoke run **crashed with a nil-pointer panic** (`open_gpu_share.go:257`) because `Open-Gpu-Share` had no `pluginConfig`; the configs in `scheduler_proposed_tierbinpacking.yaml` (existing repo file) also lack it. This is a config requirement, not a scheduling result.

---

## 4. Workload and Experimental Provenance

| Question | Finding |
|---|---|
| Cluster | `data/node_yaml/openb_node_list_gpu_node.yaml`: 1,213 nodes; GPU-count histogram {1:24, 2:518, 4:54, 8:617} = 6,212 GPUs **[V]** (`capacity_mix_seed42.txt`). Models P100/T4/V100M16/V100M32/G2/G3/A10 via `alibabacloud.com/gpu-card-model`. |
| 500 tasks | `generate_synthetic_workload(seed, 500)`: 455 GPU pods (91%) + 45 CPU-only (seed 42 **[V]**: 455 GPU pods). GPU counts drawn from `[1,1,1,2,2,4,4,8]`, CPU = n·{4,8,16}k milli, memory = n·{16,32,64} GiB; CPU-only pods CPU {2,4,8}k, mem {4,8,16} GiB. Deterministic via `random.seed(seed)` + `random.shuffle`. |
| Soft tier annotations | The Python generator samples `gpu_spec` (5/8 non-empty) but this is **not** emitted in the Go YAML; I emitted none (matches manuscript statement). Whether the manuscript's Go workload had annotations is **unknown**. |
| Same workload/initial state across policies | Yes in my runs: same `pods.yaml`, same node file, same seed (so the same `rand.Perm` prefix mapping; verified by identical node names across policies in traces). |
| 000–111 mapping | `tier / ceiling / lookahead` booleans in `pluginConfig` (`configs/scheduler_tbp_{bits}.yaml`). The manuscript's mapping is not archived; first bit = tier, second = ceiling, third = look-ahead as stated in the brief. |
| Seeds | The seed is passed to the Go simulator as `workloadTuningConfig.seed` (controls `rand.Seed` → node-name permutation) **and** to the Python generator (workload). `ratio: 0` disables workload inflation. The manuscript's mechanism is not archived. |
| Active nodes | Last `[Alloc]; Used nodes` log line (`pkg/simulator/analysis.go:76`). |
| Admission | Count of `pod ... is scheduled to node` lines (= 500 − unscheduled). |
| Fragmentation | Go logs two: `Frag ratio ... (origin)`/`Q124 ratio` and `Frag ratio ... (bellman)` (`analysis.go:70-71`), both from `pkg/utils/frag.go` using "typical pods" derived from the workload. **I cannot establish which one the manuscript calls "probe fragmentation"**; I report both. They are also distinct from physical, free or allocatable capacity: they measure idle-GPU-milli that cannot serve typical pod shapes. |
| Do CSVs/logs support manuscript tables? | **No** (§5). |

---

## 5. Existing Results Verification

### 5.1 Manuscript tables vs archived artifacts

`grep` for `249.4|274.0|22.75|356.2` across the repo (excluding vendor) hits only unrelated FGD CSVs. **Not verifiable.**

### 5.2 Internal consistency of Tables 7/9 **[V, arithmetic on MS values]**

| Check | Result |
|---|---|
| Proposed active nodes: (271+281+278+279+261)/5 | 274.0 ✓; SD 8.19 ✓ |
| Proposed admission (497+499+497+497+490)/5 = 496 | 99.2% ✓ |
| Proposed fragmentation mean | 22.748 ✓ |
| ZeroScore active nodes, Table 9 values 243/254/263/**263**/245 | mean **253.6**, SD 9.5 ✗ vs Table 7 (249.4 ± 9.0) |
| ZeroScore with seed-789 = **242** | mean 249.4 ✓, SD 8.96 ✓ |
| ZeroScore fragmentation with seed-789 ≈ 20.88 | mean 20.53 ✓, SD ≈ 0.32 (stated 0.31) |

Seed-789 ZeroScore in Table 9 duplicates seed 456's pair exactly → probable transcription error. **Action:** check the raw log for seed 789 and correct Table 9.

### 5.3 My Go re-runs vs manuscript **[NEW, not a reproduction]**

5 seeds, repo workload generator, no tier annotations (`aggregate_5seeds.csv`; "frag" = bellman ratio; origin/Q124 ratio in the CSV):

| Policy | Admission (mean) | Active nodes (mean ± SD) | frag-bellman % | [MS] admission / active / frag |
|---|---:|---:|---:|---|
| ZeroScore | 100.00 | 250.0 ± 8.7 | 22.76 | 100.00 / 249.4 ± 9.0 / 20.53 |
| Proposed 011 (≙ 111) | 99.24 | 288.2 ± 5.4 | 23.77 | 99.20 / 274.0 ± 8.2 / 22.75 |
| Config 000 | 99.12 | 364.0 ± 4.7 | 20.13 | 99.04 / 356.2 / 19.32 |

Per seed (admitted / active / frag-bellman): ZeroScore 42: 500/250/20.85; 123: 500/262/23.47; 456: 500/239/19.74; 789: 500/245/24.26; 1011: 500/254/25.48. Proposed-011: 496/289/22.76; 499/290/25.40; 495/280/21.30; 497/295/23.54; 494/287/25.85. Config 000: 494/367/18.39; 499/358/22.11; 495/364/17.42; 497/370/20.60; 493/361/22.12.

Agreement: ZeroScore active nodes (250.0 vs 249.4) and admission figures are close; direction and ordering (ZeroScore < 011 < 000 in active nodes; ZeroScore ≥ others in admission) match. Disagreement: 011 and 000 active nodes are 14 and 8 higher than [MS]; my per-seed fragmentation does not match any per-seed [MS] value; per-seed ZeroScore fragmentation is higher than the proposed in my seed 789 (−0.72) but lower in the other four. So **the manuscript numbers are not reproduced**, most likely because the manuscript used a different workload/binary/metric definition.

### 5.4 Factorial vs [MS] (seed-42 table first, then full five-seed table)

| Config | admitted / active / frag-bellman (seed 42, **[NEW]**) | [MS] 5-seed |
|---|---|---|
| 000 | 494 / 367 / 18.39 | 99.04% / 356.2 / 19.32 |
| 001 | 494 / 359 / 18.35 | 99.04% / **356.2** / 19.29 |
| 010 | 496 / 297 / 22.77 | 99.20% / 270.6 / 22.80 |
| 011 | 496 / 289 / 22.76 | 99.20% / 274.0 / 22.75 |
| 100 | 494 / 367 / 18.39 (≡ 000) | = 000 |
| 101 | 494 / 359 / 18.35 (≡ 001) | = 001 |
| 110 | 496 / 297 / 22.77 (≡ 010) | = 010 |
| 111 | 496 / 289 / 22.76 (≡ 011) | = 011 |

Verified interpretations: (1) tier matching has **no** effect (pairs 000/100, 001/101, 010/110, 011/111 have identical placement hashes) — **[V]**, as expected since no annotation. (2) Enabling the ceiling cuts active nodes by ≈70 and raises fragmentation by ≈4 pts, and raises admission by 2 pods — **[V on seed 42]**, matches [MS] direction. (3) **Not matched:** look-ahead. In [MS] 001 ≡ 000 and look-ahead adds +3.4 nodes on top of the ceiling; in my seed 42 look-ahead cuts 8 nodes at 000 (367→359) and 8 at 010 (297→289). (4) Config 000 is far worse than ZeroScore on active nodes in all 5 seeds (+96…+125) — **[V]** consistent with [MS] ("base policy responsible for most of the gap").

**Full five-seed factorial [NEW, all 8 configs × seeds 42/123/456/789/1011; `aggregate_full.csv`]**

| Config | Admission | Active nodes (mean ± SD) | Frag-bellman % | [MS] admission / active / frag |
|---|---:|---:|---:|---|
| 000 | 99.12 | 364.0 ± 4.7 | 20.13 | 99.04 / 356.2 / 19.32 |
| 001 | 99.12 | 354.8 ± 8.8 | 20.24 | 99.04 / 356.2 / 19.29 |
| 010 | 99.24 | 298.2 ± 3.3 | 23.78 | 99.20 / 270.6 / 22.80 |
| 011 | 99.24 | 288.2 ± 5.4 | 23.77 | 99.20 / 274.0 / 22.75 |
| 100 / 101 / 110 / 111 | = 000 / 001 / 010 / 011 | identical | identical | = same pairs |
| ZeroScore | 100.00 | 250.0 ± 8.7 | 22.76 | 100.00 / 249.4 / 20.53 |

Tier pairs have identical placement hashes in **all 5 seeds** **[V]**. The ceiling effect (about −66 active nodes, +3.6 pts fragmentation, +0.12 pts admission) matches [MS] in direction and size. **Look-ahead does not match [MS]:** here it lowers active nodes by about 9–10 (000→001: 364.0→354.8; 010→011: 298.2→288.2), whereas [MS] shows no change at 000/001 and +3.4 nodes at 010/011. Its fragmentation effect is about 0 in both. Do not state a look-ahead conclusion until the manuscript's binary/workload is identified.

### 5.5 Pre-existing Python audit (do not mix)

`decision_audit/decision_audit_report.md` (Python simulator, seeds 42/7/123/2024/999) reports `our_optimized` 206 active vs `ZeroScore` 276 — the **opposite** direction from the Go runs (proposed 288 vs ZeroScore 250). Reasons visible in that report: the Python scorer differs from the Go plugin (memory weights, CPU-only base, ceiling terms), and its "ZeroScore" is a reconstruction selecting the lexicographically **greatest** `sn` among raw (un-permuted) names, whereas Go picks the **smallest** among randomly-prefixed names. The Python results must not be cited for Go claims.

---

## 6. Seed-42 Decision-Level Experiment

**Setup.** `simon_instr.exe` = HEAD + env-gated instrumentation (`FGCS_DECISION_TRACE`, `FGCS_NODE_PERM`); both unset by default. Edits (full diff in `source_modifications.patch`):
1. `vendor/k8s.io/kubernetes/pkg/scheduler/core/generic_scheduler.go`: three guarded calls to `g.fgcsTrace(...)` (zero-feasible, single-feasible shortcut, after `selectHost`).
2. new `vendor/.../core/fgcs_trace.go` (writes JSONL; no `rand`, no reordering, no mutation).
3. `pkg/simulator/simulator.go`: import `os` and a 3-line guarded override of `randomIndex` (only if `FGCS_NODE_PERM` is set).
4. new `pkg/simulator/fgcs_perm.go` and `fgcs_perm_test.go`.
The vendored scheduler was edited because the plugin cannot see ZeroScore/final scores or ties. Scoring formulas, tie-breaking, iteration order, allocation and RNG use are untouched.

**Non-interference check [V]** (`runs/seed42_*_head_r1`, `*_instr_off`, `*_instr_on`): for both ZeroScore and config 000, placement-sequence SHA is identical across the HEAD build, the instrumented build with tracing off, and with tracing on (`962d729dd7c5…` ZeroScore, `978470c2f96a…` config 000). This is a run-level test; I did not add a `go test` that toggles tracing because the scheduler needs a whole simulator instance.

**Results, seed 42** (same workload, same node state):

| Run | Admitted | Active nodes | Frag-bellman | Frag-origin/Q124 | [MS] seed 42 |
|---|---:|---:|---:|---:|---|
| A: Proposed 000 | 494 | 367 | 18.39% | 6.44% | (000 mean 356.2) |
| B: ZeroScore | 500 | 250 | 20.85% | 8.27% | 500 / 243 / 20.734% |

Not identical to [MS], so by the brief's rule this is **not** called a reproduction; it is a Go-level re-implementation of the comparison on the repo's generator. Repeat runs are deterministic.

**Trace stats** (`divergence.py`): ZeroScore: 500/500 decisions have a full tie (score 1 for ~848 feasible nodes on average). Config 000: 383/493 scored decisions have a tie at the top (ties are created by integer rounding); 1 single-feasible shortcut; 6 failures. The two policies chose different nodes in **486 of 500** decisions.

**First divergence = decision 1** (`syn-pod-0000`, 2 GPUs, 32,000 m CPU, 128 GiB; 1,080 feasible nodes, both policies):
- ZeroScore: all 1,080 tie at score 1; selects `0000-openb-node-0315`, a 2-GPU **T4** node with 104,000 m CPU (smallest random prefix).
- Config 000: max score 81,000 (= 81 × weight 1000), 22 nodes tied; selects `0066-openb-node-0003`, a 2-GPU **P100** node with 64,000 m CPU: `0.625·1.0 + 0.375·(32/64)=0.8125 → 81`. The T4 node with 104 cores gets `0.625 + 0.375·(32/104)=0.740 → 74`, hence is not a maximum.
- Reason (source-based): ZeroScore ignores state and takes the smallest prefix; config 000 prefers the node whose post-placement fractions are highest, which favours the smaller-CPU node.

**Mechanism evidence (seed 42, `capacity_mix_seed42.txt`).** Active nodes by GPU capacity:

| Policy | 1-GPU | 2-GPU | 4-GPU | 8-GPU | total |
|---|---:|---:|---:|---:|---:|
| Cluster | 24 | 518 | 54 | 617 | 1,213 |
| ZeroScore | 5 | 88 | 5 | 152 | 250 |
| Config 000 | 24 | 163 | 54 | 126 | 367 |
| 010 / 011 (ceiling) | 2 | 51 | 49 | 195 / 187 | 297 / 289 |

Supports: (a) percentage-fill scoring spreads load across small nodes (all 1- and 4-GPU nodes used); (b) the ceiling penalises small nodes once they exceed 85% and pushes load to 8-GPU nodes, which explains the consolidation gain. Does **not** prove: that this is *the* cause of the active-node gap in every seed, or that a capacity-aware score would close it (untested).

**Admission failures (seed 42, `admission_failure_analysis_seed42.txt`).** All six config-000 rejections are **8-GPU pods needing 128 CPU cores**. Only ~20–39 nodes can host such a pod; ZeroScore still has 20–30 feasible hosts when config 000 has 0 (e.g. decisions 372, 407, 418, 433, 434, 458). So the scarce 8-GPU/high-CPU nodes were consumed earlier under config 000. Why config 000 consumes them earlier was not analysed; the claim stops at the observed fact. The first-divergence decision cannot be said to cause this (the divergence is at decision 1 and 486 decisions differ).

---

## 7. ZeroScore Node-Order Sensitivity

**Method.** The only order-like input that influences ZeroScore is the random name prefix (candidate iteration order cannot, as `selectHost` is order-independent). With `FGCS_NODE_PERM` I replaced only `rand.Perm` output with: `identity` (prefix = rank of original name), `reverse`, and three fixed private-RNG permutations `seed:1`, `seed:2`, `seed:3` (`rand.New(rand.NewSource(k)).Perm(1213)`). Node identities/capacities, workload and the simulator seed are unchanged. The default row is the original `rand.Perm` under seed 42.

| Prefix permutation (seed-42 workload) | ZeroScore adm / active / frag-bellman / origin | Config 000 adm / active / frag-bellman |
|---|---|---|
| original (seeded `rand.Perm`) | 500 / 250 / 20.85 / 8.27 | 494 / 367 / 18.39 |
| identity | 500 / 253 / 20.66 / 8.13 | 494 / 363 / 18.45 |
| reverse | 500 / **283** / 21.78 / 7.32 | 494 / 367 / 18.39 |
| seed:1 | 500 / 273 / 20.09 / 7.51 | 494 / 367 / 18.40 |
| seed:2 | 500 / 261 / 22.28 / 7.81 | 494 / 370 / 18.32 |
| seed:3 | 500 / 253 / 22.45 / 7.90 | 494 / 368 / 18.29 |

**Interpretation.** ZeroScore's active nodes vary by 33 (250–283) and fragmentation by 2.4 points depending purely on which nodes receive early prefixes; admission is unaffected. Config 000 varies by 7 nodes. The 000-vs-ZeroScore gap (≥ 80 nodes under every permutation) is therefore **not** an ordering artifact, but ZeroScore numbers should be reported as a distribution over permutations, not a single figure. Which node properties of the early-prefix set drive the 283 case was not analysed (hypothesis: early nodes' size mix). **Limitations:** one workload (seed 42); five permutations; this tests implementation dependence, not intrinsic scheduling quality; the identity ordering is correlated with original node numbering (which may correlate with hardware generation).

---

## 8. Parameter-Sweep Assessment

- **Original manuscript:** the factorial toggles ceiling ON/OFF only. Threshold 0.85 and penalty 0.40 are constants (`LegacyRevisionConfig`; comment `tier_bin_packing_score.go:119-120` says "chosen empirically from the Alibaba OpenB trace" with no archived Go sweep). Look-ahead activation 4, remainder 4, multipliers 1.15/1.10/0.90, weights .625/.375 are also fixed. **No Go-level sweep of threshold or penalty exists in the repo.**
- **Python-simulator sweeps exist** (`revision/results/E4_sensitivity.csv`: ceiling 0.80–0.90, penalty 0.30–0.50; `fgcs_reviewer_experiments/results/processed/E5_weight_sensitivity.csv`), but these use `scripts/simulator.py`, whose scorer differs from the Go plugin (see §5.5), so they do not support Go claims.
- **[NEW] 5-seed 3×3 grid** (config 011, seeds 42/123/456/789/1011, rows `grid_c*_p*` in `aggregate_full.csv`; admission is 99.24% in every cell). Mean active nodes ± SD:

| Ceiling \ Penalty | 0.20 | 0.40 | 0.60 |
|---|---:|---:|---:|
| 0.80 | 279.6 ± 7.2 | 289.4 ± 7.6 | 313.2 ± 10.5 |
| **0.85** | 281.8 ± 6.3 | **288.2 ± 5.4** | 310.8 ± 8.7 |
| 0.90 | **232.8 ± 10.5** | **246.2 ± 10.5** | 312.0 ± 8.5 |

ZeroScore = 250.0 ± 8.7. Fragmentation (bellman) ranges 21.1–24.1% and moves opposite to active nodes (penalty 0.6 → about 21.1%; penalty ≤ 0.4 → 23.5–24.1%). A seed-42 probe (config 011; ceiling 0.70 → 351, 0.95 → 243; penalty 0.8 → 348 active nodes) lies outside the grid.
Reading: 0.85/0.40 sits on a plateau for ceilings 0.80–0.85 and penalties 0.2–0.4, so the setting is not a knife-edge there. But the result is **sensitive**: penalty 0.6 costs about 22–25 nodes, and at ceiling 0.90 with penalty ≤ 0.4 the proposed policy uses **fewer active nodes than ZeroScore** (232.8 clearly; 246.2 is within one SD). So "ZeroScore beats the proposal" holds for the configured 0.85/0.40, not for every parameter choice. Limits: 5 seeds, one workload family, only ceiling/penalty varied.

---:|---:|---:|---:|---:|
| 0.70 | 0.40 | 496 | 351 | 20.99 |
| 0.80 | 0.40 | 496 | 287 | 22.39 |
| **0.85** | **0.40** | 496 | **289** | 22.76 |
| 0.90 | 0.40 | 496 | 247 | 22.58 |
| 0.95 | 0.40 | 496 | 243 | 22.63 |
| 0.85 | 0.20 | 496 | 286 | 23.06 |
| 0.85 | 0.60 | 496 | 310 | 19.79 |
| 0.85 | 0.80 | 494 | 348 | 18.44 |

Active nodes are insensitive between ceiling 0.80–0.85 and penalty 0.2–0.4, then rise sharply for ceiling ≤ 0.70 or penalty ≥ 0.6, and fall *below* ZeroScore (250) at ceiling ≥ 0.90. One seed, one workload: this is a sensitivity probe, not a robustness result. A 5-seed, 3×3 grid (≈45 runs ≈ 15 min at 4 parallel) would be an adequate extension.

---

## 9. Reviewer-by-Reviewer Response Recommendations

| Reviewer concern | Evidence available | What we can claim | What we cannot claim | Recommended manuscript action |
|---|---|---|---|---|
| **R1** formatting glitches (`[[82, 876, …]]` in §2.2, §4.2) | No LaTeX source in the repo (`.tex` files are only `tables/`, `revision/tables/`); `grep -F "[[82"` finds nothing; the submitted PDF is the only manuscript copy. | Nothing about source location. | Cannot give file/line. | Search the LaTeX source for `[[` and unresolved `\cite`/`\ref`/`\nocite` output (typically a malformed `\cite` or a Python list printed into the `.tex`). Run `grep -n "\[\[" *.tex`; correct and recompile. |
| **R2** abstract/title overstates tier matching | Tier multiplier is inert without the `fgcs.example/soft-gpu-preference` annotation (`tier_bin_packing_score.go:226`; seed-42 pairs 000/100 etc. identical). | The evaluated gains come from the base fraction score + ceiling (+ small look-ahead). Tier matching is implemented but **not exercised** by the primary workload. | That tier matching improves anything on this evidence. | Reword title/abstract (§10): do not credit tier matching; describe it as an unvalidated optional component; if desired, add an annotated-workload experiment. |
| **R3** ZeroScore beats the proposal | Source: ZeroScore = all scores 1 + min-name tie-break = first-fit over a seeded random order. Runs: ZeroScore fewer active nodes and 100% admission in 5/5 seeds; config 000 +96…+125 nodes; trace: 000 activates all 1/4-GPU nodes. | (i) Observed: ZeroScore beats all variants on active nodes on this workload. (ii) Source-verified: ZeroScore is first-fit by random name prefix. (iii) Trace-supported: percentage-fill scoring spreads over small nodes. | That percentage scoring *causes* the gap in all seeds (no counterfactual); that ZeroScore is intrinsically better (it varies 250–283 with node ordering). Do **not** call the policy "consolidation-first" without qualification: its active-node count is higher than first-fit. | Re-frame as a trade-off study; present the first-fit explanation; report ZeroScore over several permutations; optionally run a capacity-aware-score counterfactual. |
| **R3b** qualitative case study | Seed-42 trace supports a worked example: decision 1 (2-GPU pod, 22-way tie, selected 64-core P100 vs ZeroScore's 104-core T4) plus the capacity-mix table and the 8-GPU/128-core rejection sequence (decisions 372–458). | A concrete small-vs-large-node placement illustration. | A single decision explains the aggregate outcome. | Use decision 1 and the capacity-mix table as the case study. |
| **R4** parameter sensitivity | No Go-level sweep in the original; Python sweeps with a different scorer; new 5-seed Go 3×3 grid (§8). | Only 0.85/0.40 were evaluated in the manuscript; the new grid shows a plateau near it but large changes at penalty 0.6 and ceiling 0.90. | General robustness; optimality; that the ZeroScore gap is parameter-independent (at ceiling 0.90 it disappears). | State that thresholds were fixed; add the §8 grid as additional evidence, noting it used the repo generator. |
| **R5** source availability | Repo public; HEAD builds and tests pass; archived `bin/simon` has an unreproducible provenance (go1.22.2/Linux, external tree, no documented hash). | Source of the plugin, configs and OpenB node/pod traces are available; HEAD compiles with Go 1.27.3 vendored. | That the archived binary is reproducible from this repo; that Tables 7/9 are reproducible from archived artifacts. | Archive the exact commit, binary SHA-256, configs, workload generator invocation, raw logs, and a tagged release (see §10). |

---

## 10. Suggested Manuscript Changes

**Abstract framing.** "We evaluate a utilisation-aware bin-packing scoring policy for GPU scheduling in heterogeneous Kubernetes clusters, comprising (i) a weighted post-placement utilisation score, (ii) a soft utilisation ceiling, and (iii) a look-ahead term for multi-GPU requests. A GPU-tier matching component is implemented but is inactive on the evaluated workload, which carries no soft tier preference; its effect is therefore not evaluated. On a 1,213-node OpenB cluster with 500-task workloads over five seeds, the ceiling reduces active nodes by about 70 relative to the base score at the cost of higher measured fragmentation, while a first-fit reference (ZeroScore) achieves fewer active nodes and full admission; we analyse why."
(Replace "tier-matched" in the title with a neutral term, e.g. "Utilisation-aware bin-packing with look-ahead for GPU scheduling in heterogeneous Kubernetes clusters".)

**Mechanism explanation.** "The base score ranks nodes by post-placement GPU and CPU utilisation *fractions*. Because the denominators are node capacities, a small node reaches a high fraction sooner than a large node at the same absolute load. In our seed-42 trace the base score activated all 24 one-GPU and all 54 four-GPU nodes, whereas ZeroScore — which in the simulator assigns every feasible node the same score and breaks ties by the smallest (randomly prefixed) node name, i.e. first-fit in a random order — activated 5 and 5 and concentrated load on 8-GPU nodes. The ceiling term penalises nodes above 85% utilisation and thereby shifts load toward larger nodes. We have not tested a capacity-aware variant, so we present this as a trace-supported explanation, not a proven cause."

**Experimental methodology.** State: workload generator and its parameters (91% GPU pods; GPU-count weights `[1,1,1,2,2,4,4,8]`; no tier annotation), seeds and what they control (`rand.Seed` → node-name permutation; generator seed), the ZeroScore definition and tie-break (including the random prefix), the exact definition of "active nodes", "admission" and "probe fragmentation", and that results are produced with the Go simulator build identified by commit and SHA-256. Report ZeroScore across several node-order permutations.

**Limitations.** "Tier matching was not exercised. Thresholds (0.85, 0.40) and look-ahead constants were fixed, not swept, in the primary experiments. Workloads are synthetic 500-task sets on a 1,213-GPU-node cluster; admission differences of 0–10 tasks per seed are small. The reference policy ZeroScore is order-dependent in the simulator. Fragmentation is a typical-pod probe measure and is not interchangeable with physical or free capacity."

**Reproducibility statement.** "The simulator source, scheduler plugin, scheduler configurations, workload generator and OpenB node list are available at <repository>, commit `<hash>`. Results were generated with the Go simulator built from that commit (`go build -mod=vendor ./cmd`, Go `<version>`), binary SHA-256 `<hash>`. Raw logs and the decision traces for seed 42 are archived at `<DOI>`." (Fill the placeholders only after you decide which binary the tables come from. Do **not** claim bit-exact reproducibility of the originally archived binary.)

---

## 11. Draft Reviewer Response Text

(Placeholders in brackets; no reviewer quotations invented.)

**Formatting glitches (R1).** "We thank the reviewer for spotting this. The stray text originated from [cause once the LaTeX source is inspected] in Sections 2.2 and 4.2 and has been removed [Section 2.2, Page X; Section 4.2, Page Y]. We re-checked the manuscript for similar artifacts."

**Abstract/title framing (R2).** "We agree. In the primary workload no pod carries a soft GPU-tier preference, so the tier-matching multiplier is inactive, and our factorial experiment confirms that enabling it changes no placement. We have revised the title and abstract so they no longer credit tier matching, and we describe it as an implemented but unvalidated component [Abstract; Section X]. The reported effects are attributable to the weighted utilisation score, the utilisation ceiling and, to a small extent, the look-ahead term."

**ZeroScore comparison and mechanism (R3).** "We have analysed the reference policy at the decision level. In the simulator, ZeroScore assigns the same score to all feasible nodes and the framework breaks ties by the smallest node name; since node names carry a seeded random prefix, ZeroScore behaves as first-fit over a random node order. This yields strong consolidation (fewer active nodes and full admission in all five seeds). Our base score, by contrast, ranks nodes by post-placement utilisation fractions, which in the seed-42 trace spread load onto small nodes (all one- and four-GPU nodes were activated, versus five each under ZeroScore). The utilisation ceiling reduces this effect (about 70 fewer active nodes) at the cost of higher measured fragmentation. We have therefore re-framed the contribution as a consolidation-versus-fragmentation trade-off study and no longer claim superiority over ZeroScore [Section X]. We also report ZeroScore over several node orderings (250–283 active nodes on seed 42) to show that its numbers are order-dependent. A capacity-aware counterfactual is left as future work."

**Case study (R3).** "Section [X] now walks through the first scheduling decision of seed 42 and the 8-GPU admission failures [Section X, Page Y]."

**Parameter sensitivity (R4).** "In the original experiments the ceiling threshold (0.85) and penalty (0.40) were fixed; only an ON/OFF switch was evaluated. We have added a sensitivity analysis [Table X] showing that active nodes change little for thresholds 0.80–0.85 and penalties 0.2–0.4 (about 280–290), but rise to about 311 at penalty 0.6 and fall to 233–246 at threshold 0.90, trading against higher fragmentation. We do not claim these values are optimal."

**Source code (R5).** "The code, configurations, workload generator and instructions to rebuild the simulator are available at <repository>, commit `<hash>` [Section X]. We list the Go version, binary hash and seeds used for each table."

---

## 12. Remaining Work Before Resubmission

**Essential**
1. Locate the Go raw logs/binary used for Tables 7/9 and the factorial; verify Table 9 seed-789 ZeroScore (expected ≈ 242 active nodes, not 263).
2. Identify the manuscript's workload generator and the exact "probe fragmentation" definition (Go `bellman` vs `origin/Q124`); rerun if needed.
3. Fix R1 glitches in LaTeX; reword title/abstract (§10).
4. Decide the binary of record; record its SHA-256, commit and Go version; avoid claiming reproducibility of `bin/simon`.

**Materially strengthening**
5. Factorial and sensitivity over five seeds are done (§5.4, §8). Still needed: repeat them on the manuscript's own workload/binary once identified.
6. Run ZeroScore over ≥ 10 permutations for all five seeds and report the distribution.
7. Counterfactual: a capacity-aware (absolute free-GPU) bin-packing score to test the small-node hypothesis.
8. Run the archived binary on a Linux host (go1.22.2 toolchain) on seed 42 and compare placements with this audit's `simon_head.exe`.

**Optional**
9. An annotated-workload experiment (set `fgcs.example/soft-gpu-preference`) to evaluate tier matching at all.
10. Clean up the Python/Go split: label every Python-simulator result clearly or retire it.

---

## 13. Reproduction Instructions (Windows PowerShell)

```powershell
cd C:\Users\HP\Documents\SM_Naim
git clone https://github.com/smnaimcs/kubernetes-scheduler-simulator.git
cd kubernetes-scheduler-simulator
git checkout revision/fgcs-auditable-evaluation
git rev-parse HEAD          # expect 90c66d9d9296e0432c0f0fdc79779d8aa5f5782a
go version
# NOTE: the instrumentation/override files are uncommitted; the patch application below was not re-tested from a clean clone
# (the run scripts are bash; use Git Bash):
git apply fgcs_reviewer_experiments\decision_audit\go_audit_20261217\source_modifications.patch   # for tracked-file edits; new files are in the patch too
go build -mod=vendor -o fgcs_reviewer_experiments\decision_audit\go_audit_20261217\bin\simon_head.exe ./cmd
```

The harness scripts are bash and were run in Git Bash from the repo root:

```bash
A=fgcs_reviewer_experiments/decision_audit/go_audit_20261217
python -I $A/scripts/make_configs.py $A/configs
# one run: <binary> <config> <seed> <run-tag> [trace 0|1] [FGCS_NODE_PERM value]
$A/scripts/run_one.sh $A/bin/simon_instr.exe zeroscore 42 seed42_zeroscore_instr_on 1
$A/scripts/run_one.sh $A/bin/simon_instr.exe tbp_000   42 seed42_tbp_000_instr_on 1
$A/scripts/run_one.sh $A/bin/simon_instr.exe zeroscore 42 seed42_zeroscore_perm_reverse 0 reverse
python -I $A/scripts/summarize.py $A/runs > $A/summary_all_runs.csv
python -I $A/scripts/divergence.py $A/runs seed42_zeroscore_instr_on seed42_tbp_000_instr_on
python -I $A/scripts/capacity_mix.py $A/runs
$A/scripts/batch.sh        # factorial, other seeds, node-order tests (~15 min)
$A/scripts/batch_full.sh   # remaining factorial configs + 5-seed 3x3 grid (~6 min)
$A/scripts/batch_sens.sh   # 8-run ceiling/penalty probe (its 8 configs were generated by an inline script calling make_configs.py's tbp(); the resulting YAMLs are in configs/scheduler_tbp_sens_*.yaml)
```

Expected seed-42 results (deterministic): ZeroScore 500/250/20.85%; config 000 494/367/18.39%. Each run takes ≈ 17 s; `run_one.sh` refuses to overwrite an existing run directory.

---

## 14. Evidence and Artifact Index

All paths under `fgcs_reviewer_experiments/decision_audit/go_audit_20261217/` unless noted.

| File | Content |
|---|---|
| `summary_all_runs.csv` | admitted / unscheduled / active nodes / used GPUs / both fragmentation ratios / placement SHA for all run directories (incl. 2 smoke runs) |
| `aggregate_5seeds.csv`, `aggregate_full.csv` | 5-seed aggregates; the latter covers ZeroScore, all 8 factorial configs and the 9-cell grid |
| `capacity_mix_seed42.txt` | active-node and selected-node GPU-capacity mix, seed 42 |
| `admission_failure_analysis_seed42.txt` | the six 8-GPU rejections and feasible-set sizes |
| `source_modifications.patch` | every source change made (tracked edits + 3 new files) |
| `go_audit_hashes.txt` | SHA-256 of binaries, workloads, node file, configs |
| `bin/simon_head.exe`, `bin/simon_instr.exe` | builds used |
| `configs/` | 8 factorial configs, ZeroScore, 8 sensitivity configs |
| `scripts/` | `gen_workload.py`, `make_configs.py`, `cluster_config.py`, `run_one.sh`, `batch.sh`, `batch_sens.sh`, `summarize.py`, `divergence.py`, `capacity_mix.py` |
| `runs/<tag>/` | per run: `stdout.txt`, `stderr.txt` (full simulator log), `placements.txt`, `cluster.yaml`, `exit.txt`; `trace.jsonl` (62 MB each) for the 9 traced seed-42 `*_instr_on` runs |
| `runs/workload_seed*/` | generated pod/node YAML and `workload.json` |
| Source references | `pkg/simulator/plugin/tier_bin_packing_score.go:209-229,245-320`; `revision_tbp_config.go:25-80`; `pkg/type/gpu_tier.go`; `vendor/k8s.io/kubernetes/pkg/scheduler/core/generic_scheduler.go:158-164,187-212,480-491`; `pkg/simulator/simulator.go:480-488,846-880`; `pkg/simulator/core.go:102`; `pkg/simulator/plugin/open_gpu_share.go:225-283`; `pkg/type/resource.go:348-368`; `pkg/simulator/analysis.go:70-76` (line numbers as at HEAD `90c66d9`; `simulator.go` shifts by +1/+3 lines after the audit patch) |
| Pre-existing files (untouched) | `decision_audit/*` (Python audit), `results/`, `revision/`, `bin/simon` |

**Source modifications made (complete list):** the four edits in §6. No scoring, tie-break, ordering, allocation or RNG code was changed; the instrumentation is off unless the two environment variables are set.
