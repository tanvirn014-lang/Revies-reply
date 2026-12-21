#!/usr/bin/env python3
"""Placement trace table, divergence scores and terminal states for E1..E5. Usage: python build_table.py [OUT_ROOT] (default experiments/audit2)
Inputs: <OUT_ROOT>/E{1..5}/decision_trace.csv(.result). Outputs (in OUT_ROOT): placement_trace_table.{md,csv}, divergence_scores.md, terminal_state.md."""
import os, re, sys
import pandas as pd
ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__)))
E = ["E1", "E2", "E3", "E4", "E5"]
NAMES = {"E1": "zero-score", "E2": "naive BP", "E3": "BP+ceiling", "E4": "BP+look-ahead", "E5": "full proposed"}
CAP = {"node-a": 8, "node-b": 8, "node-c": 4, "node-d": 2}
strip = lambda s: re.sub(r"^\d+-", "", s) if isinstance(s, str) else "REJECTED"
res = {e: pd.read_csv(f"{ROOT}/{e}/decision_trace.csv.result") for e in E}
trc = {e: pd.read_csv(f"{ROOT}/{e}/decision_trace.csv") for e in E}
for e in E:
    res[e]["node"] = res[e]["selected_node"].map(strip)
    trc[e]["node"] = trc[e]["node_name"].map(strip)
n = len(res["E1"])
pods = [p.split("/")[-1] for p in res["E1"]["pod_name"]]
for e in E:
    assert [p.split("/")[-1] for p in res[e]["pod_name"]] == pods, "pod sequence differs"
# pod GPU counts come from the pod yaml (rejected pods have no feasible candidates, hence no trace rows)
POD_YAML = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", os.environ.get("AUDIT2_CLUSTER", "audit_cluster"), "audit_pod_list.yaml")
_g = {}
for blk in open(POD_YAML, encoding="utf-8").read().split("---"):
    m, nm = re.search(r"gpu-count: '(\d+)'", blk), re.search(r"name: (audit-\S+)", blk)
    if m and nm: _g[nm.group(1)] = int(m.group(1))
gpus = pd.Series({int(res["E1"].iloc[i]["seq"]): _g[pods[i]] for i in range(n)})
def rem(e, i):
    r = res[e].iloc[i]
    return "-" if not r["success"] else f"{int(r['remaining_gpu_free_count'])}g/{int(r['remaining_millicpu'])//1000}c"
rows, md = [], ["| Step | Task (GPUs) | E1 zero | E2 naive BP | E3 +ceiling | E4 +look-ahead | E5 full | Remaining on chosen node after placement (free GPUs/free CPU cores) |", "|---|---|---|---|---|---|---|---|"]
for i in range(n):
    nodes = [res[e].iloc[i]["node"] for e in E]
    div = len(set(nodes)) > 1
    remtxt = "; ".join(f"{e}:{rem(e,i)}" for e in E)
    g = int(gpus.get(res["E1"].iloc[i]["seq"], 0))
    rows.append(dict(step=i + 1, task=pods[i], gpus=g, **{e + "_node": nodes[k] for k, e in enumerate(E)}, diverges=div,
                     **{e + "_remaining_free_gpu": (res[e].iloc[i]["remaining_gpu_free_count"] if res[e].iloc[i]["success"] else None) for e in E}))
    md.append(f"| {i+1} | {pods[i]} ({g}) | " + " | ".join(("**" + x + "**" if div else x) for x in nodes) + f" | {remtxt} |")
pd.DataFrame(rows).to_csv(f"{ROOT}/placement_trace_table.csv", index=False)
open(f"{ROOT}/placement_trace_table.md", "w", encoding="utf-8").write("\n".join(md) + "\n\nBold rows: at least two configs chose different nodes. Rows after a divergence are path-dependent (clusters already differ).\n")
# candidate scores at diverging steps
out = []
for i in range(n):
    nodes = {e: res[e].iloc[i]["node"] for e in E}
    if len(set(nodes.values())) == 1:
        continue
    seq = int(res["E1"].iloc[i]["seq"])
    out.append(f"### Step {i+1}: {pods[i]} ({int(gpus.get(seq,0))} GPU)  chosen: " + ", ".join(f"{e}={nodes[e]}" for e in E))
    for e in E:
        t = trc[e][trc[e]["seq"] == res[e].iloc[i]["seq"]].sort_values("node")
        out.append(f"\n{e} {NAMES[e]} (feasible candidates only):\n\n| node | s_gpu | s_cpu | base | m_tier | ceiling | look-ahead | raw | int |\n|---|---|---|---|---|---|---|---|---|")
        for _, r in t.iterrows():
            out.append(f"| {r['node']} | {r['s_gpu']:.4f} | {r['s_cpu']:.4f} | {r['base']:.4f} | {r['m_tier']:.3f} | {int(r['ceiling_active'])} | {r['lookahead_mult']:.2f} | {r['raw_score']:.4f} | {int(r['int_score'])} |")
    out.append("")
open(f"{ROOT}/divergence_scores.md", "w", encoding="utf-8").write("\n".join(out))
# terminal state
ts = ["| Config | Admitted | Rejected pods | free GPUs a/b/c/d at end | large pods (>=4 GPU) admitted |", "|---|---|---|---|---|"]
for e in E:
    r = res[e]; ok = r[r.success]
    free = {k: v for k, v in CAP.items()}
    for node, grp in ok.groupby("node"):
        free[node] = int(grp.sort_values("seq").iloc[-1]["remaining_gpu_free_count"])
    big = [pods[i] + (" OK" if r.iloc[i]["success"] else " REJECTED") for i in range(n) if int(gpus.get(r.iloc[i]["seq"], 0)) >= 4]
    rej = [pods[i] for i in range(n) if not r.iloc[i]["success"]]
    ts.append(f"| {e} {NAMES[e]} | {len(ok)}/{n} | {', '.join(rej) or '-'} | {free['node-a']}/{free['node-b']}/{free['node-c']}/{free['node-d']} | {', '.join(big)} |")
open(f"{ROOT}/terminal_state.md", "w", encoding="utf-8").write("\n".join(ts) + "\n")
# first divergence per config pair (state identical before it)
pairs = []
for a, b in [("E1", "E2"), ("E2", "E3"), ("E2", "E4"), ("E2", "E5"), ("E3", "E5"), ("E4", "E5"), ("E3", "E4")]:
    d = [i for i in range(n) if res[a].iloc[i]["node"] != res[b].iloc[i]["node"]]
    if not d:
        pairs.append(f"{a} vs {b}: identical placements"); continue
    i = d[0]; seq = int(res[a].iloc[i]["seq"])
    fl = lambda e: (int((trc[e][trc[e].seq == res[e].iloc[i]["seq"]].ceiling_active == 1).sum()), int((trc[e][trc[e].seq == res[e].iloc[i]["seq"]].lookahead_mult != 1).sum()), int((trc[e][trc[e].seq == res[e].iloc[i]["seq"]].m_tier != 1).sum()))
    pairs.append(f"{a} vs {b}: first divergence at step {i+1} ({pods[i]}): {res[a].iloc[i]['node']} vs {res[b].iloc[i]['node']}; "
                 f"{a} (ceiling,look-ahead,tier rows active)={fl(a)}, {b}={fl(b)}; {len(d)} of {n} steps differ in total")
open(f"{ROOT}/first_divergence.txt", "w", encoding="utf-8").write("\n".join(pairs) + "\n")
print(open(f"{ROOT}/placement_trace_table.md", encoding="utf-8").read()); print(open(f"{ROOT}/terminal_state.md").read()); print("\n".join(pairs))
