# 02 — Point-by-Point Response Draft (DRAFT — NOT FOR SUBMISSION)

Status: this is a **draft for supervisor review**. Reviewer comments are copied verbatim from `FGCS_Response to Reviewer.docx` (round 1; the only source of exact wording). Round-2 comments (decision letter FGCS-D-26-03340R1, deadline Dec 30, 2026) are in the **Round 2** section at the end; the revised manuscript itself is still unavailable, so every 'Manuscript changes' entry is proposed, not confirmed. Responses state only what the evidence supports. Tags: **[NEW]** = additional Go audit experiment (2026-12-17), never a reproduction of the manuscript's runs; items marked 'Provisional/Blocked' must not be sent as written. Manuscript changes are *proposed* (the revised manuscript was unavailable to verify they were made); page and line numbers are deliberately omitted.


## Reviewer 1

### R1-C1

**Reviewer comment:**
> "The verifiability of this work is outstanding. Publishing the code, using a fixed random seed (seed=42), and replacing random Kubernetes tie-breakers with a deterministic lexicographic rule makes this highly verifiable and sets a great standard for systems research. However, while this deterministic lexicographic rule based on the node name is fantastic for experimental consistency, a reviewer or practitioner might point out that in a live production environment, this could create artificial hardware hotspots. If multiple nodes consistently share the exact same top score, the node with the alphabetically earlier name will always receive the pod, potentially accelerating its hardware wear or network saturation while identical peers sit idle. A brief discussion acknowledging this trade-off would be beneficial."

**Response:**

We thank the reviewer. We agree that deterministic name-based tie-breaking is a trade-off between reproducibility and production behaviour. In the audited Go implementation, ties at the top score are resolved by selecting the lexicographically smallest node name (`selectHost`, `vendor/k8s.io/kubernetes/pkg/scheduler/core/generic_scheduler.go:187-212`). The simulator prefixes each node name with a seed-dependent random rank (`pkg/simulator/simulator.go:481-488`), so the "earlier" node is fixed within a run but is not alphabetical in the physical sense; it changes with the seed. Ties are frequent because the score is rounded to an integer 0-100 (in an additional audit run of ours, 383 of 493 scored decisions had a tie at the top; **[NEW]**, not a manuscript result). In an additional audit run in which we permuted the prefix, the ZeroScore baseline's active-node count ranged from 250 to 283 across six permutations, so tie-break order can move results by more than the between-seed SD we report (**[NEW]**). In a live cluster, upstream kube-scheduler selects randomly among ties, so the hotspot concern applies to our deterministic rule and not to production kube-scheduler. We add this as an explicit limitation and recommend randomised tie-breaking for deployment.

**Manuscript changes:** Add a limitation paragraph in the determinism/reproducibility discussion; correct any statement that the tie-break is alphabetical by physical node name. Do NOT cite Python E9 as evidence for the Go build.

**Evidence status:** Partially verified: source facts verified; the node-order numbers are [NEW] audit runs, not original results.

---

### R1-C2

**Reviewer comment:**
> "Regarding your utilization ceiling mechanism, you mention that the soft penalty of 0.40 past 85% utilization is broadly consistent with strategies in El Kafhali's survey. However, readers will likely ask why exactly a 0.40 penalty was chosen, and why exactly the threshold is set at 85%. Adding a brief sentence explaining if these exact figures were derived empirically through your own testing, or if they represent standard industry thresholds, would cleanly preempt this critique."

**Response:**

