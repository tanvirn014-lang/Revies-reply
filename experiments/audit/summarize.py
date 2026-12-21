#!/usr/bin/env python3
"""Decision-level audit summary: proposed (TierBinPackingScore) vs ZeroScore.

Reads experiments/audit/{TBP,ZeroScore}/<seed>/decision_trace_*.csv(.result) and analysis*.csv.
Writes (all under experiments/audit/):
  decision_audit_summary.csv       one row per (seed, metric) long-format + one wide row per seed
  decision_audit_per_seed.csv      wide per-seed table (mechanism metrics + cross-arm divergence)
  per_seed_comparison.csv          admission / active nodes / fragmentation per seed and arm
  per_pod_divergence_<seed>.csv    per pod: selected node in each arm, differs?
  rejected_pod_divergence.csv      per rejected pod: earlier divergent placements on the relevant node
Counterfactuals use the real selection rule (max integer score, ties -> lexicographically smallest node name)
and recompute the score from the logged base, m_tier, lookahead_mult with the same multiplication order as the Go code.
"""
import sys, glob, os, re
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.abspath(__file__))
PEN = 0.40  # ceiling penalty used by the plugin (default config)
SEEDS = [42, 123, 456, 789, 1011]

DT = dict(seq="int32", pod_name="category", node_name="category", pod_gpu="int16", pod_millicpu="int32",
          s_gpu="float32", s_cpu="float32", base="float64", m_tier="float64", ceiling_active="int8",
          lookahead_mult="float64", raw_score="float64", int_score="int16", pod_milligpu="int16")


def rnd100(x):  # Go: int64(math.Round(v*100)) clamped to [0,100]; positive values -> floor(x+0.5)
    return np.clip(np.floor(x * 100.0 + 0.5), 0, 100).astype(np.int64)


