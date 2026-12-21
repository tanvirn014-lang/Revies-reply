# Provenance and Numerical-Consistency Audit (2026-12-17)

Tags: **[MS]** manuscript-reported (taken from the task briefs; see §5 caveat) · **[ORIGINAL]** recovered original artifact · **[NEW]** previous audit's new Go harness · **[UNKNOWN]** unresolved.
No experiment was run in this audit. No existing file, commit or branch was modified; all output is in this directory.

---

## 1. Executive summary

1. **The Table 7 / Table 9 inconsistency is not resolved, and cannot be resolved from anything accessible.** The original per-seed outputs (raw logs) do not exist in any location I can reach. Nothing here is `[ORIGINAL]` for Tables 7/9 or the factorial.
2. **What the arithmetic shows (on the values you transcribed, `[MS]`, unverified against a manuscript file):**
   - Proposed: every Table 7 figure is reproduced (nodes 274.0, SD 8.19 sample; fragmentation 22.748, SD 0.301 sample; admission 99.20%).
   - ZeroScore **fragmentation is consistent**: mean 20.525 (exactly half-way, so it rounds to 20.53 only with round-half-up), sample SD 0.314 ≈ 0.31. **This contradicts the task statement** that the five fragmentation values "do not average to 20.53". They do, in this transcription. In the *previous* brief, seed-456 fragmentation was `20.321` (duplicating seed 789); that gave mean 20.418 and made the previous report infer a seed-789 fragmentation of ≈ 20.88. **That inference is withdrawn**: the two briefs transcribe seed 456 differently, so the manuscript value must be checked directly.
   - ZeroScore **active nodes are inconsistent**: `243, 254, 263, 263, 245` → mean 253.6 (sample SD 9.53), not 249.4 ± 9.0. A single changed entry could repair it, but **either seed 456 or seed 789 (both 263) would have to become 242**, and a change to any other seed would also work (222/233/224). Arithmetic cannot say which entry, or whether the error is in Table 7 instead.
3. **Provenance:** the original Go source tree, workload definition, ZeroScore config, seeds-to-pipeline mapping, commands and raw logs are all **not found / referenced-but-unavailable**. Only the binary `bin/simon` exists, and its embedded build path points to a directory outside the repo.
4. **Fragmentation metric:** a candidate has been found that the previous audit missed. The HEAD source (and the archived binary, by embedded string) supports a **frozen probe**: `TypicalPodsConfig.ProbeFile` (`pkg/api/v1alpha1/types.go:55`, `pkg/simulator/analysis.go:219-231`) replaces the workload-derived "typical pods" by a fixed list loaded from JSON. That is the likeliest meaning of "probe fragmentation", but **which formula (`origin` or `bellman`) the tables use, and which probe file, is [UNKNOWN]**.
5. **Manuscript text/tables:** the only manuscript file in the repo is the *originally submitted* PDF (title "Mitigating GPU fragmentation …"). It contains no ZeroScore, no Table 7/9, no factorial. The revised manuscript ("Admission, consolidation, and fragmentation trade-offs …") is **not in the repository**; I could not verify any transcribed value against it.

---

## 2. Search scope and commands executed

Raw outputs: `search_git.txt`, `search_git2.txt`, `search_values.txt`, `binary_strings.txt`.

