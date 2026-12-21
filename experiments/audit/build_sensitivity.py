#!/usr/bin/env python3
"""ceiling_sensitivity_results.csv + 4 plots. S2 (0.85/0.40) reuses the existing TBP/ runs and S6 (ceiling disabled, penalty 1.0) the TBP_noceil/ runs
(identical harness/config; S2chk re-runs seed 42 as a determinism check). Sensitivity analysis only: no parameter is claimed optimal."""
import os, json, sys
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from summarize import parse_analysis, load_result, SEEDS, ROOT
import summarize
CFG = {"S1": (0.75, 0.40), "S2": (0.85, 0.40), "S3": (0.95, 0.40), "S4": (0.85, 0.20), "S5": (0.85, 0.60), "S6": (None, 1.00)}
def rundir(s, seed):
    return {"S2": f"{ROOT}/TBP/{seed}", "S6": f"{ROOT}/TBP_noceil/{seed}"}.get(s, f"{ROOT}/sens/{s}/{seed}")
def trace_for(s, seed):
    return {"S2": ("decision_trace_proposed.csv", 0.40), "S6": ("decision_trace_noceil.csv", 1.0)}[s]
rows = []
for s, (cv, pen) in CFG.items():
    for seed in SEEDS:
        d = rundir(s, seed)
        rp = f"{d}/" + ("decision_trace.csv.result" if s not in ("S2", "S6") else trace_for(s, seed)[0] + ".result")
        if not os.path.exists(rp): continue
        r = load_result(rp); a = parse_analysis(d)
        al = pd.read_csv(f"{d}/analysis_allo.csv"); arrived = float(al[[c for c in al.columns if c.endswith("arrived_gpu_milli")][0]].iloc[-1])
        sn = pd.read_csv(f"{d}/snapshot/ds01/InitSchedule/node-snapshot.csv"); g = [c for c in sn.columns if c.startswith("gpu_milli_left_")]
        gpu_nodes_used = int(((sn[g].fillna(0).sum(axis=1)) < sn["gpu"] * 1000).sum())
        rec = dict(config=s, ceiling=cv if cv is not None else "disabled", penalty=pen, seed=seed, decisions=len(r), admitted=int(r.success.sum()),
                   task_admission_pct=100 * r.success.mean(), gpu_demand_admission_pct=100 * a["used_gpu_milli"] / arrived,
                   arrived_gpu_milli=arrived, used_gpu_milli=a["used_gpu_milli"], active_nodes=a["used_nodes"], nodes_with_any_gpu_allocated=gpu_nodes_used,
                   frag_origin_ratio_pct=a["frag_origin_ratio_pct"], frag_bellman_ratio_pct=a["frag_bellman_ratio_pct"], frag_origin_milli=a["frag_origin_milli"])
        sj = f"{d}/sens_stats.json"
        if s == "S6":
            rec.update(ceiling_active_row_rate=0.0, ceiling_decisions_with_any_active=0.0, ceiling_changed_selected_node_pct=0.0, ceiling_changed_selected_node_n=0)
        elif os.path.exists(sj):
            j = json.load(open(sj)); rec.update({k: j[k] for k in ("ceiling_active_row_rate", "ceiling_decisions_with_any_active", "ceiling_changed_selected_node_pct", "ceiling_changed_selected_node_n")})
        elif s == "S2" and os.path.exists(f"{ROOT}/decision_audit_per_seed.csv"):   # S2 stats were computed in the main audit
            w = pd.read_csv(f"{ROOT}/decision_audit_per_seed.csv").set_index("seed").loc[seed]
            rec.update(ceiling_active_row_rate=w["p_ceiling_active_row_rate"], ceiling_decisions_with_any_active=w["p_ceiling_decisions_with_any_active"],
                       ceiling_changed_selected_node_pct=w["p_ceiling_changed_selected_node_pct"], ceiling_changed_selected_node_n=w["p_ceiling_changed_selected_node_n"])
        rows.append(rec)
D = pd.DataFrame(rows); D.to_csv(f"{ROOT}/ceiling_sensitivity_results.csv", index=False)
M = ["task_admission_pct", "gpu_demand_admission_pct", "active_nodes", "nodes_with_any_gpu_allocated", "frag_origin_ratio_pct", "frag_origin_milli",
     "ceiling_active_row_rate", "ceiling_decisions_with_any_active", "ceiling_changed_selected_node_pct"]
A = D.groupby("config")[[m for m in M if m in D]].agg(["mean", "std"]); A.to_csv(f"{ROOT}/ceiling_sensitivity_summary.csv")
print(A.round(3).T.to_string())
# plots: x = configuration in the design order, mean +/- SD over seeds, points per seed; ZeroScore reference line where available
order = ["S1", "S2", "S3", "S4", "S5", "S6"]
lab = {"S1": "S1\n0.75/0.40", "S2": "S2\n0.85/0.40\n(current)", "S3": "S3\n0.95/0.40", "S4": "S4\n0.85/0.20", "S5": "S5\n0.85/0.60", "S6": "S6\noff"}
zero = {}
for seed in SEEDS:
    zd = f"{ROOT}/ZeroScore/{seed}"
    if os.path.exists(zd + "/decision_trace_zero_score.csv.result"):
        r = load_result(zd + "/decision_trace_zero_score.csv.result"); a = parse_analysis(zd)
        al = pd.read_csv(f"{zd}/analysis_allo.csv"); arr = float(al[[c for c in al.columns if c.endswith("arrived_gpu_milli")][0]].iloc[-1])
        zero.setdefault("task_admission_pct", []).append(100 * r.success.mean()); zero.setdefault("gpu_demand_admission_pct", []).append(100 * a["used_gpu_milli"] / arr)
        zero.setdefault("active_nodes", []).append(a["used_nodes"]); zero.setdefault("frag_origin_ratio_pct", []).append(a["frag_origin_ratio_pct"])
        zero.setdefault("frag_origin_milli", []).append(a["frag_origin_milli"])
for m, yl, fn in [("task_admission_pct", "Task admission (%)", "task_admission"), ("gpu_demand_admission_pct", "GPU-demand admission (%)", "gpu_demand_admission"),
                  ("active_nodes", "Active nodes (all 1,213 GPU nodes used in every run)", "active_nodes"), ("frag_origin_ratio_pct", "Native probe fragmentation, origin ratio (%)", "fragmentation")]:
    fig, ax = plt.subplots(figsize=(7, 4))
    xs = [i for i, s in enumerate(order) if s in set(D.config)]
    for i in xs:
        v = D[D.config == order[i]][m].to_numpy(float); ax.scatter([i] * len(v), v, s=14, color="#9aa", zorder=2)
        ax.errorbar(i, v.mean(), yerr=v.std(ddof=1) if len(v) > 1 else 0, fmt="o", color="#1f5fa8", capsize=4, zorder=3)
    if m in zero: ax.axhline(np.mean(zero[m]), ls="--", color="#c44", lw=1, label=f"ZeroScore baseline (mean {np.mean(zero[m]):.2f})"); ax.legend(fontsize=8)
    ax.set_xticks(xs); ax.set_xticklabels([lab[order[i]] for i in xs], fontsize=8); ax.set_ylabel(yl); ax.set_xlabel("ceiling / penalty configuration")
    ax.set_title("Sensitivity (5 seeds; mean ± SD; dots = seeds)", fontsize=9); ax.grid(alpha=.3)
    fig.tight_layout(); fig.savefig(f"{ROOT}/ceiling_sensitivity_{fn}.png", dpi=150); plt.close(fig)
print("plots written")