We thank the reviewer. The 0.85 ceiling and 0.40 penalty are implemented as plain parameters (`pkg/simulator/plugin/revision_tbp_config.go:63-65`; defaults at `:26`). The source comment states they were chosen empirically from the OpenB trace (`pkg/simulator/plugin/tier_bin_packing_score.go:119-120`), **but we have not located an archived experiment in the Go implementation that supports that statement.** We therefore do not claim the values are empirically optimal. We will state that they are design defaults and add a sensitivity grid. A five-seed ceiling x penalty grid we ran for this response (**[NEW]**, Go, synthetic workload from the repo generator on the 1,213 OpenB GPU nodes, not a reproduction of the manuscript's runs) shows the result is not flat: at ceiling 0.85 the mean active-node count rises from 281.8 (penalty 0.2) to 310.8 (penalty 0.6), and at ceiling 0.90 it falls to 232.8-246.2 for penalty 0.2-0.4, below the ZeroScore baseline in that harness (250.0). The default sits on a plateau for penalty <= 0.4, but the choice matters.

**Manuscript changes:** State the origin of 0.85/0.40 truthfully (design default); add the grid as a clearly labelled new sensitivity analysis; qualify any 'empirical' wording.

**Evidence status:** Partially verified: grid is [NEW]; no original supporting experiment found.

---

### R1-C3

**Reviewer comment:**
> "Your strategy also applies a 1.5x bonus to steer CPU-only pods toward nodes with zero active GPU resources. This is an elegant way to prevent cross-contamination. However, you should clarify what happens if the cluster experiences a massive surge in CPU-only tasks that exhausts all zero-GPU nodes. It would be helpful to explicitly state if the scheduler eventually allows CPU pods to fall back onto GPU nodes (perhaps with an additional penalty), or if it strictly quarantines them."

**Response:**

We thank the reviewer and clarify the behaviour. The 1.5x factor is a score multiplier applied to a CPU-only pod on a node with zero GPUs, not a filter (`revision_tbp_config.go:52-57`; design note at `tier_bin_packing_score.go:79-80`). When CPU-only nodes are full they are infeasible and the pod is scored on GPU nodes without the bonus, so the scheduler falls back softly and does not quarantine. The final score is clamped to 100 (`revision_tbp_config.go:79`), so the bonus can saturate and the relative advantage of CPU-only nodes can be smaller than 1.5x. A controlled surge test (600 CPU-heavy pods against 310 CPU-only nodes; 18.7% overflowed to GPU nodes) was run in the earlier **Python** simulator (E8, `fgcs_reviewer_experiments/results/processed/E8_cpu_fallback.csv`); we have **not** repeated it in the Go implementation, whose audit cluster contains no CPU-only nodes.

**Manuscript changes:** Add the soft-fallback sentence (source-level). Cite E8 only as Python-simulator evidence, or omit it.

**Evidence status:** Partially verified: semantics verified from source; overflow rate is Python-only.

---

### R1-C4

**Reviewer comment:**
> "In Section 2.1, you discuss how your work targets data-center GPU clusters where migration overhead is less tolerable, contrasting it with edge environments like Pashaeehir et al. Since your core technical contribution revolves around deterministic resource allocation and scheduling, it is highly relevant to the broader IoT-Edge-Cloud continuum, where latency and resource constraints are even tighter. To slightly broaden the theoretical context of your related work (perhaps in Section 2.2 or Future Work), you might want to briefly mention how deterministic allocation strategies in the cloud share challenges with task offloading at the edge. A couple of highly relevant papers you could gently refer to for context on this are \"Deterministic Task Offloading and Resource Allocation in the IoT-Edge-Cloud Continuum\" and \"Scalable Deterministic Task Offloading and Resource Allocation in the IoT-Edge-Cloud Continuum\". They deal with similar deterministic allocation problems and would tie in nicely without distracting from your Kubernetes focus."

**Response:**

We thank the reviewer for the suggestion. We add a short paragraph relating deterministic allocation in cloud GPU clusters to deterministic task offloading in the IoT-Edge-Cloud continuum, citing the two papers the reviewer named. The full bibliographic entries must be taken from the publishers' records.

**Manuscript changes:** Add one paragraph + two references in Related Work/Future Work.

**Evidence status:** Unresolved only as to the full reference entries (not looked up here).

---

### R1-C5

**Reviewer comment:**
> "Moving to your evaluation, you are currently comparing a highly optimized, consolidation-first algorithm against Kubernetes' default LeastAllocated policy. By definition, LeastAllocated is a spread-first policy designed to maximize fragmentation to balance the load. Therefore, it is expected that your bin-packing approach reduces fragmentation by 63.2%. To make your results bulletproof, I highly recommend adding a \"Naive Bin-Packing\" baseline, which would apply standard consolidation without your tier-matching and look-ahead heuristics. This would isolate exactly how much value your specific look-ahead logic adds on top of basic consolidation."

**Response:**

We thank the reviewer. The manuscript includes baselines of two kinds. (i) ZeroScore: no score plugins; in the audited implementation every feasible node scores 1 and the tie-break picks the smallest-named node, so it behaves like first-fit over a seeded random node order (`generic_scheduler.go:480-491`, `:187-212`; `simulator.go:481-488`). The original ZeroScore configuration file is not available, so this is a description of the audited implementation. (ii) The 2x2x2 ablation, whose base configuration (tier, ceiling and look-ahead off) is still a post-placement percentage-fill packing score, `0.625*s_gpu + 0.375*s_cpu` in the code defaults. This is a packing baseline, but not first-fit. The look-ahead contribution is small in the reported factorial (000 vs 001). Our additional five-seed Go runs (**[NEW]**) also find a small look-ahead effect (about 9-10 fewer nodes), which is not in perfect agreement with the reported factorial; we therefore report the original factorial only after its per-seed outputs are recovered.

**Manuscript changes:** Define both baselines exactly; do not describe ZeroScore as 'default Kubernetes'; qualify factorial interpretation.

**Evidence status:** Partially verified.

---

### R1-C6

**Reviewer comment:**
> "Additionally, your bin-packing composite score relies on fixed weights (0.50 for GPU, 0.30 for CPU, 0.20 for Memory) calibrated to the Alibaba OpenB dataset. A reviewer will likely ask how sensitive the fragmentation rate is to these specific weights. A brief sensitivity analysis, such as tweaking the weights by ±0.10, would be a great addition to demonstrate the robustness of your scoring model."

**Response:**

**We cannot answer this reviewer point truthfully yet.** The submitted manuscript describes the score as 0.50 GPU + 0.30 CPU + 0.20 memory, but the Go code at this commit ignores memory and renormalises to 0.625/0.375 (`revision_tbp_config.go:26`; `tier_bin_packing_score.go:59-65`). Which weights produced the reported Go tables is unknown. Once this is settled, either the equation is corrected, or the Go runs are repeated with the stated weights. A weight sensitivity sweep (+/-0.10) has not been run in Go.

**Manuscript changes:** Fix Eq. 2 (weights/memory term) once the original runs' weights are established; add a labelled Go sweep only after that.

**Evidence status:** Unresolved.

---

### R1-C7

**Reviewer comment:**
> "Finally, you rightly note in the limitations that this is a static, pure-Python simulation. However, real Kubernetes clusters are messy—pods get evicted, jobs crash, and network bottlenecks occur. It would significantly strengthen the paper to add a brief discussion on how your algorithm handles cluster churn. For instance, if large multi-GPU jobs finish unpredictably, it would be valuable to know if the carefully packed node suddenly becomes highly fragmented again and how the system recovers over time."

**Response:**

We thank the reviewer. The evaluation reported for the Go implementation is a static batch placement; it does not model eviction, job completion, or recovery. An earlier Python-simulator study (E6) injected 5-20% eviction and 1-3 node failures, but it was run on a different scorer lineage and cannot be treated as a result for the evaluated Go implementation. We will add churn as an explicit limitation and, if desired, run a Go churn experiment as a new, labelled analysis.

**Manuscript changes:** Limitation paragraph; optional new Go churn experiment.

**Evidence status:** Partially verified (Python-only evidence).

---


## Reviewer 2

### R2-C1

**Reviewer comment:**
> "The manuscript does not clearly explain the difference between fractional GPU sharing and exclusive allocation. It does not show why the proposed scheduler is needed, especially since previous work, like FGD [10], has already handled similar fragmentation issues."

**Response:**

We thank the reviewer. The proposed scorer handles whole-GPU (exclusive) requests only: it returns 0 for any GPU pod whose per-GPU request is not 1000 milli (`revision_tbp_config.go:41-43`) and allocates the first N whole-free GPU indices (`pkg/type/resource.go:348-368`). FGD scores both whole and fractional GPU shares (`revision_integrity_test.go:60-82`). We will explain this difference and state that the proposed scheduler is not a replacement for FGD on fractional workloads; we do not claim FGD cannot handle whole-GPU requests.

**Manuscript changes:** Add the exclusive-vs-fractional paragraph in Section 2.1.

**Evidence status:** Verified from source.

---

### R2-C2

**Reviewer comment:**
> "Using the same synthetic 500-pod workload is weak and makes it hard to generalize conclusions. Not comparing the scheduler to other advanced schedulers, such as FGD and BFE, makes it difficult to understand the meaning of the reported performance metrics (like \"63.2% reduction\")."

**Response:**

We thank the reviewer. The revised manuscript reports five seeds (42, 123, 456, 789, 1011) rather than one. Two limits must be stated: the ZeroScore column of the multi-seed table is currently internally inconsistent (see Response R4-C1), and our FGD/BFE comparisons so far exist only as Python approximations from the earlier study; no Go FGD/BFE run is part of the audited evidence. We will either remove FGD/BFE comparison claims or report them as a separate, clearly labelled experiment.

**Manuscript changes:** Decide the baseline set; qualify the 63.2% reference (see R4-C4).

**Evidence status:** Partially verified.

---

### R2-C3

**Reviewer comment:**
> "The manuscript does not analyze how the scheduler performs during extreme network instability or when \"hotspot\" node failures happen. These factors are important in real-world Kubernetes environments."

**Response:**

We agree. Network instability is not modelled in any of our experiments. Node-failure behaviour was explored only in the earlier Python simulator and not for the Go implementation. We add both as explicit limitations and future work.

**Manuscript changes:** Limitations paragraph.

**Evidence status:** Verified (absence of evidence).

---

### R2-C4

**Reviewer comment:**
> "The paper promotes a \"consolidation-first\" policy but then introduces a \"utilization ceiling\" to avoid hotspots. This creates a logical inconsistency because it brings back a spreading approach, yet the manuscript does not effectively measure this trade-off."

**Response:**

We thank the reviewer. We measure the trade-off with the factorial ablation: in the reported factorial, enabling the ceiling reduces active nodes (356.2 to 270.6) and raises the fragmentation metric (19.32 to 22.80). **These factorial means could not be re-derived from original per-seed data; they are transcribed from the manuscript.** An independent Go re-run (**[NEW]**, different workload generator) reproduces the direction (about 66 fewer nodes, about 3.6 points more fragmentation). The ceiling therefore does not restore a spreading behaviour in this setting; it steers placements away from nearly full nodes and, on the seed-42 trace, onto more 8-GPU nodes (195 vs 126 active 8-GPU nodes). The mechanism is a hypothesis supported by the trace, not a proven cause.

**Manuscript changes:** State direction and magnitude with the evidence label; do not assert a mechanism as proven.

**Evidence status:** Partially verified.

---

### R2-C5

**Reviewer comment:**
> "The abstract claims this scheduler is a \"viable drop-in replacement for production,\" but it does not provide any testing to support this claim."

**Response:**

We agree. **[Pending verification in the revised manuscript]** The phrase 'viable drop-in replacement for production' is to be removed from the abstract and conclusion. The evaluation is simulation-only; no live-cluster testing was performed.

**Manuscript changes:** Confirm the revised abstract and conclusion no longer contain the phrase.

**Evidence status:** Verified (absence of live testing); wording change to be confirmed in the revised manuscript.

---

### R2-C6

**Reviewer comment:**
> "The scheduler is only compared to the default Kubernetes scheduler. It is necessary to re-run experiments using the Alibaba OpenB trace and include comparisons with FGD [10] and BFE [13]. Without these comparisons, it is impossible to know if the proposed solution is truly better than existing options."

**Response:**

We thank the reviewer. The Go experiments use the 1,213 GPU nodes of the OpenB cluster, but the pods are synthetic; they are not a replay of the 8,152-task OpenB trace. The earlier 8,152-task replay (E2) was performed in the Python simulator with FGD/BFE approximations. We will state this scope explicitly and not describe the Go results as an OpenB trace replay.

**Manuscript changes:** State precisely what 'OpenB' refers to in each experiment.

**Evidence status:** Partially verified.

---

### R2-C7

**Reviewer comment:**
> "The synthetic workload is insufficient for a \"Full Length Article.\" The workload evaluation should include variable pod inter-arrival times, job duration distributions, and different node profiles. Real production environments rarely have a static and uniform arrival pattern."

**Response:**

We agree. The Go experiments place a static batch of 500 pods with no inter-arrival times or durations (`simulator.go:845-862`); node heterogeneity comes from the 1,213 OpenB nodes (four GPU capacities). Arrival-time variation was studied only in the earlier Python simulator (E6). We state this as a limitation.

**Manuscript changes:** Limitation paragraph.

**Evidence status:** Partially verified.

---


## Reviewer 4

### R4-C1

**Reviewer comment:**
> "Insufficient Evaluation Robustness - The evaluation relies on a single synthetic 500-pod workload generated with a single random seed. With only seed 42, the authors cannot demonstrate stability or representativeness. The Alibaba OpenB trace contains over 8,000 tasks—the authors should run at least five random seeds (reporting variance) or replay a substantial portion of the actual trace to validate generalizability."

**Response:**

**Provisional; not ready to send.** The revised manuscript reports five seeds. Our audit found that the Proposed column of Tables 7/9 is internally consistent (sample SD), but the ZeroScore active-node column is not: the five per-seed values in Table 9 (243, 254, 263, 263, 245) have mean 253.6 and sample SD 9.5, while Table 7 reports 249.4 +/- 9.0. No raw logs for the manuscript's runs were found, so the discrepancy cannot be resolved from evidence. Options and their consequences are in `04_UNRESOLVED_EVIDENCE.md`. We will not adjust a number to match another.

**Manuscript changes:** Correct Table 7 or Table 9 only once the per-seed values are recovered; otherwise re-run from a verified source and label as new.

**Evidence status:** Unresolved.

---

### R4-C2

**Reviewer comment:**
> "Missing Ablation Study - The authors introduce four mechanisms but do not isolate the marginal contribution of each. We cannot determine whether the 63.2% fragmentation reduction is primarily due to bin-packing alone, or whether the look-ahead and tier-matching add meaningful value. An ablation study is essential, at minimum, to evaluate bin-packing alone, bin-packing plus look-ahead, bin-packing plus tier-matching, and the full stack."

**Response:**

**Provisional.** The 2x2x2 factorial is the ablation. Its per-seed outputs are not available, so the reported means and SDs are unverified. Observations from the source: with no tier annotation on the pods, the tier multiplier is 1.0 (`revision_tbp_config.go:58-62`; `tier_bin_packing_score.go:226`), so tier-on and tier-off configurations are expected to be identical; our five-seed Go re-run (**[NEW]**) confirmed identical placements in all five seeds. We will state that tier matching is inactive on this workload and, therefore, the manuscript cannot attribute any benefit to it.

**Manuscript changes:** Report tier as inactive on the primary workload; present the factorial only with its provenance status.

**Evidence status:** Partially verified.

---

### R4-C3

**Reviewer comment:**
> "Inadequate Baseline Comparisons - The comparison is only against the default kube-scheduler (Least Allocated), a spread-first policy, and a worst-case starting point for fragmentation. A packing-based baseline (e.g., Best-Fit, GPU-Packing) is needed to show the incremental value of the look-ahead and tier-matching mechanisms. Without this, the 63.2% reduction is difficult to interpret."

**Response:**

We thank the reviewer. ZeroScore (first-fit-like over a seeded random order) and the base score of the factorial (percentage-fill packing) are the baselines in the revised manuscript. Neither is Best-Fit or GPU-Packing as such. Best-Fit/GPU-Packing/NaiveBP results exist only in the earlier Python study. We will describe exactly what each baseline does.

**Manuscript changes:** Baseline-definition paragraph; no mention of Best-Fit unless a Go run exists.

**Evidence status:** Partially verified.

---

### R4-C4

**Reviewer comment:**
> "Overstated Claims - The 63.2% reduction is measured against the default scheduler, whereas FGD's 49% reduction was against packing baselines. These are not comparable starting points. The authors acknowledge this caveat in Section 6.4.1, but it is buried; the abstract, highlights, and Figure 5 risk overselling the result. Make this caveat much more prominent or include a packing baseline for fair comparison."

**Response:**

We agree. The 63.2% reduction (8.74% to 3.22%) was measured against the default scheduler in the original submission. In the revised study the baseline is ZeroScore, which has higher admission (100% vs 99.20%) and fewer active nodes (249.4 vs 274.0) than the proposed scheduler. We therefore propose not to present fragmentation reduction as the headline, and we state that comparisons across baselines are not commensurable. The abstract, highlights and Figure 5 must be re-checked against the revised manuscript, which was not available to this draft.

**Manuscript changes:** Remove or qualify the 63.2% claim everywhere; verify Figure 5.

**Evidence status:** Partially verified.

---

### R4-C5

**Reviewer comment:**
> "Scheduling Latency Claims - The reported 8.6% latency improvement is measured in a pure-Python simulation, which abstracts real-world control-plane overhead. The claim should be tempered or validated on a live cluster."

**Response:**

We agree. **[Pending verification in the revised manuscript]** The 8.6% latency claim is to be removed. The evaluation does not measure latency in a live cluster. Our earlier Python results suggest a higher per-pod cost for the proposed scorer, and no Go latency measurement has been made.

**Manuscript changes:** Remove/temper the latency claim; confirm in the revised abstract.

**Evidence status:** Verified (text); latency not measured in Go.

---

### R4-C6

**Reviewer comment:**
> "Arbitrary Parameter Choices - The scoring weights (0.50/0.30/0.20), 85% utilization ceiling, and ×0.40 penalty lack sensitivity analysis. A sweep or justification based on the Alibaba trace would strengthen confidence."

**Response:**

**Blocked on the weights question (see R1-C6).** The 0.85 ceiling and 0.40 penalty are addressed in R1-C2 with a new, labelled grid. The weight set cannot be justified until the weights used in the reported runs are established.

**Manuscript changes:** As R1-C2 and R1-C6.

**Evidence status:** Unresolved.

---

### R4-C7

**Reviewer comment:**
> "Look-Ahead Threshold - The mechanism only activates for pods ≥4 GPUs, but fragmentation from 2- or 3-GPU requests can also matter. Justify this threshold empirically or apply it more broadly."

**Response:**

We thank the reviewer. The threshold (four GPUs) is a configurable parameter (`revision_tbp_config.go:21,66`) fixed at 4 by design; the source gives only a design rationale (`tier_bin_packing_score.go:140`) and no Go sweep supports it. We will state it as a design choice and note that other thresholds were not evaluated in the Go implementation.

**Manuscript changes:** State as untested design choice; optional new sweep.

**Evidence status:** Partially verified.

---

### R4-C8

**Reviewer comment:**
> "Multi-Tenant Fairness - The paper discusses fairness-oriented schedulers (ASTRAEA) but does not address fairness for the proposed scheduler. The ceiling mechanism provides approximate headroom, not genuine quality of service isolation. Acknowledge this gap."

**Response:**

We agree. No fairness metric is evaluated and the ceiling provides approximate headroom only. We add this to the limitations.

**Manuscript changes:** Limitation sentence.

**Evidence status:** Verified (absence).

---

### R4-C9

**Reviewer comment:**
> "Operational Power Savings - The 28.4% node consolidation does not automatically translate to power savings without additional orchestration (node draining, power-down). This operational complexity should be acknowledged."

**Response:**

We agree. 'Active nodes' counts nodes with any GPU or CPU in use (`pkg/simulator/analysis.go:53-57`); it is a placement-footprint measure, and we make no energy claim. Draining and power-down are outside the scheduler. We add this to the limitations.

**Manuscript changes:** Limitation sentence; remove energy-implying wording.

**Evidence status:** Verified.

---

### R4-C10

**Reviewer comment:**
> "Workload Characterization - Section 4.2 is too brief. Provide a detailed breakdown of the GPU request distribution (1-GPU, 2-GPU, 4-GPU, 8-GPU counts) to show representativeness."

**Response:**

We thank the reviewer. For seed 42 the synthetic workload has 45/157/111/126/61 pods requesting 0/1/2/4/8 GPUs (regenerated from the repository generator; identical to the earlier E7 table). The distribution for the other four seeds and for the workload actually used by the original Go runs has not been recovered; we will report the per-seed distributions from the generator we declare as the source, and not describe the workload as an OpenB replay.

**Manuscript changes:** Add distribution table per seed; name the generator.

**Evidence status:** Partially verified.

---

### R4-C11

**Reviewer comment:**
> "References and Formatting - Engage more deeply with HAMi and recent adaptive works (AdaGap, OEF). Correct formatting glitches (stray text[[83, 748, ...]] and image-coordinate placeholders)."

**Response:**

**Blocked.** The LaTeX source was not available; we cannot locate or fix stray text. We will search the source for `[[` patterns and recompile. We deepen the related-work discussion of HAMi, AdaGap and OEF in Section 2 (text to be written once the section is open; no claims about those works are made here).

**Manuscript changes:** Clean artefacts; extend related work.

**Evidence status:** Unresolved.

---


### R4-Summary / Conclusion

Covered by R4-C1, R4-C2 and R4-C3 above. Do not claim that all three must-fix items are 'fully addressed' until R4-C1 and R4-C2 are resolved.


---

# ROUND 2 (FGCS-D-26-03340R1, minor revision)

### Editor
No specific request beyond "consider all issues mentioned in the reviewers' comments carefully" and the note that the revision "may need to be re-reviewed". Resubmission deadline: **Dec 30, 2026**.

### Reviewer 1 (R2-R1)

**Reviewer comment:**
> The modifications were made based on the authors' responses to the reviewers' comments. The authors have put considerable effort into addressing the reviewers' concerns and have made changes in the revised version of the paper that align closely with the reviewers' suggestions, effectively addressing the identified weaknesses. This reviewer believes that the revised version represents a significant improvement over the initial submission and, as such, is now suitable for consideration for publication in this journal.

**Response:** We thank the reviewer for the positive assessment and for the constructive round-1 comments that improved the paper.

**Manuscript changes:** None required.

**Evidence status:** n/a. (Internal check: confirm all round-1 changes exist in the final manuscript.)

---

### Reviewer 4

### R2-R4-M1 (Must-fix)

**Reviewer comment:**
> Explain the Zero-Score Anomaly: The most striking finding is that a zero-score lexicographic tie reference outperforms the proposed policy on all three metrics. While the authors report this honestly, the manuscript lacks a mechanistic explanation of why this happens. I suspect the soft utilization ceiling (0.40 penalty) forces the scheduler to spread tasks and reject large jobs, whereas the zero-score baseline simply packs greedily. The authors should add a paragraph or a small qualitative case study explaining the precise decision sequence that causes the proposed heuristics to underperform a trivial baseline.

**Response:**

We thank the reviewer and agree this needs a mechanism, not only a report. We examined the decision sequence in an additional Go audit run (**[NEW]**: workload regenerated from the repository generator for seed 42, the same 1,213 OpenB GPU nodes, no tier annotation; this is **not** the run that produced the manuscript tables, whose trace is not available).

1. **What the "trivial" baseline does.** With no score plugins every feasible node scores 1 (`generic_scheduler.go:480-491`), and the tie is broken toward the smallest node name (`:187-212`) among names carrying a seeded random prefix (`simulator.go:481-488`). It is therefore first-fit over a fixed random node order, which is a strong packer for a one-shot batch placement, not a neutral reference.
2. **What the proposed score does.** Its base is the post-placement *fraction* filled, `0.625*s_gpu + 0.375*s_cpu` in the code defaults (`revision_tbp_config.go:44-51`). A fraction is larger on a small node than on a large node for the same pod, so small nodes are preferred. In seed 42 the base configuration (ceiling, tier and look-ahead off) activated all 24 one-GPU and all 54 four-GPU nodes, against 5 and 5 under ZeroScore (`capacity_mix_seed42.txt`).
3. **The deficit is present without the ceiling.** Five-seed means in this harness: ZeroScore 250.0 active nodes; base configuration (000) 364.0. Enabling the ceiling *reduced* active nodes by about 66 and changed admission by +0.12 points (**[NEW]**); the manuscript's factorial reports the same direction (356.2 to 270.6, `[MS]`, unverified). We therefore find **no support for the hypothesis that the ceiling causes spreading**; the ceiling partly offsets the small-node preference.
4. **Rejections.** In seed 42 every admission failure was an 8-GPU/128-CPU pod arriving after the feasible hosts were exhausted.

**Limits.** The cause in point 2 is a hypothesis supported by the trace; no capacity-aware counterfactual score has been run. We will present this paragraph and a short decision-sequence table as a clearly labelled new analysis.

**Manuscript changes (proposed):** new paragraph/subsection after the baseline comparison; define ZeroScore as first-fit over a seeded random order; label the case study as an additional run.

**Evidence status:** Partially verified (`[SRC]` verified; numbers are `[NEW]`).

---

### R2-R4-M2 (Must-fix)

**Reviewer comment:**
> Source Code Availability: The authors openly admit that the exact modified source code is not cleanly rebuildable from the public repository. For a paper making algorithmic comparisons, this must be resolved. The authors need to ensure the exact source state is available and cleanly built prior to final publication.

**Response:** **Cannot be answered truthfully yet.** We agree. What we can say now: branch `revision/fgcs-auditable-evaluation` at commit `90c66d9` builds from a clean clone with `-mod=vendor`. We have **not** shown that this is the source state that produced the manuscript tables. Before resubmission we need to (i) establish the exact source state of the reported runs; (ii) add the Go runner and the ZeroScore and factorial configurations to the repository; (iii) tag a commit and verify a clean-clone build and a smoke run; (iv) publish SHA-256 hashes of the binary and configs. If (i) is impossible we will say so and state that the reported tables are from an unrecovered build, and we will provide the newly built, tagged commit with the additional runs labelled as new.

**Manuscript changes (proposed):** reproducibility statement naming the tagged commit and what is and is not archived.

**Evidence status:** Unresolved.

---

### R2-R4-M3 (Must-fix)

**Reviewer comment:**
> Formatting Glitches: There are still minor LaTeX artifacts in the text (e.g., stray text[[82, 876, 482, 934]...] in Sections 2.2 and 4.2). Please ensure the final camera-ready version is cleanly compiled.

**Response:** We thank the reviewer and will remove the artefacts and recompile. The LaTeX source is required; we will search all sections (not only 2.2 and 4.2) for `[[` sequences and check the compiled PDF before resubmission. **No claim of correction can be made until this is done.**

**Manuscript changes (proposed):** clean §2.2, §4.2; final compile check.

**Evidence status:** Unresolved.

---

### R2-R4-O1 (Optional)

**Reviewer comment:**
> Parameter Sweeps: While the authors note that parameter sweeps remain future work, adding even a brief sensitivity analysis for the 0.85 ceiling and 0.40 penalty would clarify whether the negative results are due to the mechanisms themselves or simply poor parameter tuning.

**Response:** We thank the reviewer and add a brief sensitivity analysis. In a five-seed Go grid we ran for this response (**[NEW]**, repository generator, not the manuscript's workload), mean active nodes for penalty 0.2/0.4/0.6 were 279.6/289.4/313.2 at ceiling 0.80; 281.8/288.2/310.8 at 0.85; 232.8/246.2/312.0 at 0.90 (ZeroScore: 250.0). Parameters therefore matter: with ceiling 0.90 and penalty 0.2-0.4 the proposed policy matches or beats ZeroScore on active nodes in this harness. We will report this as additional evidence that the negative result depends on the parameters and not as a re-tuning of the manuscript's results. Admission and fragmentation for the grid must be added from `aggregate_full.csv` before writing the final text.

**Manuscript changes (proposed):** short sensitivity subsection or appendix; adjust 'parameter sweeps remain future work'.

**Evidence status:** Partially verified.

---

### R2-R4-O2 (Optional)

**Reviewer comment:**
> Framing: The title still emphasizes "tier-matched GPU bin packing." Given that the factorial shows tier matching had zero effect (due to the lack of preferences in the workload), consider explicitly noting in the abstract that tier matching remains unvalidated, to avoid misleading readers.

**Response:** We agree. Without the preference annotation the tier multiplier is 1.0 (`revision_tbp_config.go:58-62`; `tier_bin_packing_score.go:226`), so tier matching was inactive in the evaluated workload, and the paired factorial configurations were identical by construction (also in our five-seed re-run, **[NEW]**). We will state in the abstract that tier matching remains unvalidated, and will ask the supervisor whether the title should be amended (for example by removing "tier-matched" or adding "design" wording).

**Manuscript changes (proposed):** abstract sentence; title decision.

**Evidence status:** Verified.