| Scope | Command / method | Result |
|---|---|---|
| Git refs/history | `git branch -a; git tag; git stash list; git reflog; git log --all` | Branches `main`, `revision/fgcs-auditable-evaluation` (+ remotes). No tags, no stash, reflog has 2 entries. `origin/main` = `ebfb16e` = merge of PR #1 whose parents are `978c696` and `90c66d9` (HEAD); `git diff --stat 90c66d9 origin/main` is empty, i.e. **no extra content on main**. No file in any commit matching `zero|handoff|factorial|table7|table9|.log` besides items listed in §3. |
| Tracked tree | `git ls-files` review of `experiments/`, `revision/`, `fgcs_reviewer_experiments/`, `scripts/`, `results/`, `tables/` | Only the Python-simulator lineage (see §3). |
| Archives | `unzip -l / unzip` of `fgcs_reviewer_experiments.zip` (excluding its `.env`, which I did not read) and `revision/analysis.zip` into `extracted_zip/`, `extracted_analysis_zip/` | Python scripts, workloads for seeds 42/7/123/2024/999, logs E1–E10, smoke logs. No Go runner outputs for the manuscript seeds. |
| Local disk | PowerShell recursive search of `Documents`, `Downloads`, `Desktop` for `*handoff*`, `*FGCS*`, `*zeroscore*`, `*.tex` | Only this repo (+ unrelated projects). **No `FGCS_Experiment_Handoff` / `revision_handoff` directory exists on this machine.** The path in the binary is a Linux path (`/home/smnaim/...`); it is not reachable here. |
| Value search | `grep -F` for each Table 9 fragmentation value across all non-vendor files | Only substring hits inside unrelated 17-digit floats of the 2023 upstream FGD file `experiments/analysis/expected_results/analysis_frag_ratio_discrete.csv` (e.g. `20.73444444444`); **not** evidence of anything. |
| Manuscript text | `pdftotext FGCS-S-26-04466_manuscript.pdf` → `manuscript_submitted.txt`; docx/txt response letters searched for `ZeroScore, 249.4, 20.53, 274.0, Table 9, probe fragmentation, 1011` | 0 hits in all of them. |
| Binary | `go version -m bin/simon`; `strings -a bin/simon` → `binary_strings.txt` | go1.22.2; 2,174 embedded paths under `/home/smnaim/FGCS_Experiment_Handoff/revision_handoff/simulator`; 0 occurrences of "ZeroScore"; contains `frozen probe` strings (2) and both `(origin)` and `(bellman)` log formats. |

**Limits of the search:** I can only see this machine, the cloned repo and local git objects. I did not `git fetch`, so refs on GitHub newer than the local clone are unchecked. Other machines (the Linux host `smnaim`, the "remote" `srahman@10.100.222.161` named in `fgcs_reviewer_experiments/README.md`) are inaccessible. Absence here is not proof that the artifacts never existed.

---

## 3. Recovered artifact inventory

| Artifact | Status | Evidence / what exists |
|---|---|---|
| Original Go source | **Referenced but unavailable** | Binary build path `/home/smnaim/FGCS_Experiment_Handoff/revision_handoff/simulator` (`binary_strings.txt`). HEAD (`90c66d9`) source is *a* candidate, not proven equal: the binary has the revision-config strings (`cpuNodeBonus`, `fgcs.example/soft-gpu-preference`) and the frozen-probe code that HEAD also has, which is consistent with, but does not prove, HEAD ≈ the build. No VCS stamp in the binary. |
| Workload generator | **Partially recovered** | Python `fgcs_reviewer_experiments/scripts/workload_generator.py::generate_synthetic_workload` (and the near-duplicate `experiments/workload_generator.py`, `revision/scripts/…`). Whether the Go tables used it is **[UNKNOWN]**: its manuscript seeds (42,123,456,789,1011) appear only in the *Python* `run_experiment.py` (`experiments/run_experiment.py:277,403`; `revision/scripts/run_experiment.py:300,426`). The `fgcs_reviewer_experiments` lineage uses seeds 42/7/123/2024/999 (`fgcs_reviewer_experiments/results/raw/E1_multiseed_raw.csv`). |
| Workload input files | **Not found** for seeds 456/789/1011. `fgcs_reviewer_experiments.zip` has `workloads/syn_seed{42,123,2024,7,999}.csv` only; `E1_multiseed` seeds are not the manuscript's. |
| Cluster configuration | **Partially recovered** | `data/node_yaml/openb_node_list_gpu_node.yaml` (1,213 nodes) and `data/csv/openb_node_list_gpu_node.csv` are in the repo; that the manuscript used exactly these is not documented. |
| Proposed-policy configuration | **Partially recovered** | Code defaults `LegacyRevisionConfig` (`pkg/simulator/plugin/revision_tbp_config.go:25-27`). No archived YAML with the `pluginConfig` actually used for Tables 7/9; `fgcs_reviewer_experiments/configs/scheduler_proposed_tierbinpacking.yaml` has no `Open-Gpu-Share` `pluginConfig` (it makes the simulator panic, per the previous audit). |
| ZeroScore configuration | **Not found** | No plugin and no YAML named ZeroScore anywhere except the Python audit's reconstruction (`decision_audit/audit_decisions.py`). The binary contains no "ZeroScore" string, consistent with it being a config (all score plugins disabled), but that is an inference. |
| Random seeds / entry points | **Partially recovered** | In Go: `rand.Seed(WorkloadTuningConfig.Seed)` (`pkg/simulator/core.go:102`) controls the node-name permutation (`simulator.go:484-488`). The mapping of the manuscript seeds to Go configs is **not found**. |
| Experiment commands / environment | **Not found** for the Go tables. Only the Python runners (`run_all.sh`, `README.md`). |
| Raw per-seed outputs (admission, nodes, fragmentation) | **Not found** | See §5. The only per-seed files for seeds 456/789/1011 are the Python-lineage `revision/results/E1_multiseed.csv` (columns `default_*` / `opt_*`, no ZeroScore; proposed nodes 277, 275, 277, 282, 265 ≠ Table 9). **Python lineage; not original Go; not a match.** |
| Aggregation procedure | **Not found** | No script computes Table 7/9. Sample vs population SD can only be inferred (§5: Proposed SDs match the *sample* formula). |
| Binary | **Partially recovered** | `bin/simon`, SHA-256 `a6bb80f64f61d4fe3e77f61fd5e7c892d7c9cb6e2f5cb497b4780818bb76d0a9`; ELF, go1.22.2, module `(devel)`. Not executed (no Linux userland here: the only WSL distro is `docker-desktop`, where it failed with `not found`). |

