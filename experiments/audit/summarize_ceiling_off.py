#!/usr/bin/env python3
"""Compare arm A (proposed), arm C (proposed, ceiling off) and arm B (ZeroScore) per seed. [NEW] audit harness."""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from summarize import parse_analysis, load_result, SEEDS, ROOT, trace_stats

rows = []
for s in SEEDS:
    arms = {"proposed": (f"{ROOT}/TBP/{s}", "decision_trace_proposed.csv"),
            "noceil": (f"{ROOT}/TBP_noceil/{s}", "decision_trace_noceil.csv"),
            "zero": (f"{ROOT}/ZeroScore/{s}", "decision_trace_zero_score.csv")}
    if not os.path.exists(arms["noceil"][0] + "/" + arms["noceil"][1] + ".result"):
        print("skip", s); continue
    res = {a: load_result(f"{d}/{t}.result") for a, (d, t) in arms.items()}
    for a, (d, t) in arms.items():
        r = res[a]
        rec = dict(seed=s, arm=a, decisions=len(r), admitted=int(r.success.sum()), admit_pct=100 * r.success.mean(),
                   rejected=int((~r.success).sum()), **parse_analysis(d))
        rec.pop("naive_admission_pct_over_origin_pods_INVALID", None)
        rows.append(rec)
    # same pod sequence, selected-node divergence vs each other arm
    for a, b in (("noceil", "proposed"), ("noceil", "zero")):
        m = res[a].merge(res[b], on="pod_name", suffixes=("_a", "_b"))
        both = m[m.success_a & m.success_b]
        rows.append(dict(seed=s, arm=f"diverge_{a}_vs_{b}", decisions=len(m),
                         pct_selected_node_differs_both_admitted=100 * (both.selected_node_a != both.selected_node_b).mean(),
                         seq_identical=bool((res[a].pod_name.to_numpy() == res[b].pod_name.to_numpy()).all())))
D = pd.DataFrame(rows)
D.to_csv(f"{ROOT}/ceiling_off_per_seed.csv", index=False)
arm = D[D.arm.isin(["proposed", "noceil", "zero"])]
agg = arm.groupby("arm").agg(["mean", "std"], numeric_only=True) if False else arm.groupby("arm").mean(numeric_only=True)
sd = arm.groupby("arm").std(numeric_only=True)
cols = ["admit_pct", "admitted", "rejected", "used_nodes", "used_gpu_milli", "frag_origin_milli", "frag_origin_ratio_pct"]
out = pd.concat({"mean": agg[cols], "sd": sd[cols]}, axis=1)
out.to_csv(f"{ROOT}/ceiling_off_summary.csv")
print(out.round(2).T.to_string())
print(D[D.arm.str.startswith("diverge")].round(2).to_string())
print(arm.pivot(index="seed", columns="arm", values="admit_pct").round(2).to_string())
