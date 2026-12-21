import json, re, sys, collections
from pathlib import Path
runs = Path(sys.argv[1])
# node capacity from the cluster yaml (key = original name suffix)
cap = {}; cur = None
for l in open(runs/"workload_seed42"/"node"/"nodes.yaml"):
    m = re.match(r"\s+name: (openb-node-\d+)", l)
    if m: cur = m.group(1)
    m = re.match(r"\s+alibabacloud.com/gpu-count: '(\d+)'", l)
    if m and cur and cur not in cap: cap[cur] = int(m.group(1))
print("nodes", len(cap), "capacity histogram", dict(collections.Counter(cap.values())), "total GPUs", sum(cap.values()))
def mix(run):
    names = {l.split()[1] for l in open(runs/run/"placements.txt")}
    c = collections.Counter(cap[n.split("-",1)[1]] for n in names)
    return len(names), dict(sorted(c.items()))
for r in ["seed42_zeroscore_instr_on","seed42_tbp_000_instr_on","seed42_tbp_011_instr_on","seed42_tbp_010_instr_on"]:
    print(r, mix(r))
# tie-set composition at decisions for tbp_000: GPU capacity of selected nodes vs ZeroScore's selection
for r in ["seed42_zeroscore_instr_on","seed42_tbp_000_instr_on"]:
    sel = collections.Counter(); 
    for l in open(runs/r/"trace.jsonl"):
        d = json.loads(l)
        if d["selected"]: 
            c = next(x for x in d["cands"] if x["n"]==d["selected"]); sel[int(c["gpuCap"])] += 1
    print(r, "selected-node GPU capacity over decisions:", dict(sorted(sel.items())))