---

## 4. Original source and binary provenance

- `bin/simon` was committed in `90c66d9` ("rev 2", 2026-12-17) replacing a larger earlier binary (`git show --stat 90c66d9`: 66,920,335 → 65,473,275 bytes). Earlier history only has 2023 upstream binaries.
- Build metadata: Go 1.22.2, linux/amd64, path `/home/smnaim/FGCS_Experiment_Handoff/revision_handoff/simulator`. Source revision: **[UNKNOWN]** (no `vcs.revision`).
- Does a binary match prove source provenance? No. I could build HEAD only with Go 1.27.3 on Windows (`go_audit_20261217/bin/simon_head.exe`), so no hash comparison is meaningful, and I did not install go1.22.2.
- What the binary *does* establish: it contains the exact `(origin)`, `(bellman)` and `[Alloc]; Used nodes` log formats and the frozen-probe loader, so it emits the same metric families as HEAD.

---

## 5. Table 7 versus Table 9 reconciliation

**Caveat on inputs.** Per instruction 6 of the brief I tried to verify the transcription against "the actual manuscript file". **That file is not accessible** (§2). Input values are therefore `[MS]` as typed in the brief. Note the two briefs disagree on seed-456 ZeroScore fragmentation (20.321 earlier, 20.857 now), so at least one transcription is wrong.

Script: `scripts/reconcile_table7_table9.py`; output `reconciliation.csv` (all rows; "original raw-log value" = UNAVAILABLE for every row).

| Metric | Table 7 `[MS]` | Recomputed from Table 9 `[MS]` | Original raw-log value | Status | Evidence |
|---|---:|---:|---|---|---|
| Proposed admission | 99.20% | 99.20% (496/500) | [UNKNOWN] | Consistent | `reconciliation.csv` |
| Proposed active nodes, mean | 274.0 | 274.000 | [UNKNOWN] | Consistent | idem |
| Proposed active nodes, SD | 8.2 | 8.185 sample; 7.321 population | [UNKNOWN] | Consistent with **sample** SD only | idem |
| Proposed fragmentation, mean | 22.75% | 22.7476 | [UNKNOWN] | Consistent | idem |
| Proposed fragmentation, SD | 0.30 | 0.3014 sample; 0.2696 population | [UNKNOWN] | Consistent with sample SD | idem |
| ZeroScore admission | 100% | 100.00% | [UNKNOWN] | Consistent | idem |
| **ZeroScore active nodes, mean** | **249.4** | **253.600** | [UNKNOWN] | **MISMATCH (Δ = 4.2)** | idem |
| **ZeroScore active nodes, SD** | **9.0** | 9.529 sample; 8.523 population | [UNKNOWN] | **MISMATCH** (neither SD gives 9.0) | idem |
| ZeroScore fragmentation, mean | 20.53% | 20.525 (exactly half-way) | [UNKNOWN] | Consistent **only** with round-half-up; would print 20.52 under banker's/truncation | idem |
| ZeroScore fragmentation, SD | 0.31 | 0.3136 sample; 0.2805 population | [UNKNOWN] | Consistent with sample SD | idem |

