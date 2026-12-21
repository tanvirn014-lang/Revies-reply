import re, sys, csv, json, hashlib
from pathlib import Path
runs = Path(sys.argv[1]); rows = []
for d in sorted(runs.iterdir()):
    e = d / "stderr.txt"
    if not e.exists(): continue
    txt = e.read_text(errors="replace")
    placed = (d / "placements.txt").read_text().split("\n") if (d / "placements.txt").exists() else []
    placed = [l for l in placed if l]
    used = re.findall(r"Used nodes: (\d+); Used GPUs: (\d+); Used GPU Milli: (\d+)", txt)
    bell = re.findall(r"Frag ratio: ([\d.]+)%; \(bellman\)", txt)
    orig = re.findall(r"Frag ratio: ([\d.]+)%; Q124 ratio: ([\d.]+)%; \(origin\)", txt)
    unsched = re.findall(r"there are (\d+) unscheduled pods", txt)
    rows.append(dict(run=d.name, exit=(d/"exit.txt").read_text().strip() if (d/"exit.txt").exists() else "",
        admitted=len(placed), unscheduled=unsched[-1] if unsched else "0",
        active_nodes=used[-1][0] if used else "", used_gpus=used[-1][1] if used else "",
        frag_bellman_pct=bell[-1] if bell else "", frag_origin_Q124_pct=orig[-1][1] if orig else "",
        placement_sha=hashlib.sha256("\n".join(placed).encode()).hexdigest()[:12]))
w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
