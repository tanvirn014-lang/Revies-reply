#!/usr/bin/env python3
"""Per-run ceiling statistics for the sensitivity experiment. usage: sens_stats.py <run_dir> <trace_file> <penalty> ; writes <run_dir>/sens_stats.json"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import summarize
d, trace, pen = sys.argv[1], sys.argv[2], float(sys.argv[3])
summarize.PEN = pen
st, _ = summarize.trace_stats(f"{d}/{trace}")
keep = ["decisions_scored", "candidate_rows", "ceiling_active_row_rate", "ceiling_decisions_with_any_active", "ceiling_changed_selected_node_n",
        "ceiling_changed_selected_node_pct", "ceiling_changed_given_active_pct", "selected_node_ceiling_active_pct", "recompute_mismatch_rows",
        "lookahead_changed_selected_node_pct"]
json.dump({k: st[k] for k in keep}, open(f"{d}/sens_stats.json", "w"), indent=1)
print("stats ok", d)