**Aggregation convention.** A single convention — arithmetic mean of the five per-seed values and **sample (n−1)** SD — reproduces every Proposed figure and the ZeroScore fragmentation figures. No convention (population SD, trimmed/median, pooling) reproduces ZeroScore nodes 249.4 ± 9.0 from `243, 254, 263, 263, 245`. Admission uses the denominator 500 per seed.

**Diagnostic only (not evidence).** To obtain mean 249.4, the five-value sum must be 1247, i.e. one entry changed so that the sum drops by 21: seed 456 → 242, seed 789 → 242 (both currently 263), or seed 42 → 222, 123 → 233, 1011 → 224. With 242 the sample SD would be 8.96 (≈ 9.0), which is *consistent* with Table 7, but that is a property of Table 7 itself and does not show which seed, if any, is wrong. Equally possible: Table 7's ZeroScore nodes line came from a different run set than Table 9 (e.g. a re-run), or Table 9 contains duplicated 263. **Likely source: [UNKNOWN].**

---

## 6. Seed-789 investigation

- The only evidence of a duplicate is internal to the transcribed tables: seeds 456 and 789 both read **263** for ZeroScore nodes (and, in the *earlier* transcription, both **20.321** for fragmentation). The current transcription has 456 fragmentation = 20.857 vs 789 = 20.321, so the fragmentation duplicate may be a transcription artifact, not a manuscript one.
- Because the duplicate sits on **either** seed 456 or seed 789, the earlier statement "seed 789 should be 242" was too specific. The arithmetic supports "one of the two 263s", nothing more.
- Searched for seed-specific files, headers, workload hashes, loop/output-naming logic and manual aggregation for seeds 456/789 in the Go pipeline: **nothing exists to inspect.** The Python lineage loops over seeds 42,123,456,789,1011 and writes one row per seed (`experiments/run_experiment.py:277-300`); its `revision/results/E1_multiseed.csv` rows for 456 and 789 differ in every column (277 vs 282 nodes etc.), so no duplication there, but this lineage is not the Table 9 source.
- [NEW] note, for transparency only: in the previous audit's harness seeds 456 and 789 produced different workloads (different `pods.yaml` hashes) and different ZeroScore results (239 vs 245 nodes). That says nothing about the manuscript.
- **What can be established:** the transcribed Table 9 ZeroScore column is internally inconsistent with Table 7. **What cannot:** which seed or table is at fault, or whether the manuscript itself (rather than the transcription) shows the duplicate.

---

## 7. Fragmentation metric: definition and traceability

Both metrics are logged by `ClusterGpuFragReport` (`pkg/simulator/analysis.go:26-77`, log lines 70, 71, 76) after every create/delete event (`pkg/simulator/simulator.go:344`) and after inflation/deschedule steps (`core.go:99,174,182`). The tables would take the **last** line of a run.

