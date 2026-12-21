# FGCS-D-26-03340R1 reviewer-response work (snapshot)

Simulator: `kubernetes-scheduler-simulator`, branch `revision/fgcs-auditable-evaluation`, base HEAD `90c66d9d9296e0432c0f0fdc79779d8aa5f5782a`.

| Folder | Content |
|---|---|
| `fgcs_reviewer_experiments/reviewer_response_draft_20261217/` | Reviewer comment matrix, point-by-point response draft, revision plan, unresolved evidence, submission readiness (verdict: not ready) |
| `fgcs_reviewer_experiments/provenance_consistency_audit_20261217/` | Read-only provenance / numerical-consistency audit of manuscript tables |
| `fgcs_reviewer_experiments/decision_audit/` | Factorial + ceiling/penalty grid evidence report and audit scripts/summaries |
| `experiments/audit/` | Decision-level audit: TierBinPackingScore vs ZeroScore (5 seeds), `AUDIT_FINDINGS.md`, summaries, run/summarise scripts |
| `source_changes/` | Uncommitted simulator edits: `modified_files.patch` (apply to the base commit) and `new_files/` |

Not included (size / safety): raw decision traces, simulator snapshots, binaries, logs, the extracted zip and any `.env`.
The ceiling-off ablation (`experiments/audit/run_ceiling_off.sh`, results in `AUDIT_FINDINGS.md` addendum) is included.
All numbers from the new harnesses are `[NEW]` audit evidence, not reproductions of the manuscript tables.

Also included: `experiments/audit2/` (4-node/14-pod controlled experiment E1-E5, start with `EXPLANATION.md`) and its inputs `data/audit_cluster/`, `data/audit_cluster_tier/`.
Raw per-candidate trace CSVs are omitted; `.result` files, tables and scripts are included.
- Sensitivity: `experiments/audit/SENSITIVITY_FINDINGS.md`, `ceiling_sensitivity_results.csv` and four plots (traces dropped, per-run result files and stats kept).