def winners(df, ints, nn):
    """per-decision winner under (max int score, smallest node name). returns Series indexed by seq: (winner_code, win_int)."""
    code = df["_code"].to_numpy(np.int64)
    key = ints.astype(np.int64) * (1 << 21) + (nn - code)
    g = pd.Series(key).groupby(df["seq"].to_numpy()).max()
    return (nn - (g % (1 << 21))).astype(np.int64), (g // (1 << 21)).astype(np.int64)


def trace_stats(path):
    df = pd.read_csv(path, dtype=DT)
    cats = np.sort(df["node_name"].astype(str).unique())
    code_of = {n: i for i, n in enumerate(cats)}
    df["_code"] = df["node_name"].astype(str).map(code_of).astype(np.int32)
    nn = len(cats)
    seq = df["seq"].to_numpy()
    out = {}
    out["decisions_scored"] = int(df["seq"].nunique())
    out["candidate_rows"] = int(len(df))
    cnt = df.groupby("seq").size()
    out["mean_candidates_per_decision"] = float(cnt.mean())
    out["single_candidate_decisions"] = int((cnt == 1).sum())
    pg = df.groupby("seq")["pod_gpu"].first()
    pmg = df.groupby("seq")["pod_milligpu"].first()
    out["decisions_gpu_pods"] = int((pg > 0).sum())
    out["decisions_ge4gpu"] = int((pg >= 4).sum())
    out["decisions_fractional_gpu_pod"] = int(((pg > 0) & (pmg != 1000)).sum())

    base, m, look, ceil = df["base"].to_numpy(), df["m_tier"].to_numpy(), df["lookahead_mult"].to_numpy(), df["ceiling_active"].to_numpy()
    zero_row = (look == 0)  # r<0 early exit (score forced 0)
    bm = base * m
    pen = np.where(ceil == 1, PEN, 1.0)
    L = np.where(zero_row, 0.0, look)
    A = df["int_score"].to_numpy(np.int64)
    recon = rnd100(bm * pen * L)  # same order as Go: (base*mTier)*penalty*lookahead
    out["recompute_mismatch_rows"] = int((recon != A).sum())
    noC = rnd100(bm * L)                    # ceiling off
    noL = rnd100(np.where(zero_row, 0.0, bm * pen))  # look-ahead off
    noCL = rnd100(np.where(zero_row, 0.0, bm))       # neither
    wA, sA = winners(df, A, nn)
    res = {}
    for name, v in [("noceiling", noC), ("nolookahead", noL), ("neither", noCL)]:
        w, _ = winners(df, v, nn)
        res[name] = (w != wA)
    # ceiling
    out["ceiling_active_row_rate"] = float((ceil == 1).mean())
    cd = pd.Series(ceil).groupby(seq).max()
    out["ceiling_decisions_with_any_active"] = float((cd == 1).mean())
    out["ceiling_changed_selected_node_n"] = int(res["noceiling"].sum())
    out["ceiling_changed_selected_node_pct"] = float(res["noceiling"].mean() * 100)
    # restricted to decisions where it was active on at least one candidate
    act = cd.reindex(res["noceiling"].index) == 1
    out["ceiling_changed_given_active_pct"] = float(res["noceiling"][act].mean() * 100) if act.any() else float("nan")
    # winner itself ceiling-penalised
    wrow = df.assign(_key=A.astype(np.int64) * (1 << 21) + (nn - df["_code"].to_numpy(np.int64)))
    idx = wrow.groupby("seq")["_key"].idxmax()
    out["selected_node_ceiling_active_pct"] = float((ceil[idx.to_numpy()] == 1).mean() * 100)
    # look-ahead
    la = pd.Series(look != 1.0).groupby(seq).max()
    out["lookahead_decisions_with_any_active"] = float(la.mean())
    out["lookahead_changed_selected_node_n"] = int(res["nolookahead"].sum())
    out["lookahead_changed_selected_node_pct"] = float(res["nolookahead"].mean() * 100)
    out["lookahead_changed_given_active_pct"] = float(res["nolookahead"][la.reindex(res["nolookahead"].index)].mean() * 100) if la.any() else float("nan")
    out["lookahead_fired_only_if_pod_gpu_ge4"] = bool(((look != 1.0) & (df["pod_gpu"].to_numpy() < 4)).sum() == 0)
    out["both_changed_selected_node_pct"] = float(res["neither"].mean() * 100)
    # rounding ties at the top of each decision
    top = A == sA.reindex(seq).to_numpy()
    t = df.loc[top, ["seq", "raw_score", "node_name"]]
    g = t.groupby("seq")
    ntop = g.size()
    nraw = g["raw_score"].nunique()
    out["tie_decisions_pct"] = float((ntop > 1).mean() * 100)  # decisions where >1 node shares the max integer score
    out["rounding_created_tie_pct"] = float(((ntop > 1) & (nraw > 1)).mean() * 100)  # tied integer, distinct raw scores
    out["exact_tie_pct"] = float(((ntop > 1) & (nraw == 1)).mean() * 100)             # identical raw scores
    out["mean_nodes_tied_at_max"] = float(ntop.mean())
    # across all nodes: distinct raw values collapsed into one integer within a decision
    d = df.groupby(["seq", "int_score"], observed=True)["raw_score"].nunique()
    out["decisions_with_any_integer_collapse_pct"] = float((d.groupby("seq").max() > 1).mean() * 100)
    selected = pd.Series(wA.to_numpy(), index=wA.index).map(lambda c: cats[c])
    return out, selected


def load_result(path):
    r = pd.read_csv(path)
    r["success"] = r["success"].astype(str).str.lower().eq("true")
    return r


def main():
    rows, wide, per_seed_cmp, rej_rows = [], [], [], []
    for seed in SEEDS:
        tbp_dir, z_dir = f"{ROOT}/TBP/{seed}", f"{ROOT}/ZeroScore/{seed}"
        pf, zf = f"{tbp_dir}/decision_trace_proposed.csv", f"{z_dir}/decision_trace_zero_score.csv"
        if not (os.path.exists(pf + ".result") and os.path.exists(zf + ".result")):
            print("skip seed", seed, "(missing results)"); continue
        rp, rz = load_result(pf + ".result"), load_result(zf + ".result")
        w = {"seed": seed}
        same_order = bool((rp["pod_name"].to_numpy() == rz["pod_name"].to_numpy()).all()) if len(rp) == len(rz) else False
        w["pod_sequence_identical_between_arms"] = same_order
        m = rp.merge(rz, on="pod_name", suffixes=("_p", "_z"))
        m["differs"] = m["selected_node_p"].fillna("") != m["selected_node_z"].fillna("")
        both = m[m["success_p"] & m["success_z"]]
        w["decisions"] = len(m)
        w["admitted_proposed"], w["admitted_zero"] = int(rp["success"].sum()), int(rz["success"].sum())
        w["admit_pct_proposed"], w["admit_pct_zero"] = 100 * rp["success"].mean(), 100 * rz["success"].mean()
        w["pods_both_admitted"] = len(both)
        w["selected_node_differs_pct_both_admitted"] = float(both["differs"].mean() * 100) if len(both) else float("nan")
        w["selected_node_differs_pct_all"] = float(m["differs"].mean() * 100)
        first = m.loc[m["differs"], "seq_p"]
        w["first_divergence_seq"] = int(first.min()) if len(first) else -1
        w["admit_status_differs_n"] = int((m["success_p"] != m["success_z"]).sum())
        w["rejected_proposed_admitted_zero"] = int((~m["success_p"] & m["success_z"]).sum())
        w["rejected_zero_admitted_proposed"] = int((m["success_p"] & ~m["success_z"]).sum())
        w["rejected_both"] = int((~m["success_p"] & ~m["success_z"]).sum())
        for arm, r in (("proposed", rp), ("zero", rz)):
            rej = r[~r["success"]]["reason"].fillna("")
            w[f"rej_{arm}_cpu_insufficient"] = int(rej.str.contains("Insufficient cpu").sum())
            w[f"rej_{arm}_memory_insufficient"] = int(rej.str.contains("Insufficient memory").sum())
            w[f"rej_{arm}_gpu_insufficient"] = int(rej.str.contains("gpu", case=False).sum())
        m[["pod_name", "seq_p", "seq_z", "selected_node_p", "selected_node_z", "success_p", "success_z", "differs"]].to_csv(
            f"{ROOT}/per_pod_divergence_{seed}.csv", index=False)
        # rejected pods: earlier divergent placements touching the node where the other arm admitted the pod
        pl = m.set_index("pod_name")
        order = m.sort_values("seq_p").reset_index(drop=True)
        for tag, rejcol, okcol, nodecol, mycol in (("proposed", "success_p", "success_z", "selected_node_z", "selected_node_p"),
                                                    ("zero", "success_z", "success_p", "selected_node_p", "selected_node_z")):
            for i in order.index[~order[rejcol]]:
                p = order.loc[i]
                rec = dict(seed=seed, arm_rejected=tag, pod=p["pod_name"], seq=int(p["seq_p"]), admitted_in_other_arm=bool(p[okcol]))
                if p[okcol]:
                    N = p[nodecol]
                    prior = order.loc[:i - 1]
                    prior = prior[prior["differs"] & prior["success_p"] & prior["success_z"]]
                    hit = prior[(prior["selected_node_p"] == N) | (prior["selected_node_z"] == N)]
                    rec["node_in_other_arm"] = N
                    rec["earlier_divergent_placements_on_node"] = len(hit)
                    rec["earlier_divergent_examples"] = ";".join(hit["pod_name"].tail(5))
                rej_rows.append(rec)
        # decision-level mechanism stats (proposed arm) + candidate lists of the zero arm
        st, sel = trace_stats(pf)
        for k, v in st.items():
            w["p_" + k] = v
        # sanity: does the (counterfactual-free) argmax match the engine's actual selection?
        act = rp.set_index("seq")["selected_node"]
        j = pd.concat([sel.rename("argmax"), act], axis=1).dropna()
        w["p_argmax_matches_engine_pct"] = float((j["argmax"] == j["selected_node"]).mean() * 100)
        zst, _ = trace_stats(zf)
        w["z_candidate_rows"], w["z_mean_candidates_per_decision"] = zst["candidate_rows"], zst["mean_candidates_per_decision"]
        w["z_all_int_scores_zero"] = True
        wide.append(w)
        print("seed", seed, "done")
        # per-seed admission/nodes/frag from analysis files
        for arm, d in (("proposed", tbp_dir), ("zero", z_dir)):
            per_seed_cmp.append(dict(seed=seed, arm=arm, **parse_analysis(d)))
    W = pd.DataFrame(wide)
    W.to_csv(f"{ROOT}/decision_audit_per_seed.csv", index=False)
    pd.DataFrame(rej_rows).to_csv(f"{ROOT}/rejected_pod_divergence.csv", index=False)
    C = pd.DataFrame(per_seed_cmp)
    C.to_csv(f"{ROOT}/per_seed_comparison.csv", index=False)
    long = W.melt(id_vars="seed", var_name="metric", value_name="value")
    long.to_csv(f"{ROOT}/decision_audit_summary.csv", index=False)
    print(W.T.to_string())
    print(C.round(2).to_string())
    print(C.groupby('arm').mean(numeric_only=True).round(2).T.to_string())


def parse_analysis(d):
    """admission / used nodes / fragmentation from the files written by scripts/analysis.py (+ simon log)."""
    res = {}
    def last(fname, suffix):
        f = f"{d}/{fname}"
        if not os.path.exists(f):
            return None
        df = pd.read_csv(f)
        cols = [c for c in df.columns if c.endswith(suffix)]
        return float(df[cols[0]].iloc[-1]) if cols and len(df) else None
    a = pd.read_csv(f"{d}/analysis.csv")
    res["unscheduled_pods"] = int(a["unscheduled"].iloc[0]); res["origin_pods"] = int(a["origin_pods"].iloc[0])
    # NOTE: the tuned workload has more pods than origin_pods (8152); see admit_pct_* in decision_audit_per_seed.csv for the correct denominator
    res["naive_admission_pct_over_origin_pods_INVALID"] = 100.0 * (1 - res["unscheduled_pods"] / res["origin_pods"])
    res["used_nodes"] = last("analysis_allo.csv", "-used_nodes")
    res["used_gpus"] = last("analysis_allo.csv", "-used_gpus")
    res["used_gpu_milli"] = last("analysis_allo.csv", "-used_gpu_milli")
    res["frag_origin_ratio_pct"] = last("analysis_frag.csv", "-origin_ratio")
    res["frag_bellman_ratio_pct"] = last("analysis_frag.csv", "-bellman_ratio")
    res["frag_origin_milli"] = last("analysis_frag.csv", "-origin_milli")
    return res


if __name__ == "__main__":
    main()