| Aspect | `origin` (`analysis.go:70`) | `bellman` (`analysis.go:71`) |
|---|---|---|
| Numerator | `FragAmountSumExceptQ3` (`frag.go:507-514`): idle GPU-milli of nodes for which a typical pod's category is not `q3_satisfied`, summed over typical pods weighted by their frequency (`NodeGpuFragAmount`→`NodeGpuFragRatio`, `frag.go:123-145`; categories from `GetNodePodFrag`, `frag.go:556-582`) | `NodeGpuFragBellman` (`frag.go:262-316`): expected idle GPU-milli unusable after looking ahead through successive typical-pod placements (recursive, γ=1, early cut-off δ=0.999) |
| Denominator | `idleGpuMilli` = sum of all FragAmount categories = total idle GPU-milli (`analysis.go:62-64`) | the same `idleGpuMilli` |
| When measured | on the current cluster state (after the most recent placement) | same |
| Probe | `sim.typicalPods` | `sim.typicalPods` |
| Also logged | `Q124 ratio` (`FragAmountSumQ1Q2Q4`): same as origin but excluding the CPU-/other categories (`frag.go:516-521`) | — |

- **Fixed vs workload-dependent probe.** `SetTypicalPods` (`analysis.go:219-231`) uses `GetTypicalPods(workloadPods, TypicalPodsConfig)` (workload-dependent: popularity threshold, `podIncreaseStep`, CPU pods involvement; `frag.go:381-…`) **unless `typicalPodsConfig.probeFile` is set**, in which case a **frozen** JSON probe is used. Its introduction is in `90c66d9` (`git log -S ProbeFile`); upstream (2023) did not have it. A "probe fragmentation" label fits the frozen-probe case, and fixing the probe would make the metric comparable across policies and seeds.
- **Same formula/denominator across policies and seeds?** In the code, yes (policy-independent). Whether the *probe file* was the same across seeds, and which was used, is **[UNKNOWN]** (no probe JSON is in the repo; `git grep probeFile` finds only the code).
- **Which metric do Tables 7/9 report?** **[UNKNOWN].** The word "probe" maps to the use of typical-pod probes, which both metrics share, so the terminology does **not** unambiguously select `origin` vs `bellman`. I deliberately did not use numerical similarity with [NEW] numbers (the [NEW] harness also did not set `probeFile`, nor `typicalPodsConfig`, so its typical pods are the code defaults for that workload: another reason [NEW] values cannot stand in for [ORIGINAL]).
- Required to resolve: the original `cluster/simon` config YAML (its `typicalPodsConfig`) and any raw log line with `(origin)`/`(bellman)` for one seed, plus the probe JSON.

---

## 8. Factorial experiment verification

The factorial values (000: 99.04/356.2/19.32, … ) are `[MS]` means only. **No per-seed factorial outputs, scripts or logs exist** in any accessible location (§2, §3). Consequently:
- Whether pairs 000≡100, 001≡101, 010≡110, 011≡111 are supported by actual per-seed outputs or are copied aggregates **cannot be determined**.
- The identity is *mechanically expected* when no pod carries the soft-tier annotation (`tier_bin_packing_score.go:226` → `configuredRevisionScore`, `revision_tbp_config.go:58-62`), so identical values are plausible; plausibility is not verification.
- I did not rerun anything. The [NEW] factorial from the previous audit is `[NEW]` and must not be cited as support for the `[MS]` factorial.

---

## 9. Reproducibility classification of manuscript claims

| # | Claim | Classification | Basis |
|---|---|---|---|
| 1 | ZeroScore achieves full admission with fewer active nodes | **Supported only by the new audit** (`[NEW]`: 5/5 seeds) and **numerically consistent, but not independently reproducible** for `[MS]` (Table 9 inconsistent in the ZeroScore-nodes column; no raw logs) | §5 |
| 2 | Consolidation-versus-fragmentation trade-off of the proposed policy | Numerically consistent (Proposed vs ZeroScore fragmentation 22.75 vs 20.53 and nodes 274 vs 249.4 point in the stated direction), not independently reproducible; `[NEW]` also shows a higher-nodes/higher-fragmentation pattern for ceiling ON vs OFF | §5, previous audit |
| 3 | Tier component has no effect on the evaluated workload | **Reproducible with recovered source but incomplete metadata**: source shows the multiplier is 1.0 without the annotation (`revision_tbp_config.go:58-62`); the `[MS]` equality of paired factorial rows is **unverified** | §8 |
| 4 | Ceiling changes consolidation and fragmentation | `[MS]`: numerically consistent only as aggregates; `[NEW]` supports it. Not independently reproducible | §8 |
| 5 | Look-ahead has a small effect | `[MS]` unverified; `[NEW]` effect direction **disagrees** (it reduces nodes by ~9–10). **Unsupported/unresolved** | §8 |
| 6 | Reported results are reproducible from the available source and artifacts | **Unsupported.** No Go runner, workload files for the manuscript seeds, ZeroScore config, probe file, raw logs or documented binary hash tie | §3, §4 |

Mechanism statements (e.g. small-node preference of percentage scoring) remain "trace-supported hypotheses" from the previous audit; they are `[NEW]` and not claims about the original experiment.

---

## 10. Unresolved questions and exact evidence needed

| Question | Evidence that would resolve it |
|---|---|
| Which seed's ZeroScore node count is wrong (456 or 789, or Table 7)? | The per-seed stdout/log of the 5 ZeroScore runs (last `[Alloc]; Used nodes:` line each), or the spreadsheet/script that produced Table 9. |
| Seed-456 ZeroScore fragmentation: 20.857 or 20.321? | The revised manuscript's Table 9 itself, plus the per-seed log. |
| Did Table 9 values come from `origin` or `bellman`, and with which probe? | One original log (both `[Report]` lines), the YAML with `typicalPodsConfig`/`probeFile`, and the probe JSON. |
| Source revision of `bin/simon` | The `revision_handoff/simulator` tree or its git hash; or the build log. Plus go1.22.2 to compare a rebuilt hash against `a6bb80f6…`. |
| Workload generator for the Go runs | The pod YAML/CSV for seeds 42/123/456/789/1011 or the generation command. |
| ZeroScore definition | The scheduler config YAML used for ZeroScore. |
| Aggregation (sample vs population SD; rounding) | The aggregation script/spreadsheet. (Proposed rows indicate sample SD.) |
| Per-seed factorial results | The run logs or CSVs for the 8 × 5 runs. |
| Revised manuscript values | The revised manuscript source/PDF with Tables 7, 9 and the factorial table, to verify the brief's transcription. |

These likely live on the Linux host under `/home/smnaim/FGCS_Experiment_Handoff/`, or on the remote machine named in `fgcs_reviewer_experiments/README.md`.

---

## 11. Recommended manuscript corrections (only where evidence justifies)

1. **Justified now:** do not publish Table 7 and Table 9 together until the ZeroScore active-node column is rechecked; the five Table 9 values cannot produce 249.4 ± 9.0 under any convention tested.
2. **Justified now:** state the SD convention (sample, n−1); the Proposed and ZeroScore-fragmentation rows are consistent with it.
3. **Justified now:** if the mean 20.525 is reported to two decimals, note the half-way rounding (20.53) or report three decimals consistently with Table 9.
4. **Not justified:** replacing any seed value (e.g. with 242). Do so only after the raw log is seen.
5. **Not justified:** naming the metric `origin` or `bellman`. Define "probe fragmentation" in the paper as the frozen-probe measure only after confirming the probe file and formula (§7).
6. Reproducibility statement: do not claim the tables are reproducible from the repository; archive the Go configs, probe file, workload inputs, raw logs and the build tree for the binary (see §10).
7. Correction to my previous report (`decision_audit/REVIEWER_RESPONSE_EVIDENCE_REPORT.md` §1 item 3 and §5.2): the inferred "seed-789 fragmentation ≈ 20.88" depended on the earlier transcription (456 = 20.321) and should be treated as superseded by this report.

---

## 12. Artifacts

| File | Purpose |
|---|---|
| `AUDIT_REPORT.md` | this report |
| `reconciliation.csv` | machine-readable reconciliation (every row's raw-log column = UNAVAILABLE) |
| `scripts/reconcile_table7_table9.py` | recomputation script (inputs are the transcribed `[MS]` values; no value altered; diagnostic rows labelled) |
| `search_git.txt`, `search_git2.txt`, `search_values.txt`, `binary_strings.txt` | outputs of the searches |
| `manuscript_submitted.txt` | text of the only manuscript PDF in the repo (original submission) |
| `extracted_zip/`, `extracted_analysis_zip/` | read-only extractions of the two archives (the archive's `.env` was excluded) |
