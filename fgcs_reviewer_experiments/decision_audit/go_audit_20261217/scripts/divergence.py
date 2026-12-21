import json, sys
from pathlib import Path
runs = Path(sys.argv[1]); a = sys.argv[2]; b = sys.argv[3]
L = lambda n: [json.loads(l) for l in open(runs/n/"trace.jsonl")]
A, B = L(a), L(b)
print("records", len(A), len(B))
first = None; ndiff = 0
for x, y in zip(A, B):
    assert x["pod"] == y["pod"]
    if x["selected"] != y["selected"]:
        ndiff += 1
        if first is None: first = (x, y)
print("decisions with different selected node:", ndiff, "of", min(len(A), len(B)))
x, y = first
print("FIRST DIVERGENCE seq", x["seq"], x["pod"], "cpu", x["podCpuMilli"], "mem", x["podMemBytes"], "gpu", x["podGpuCount"])
for nm, r in ((a, x), (b, y)):
    cs = {c["n"]: c for c in r["cands"]}
    s = cs.get(r["selected"], {})
    print(f"  [{nm}] feasible={r['numFeasible']} scoresKnown={r['scoresKnown']} max={r['max']} nTies={len(r['ties'] or [])} selected={r['selected']} sel_gpuCap={s.get('gpuCap')} model={s.get('gpuModel')} cpuReq/alloc={s.get('cpuReq')}/{s.get('cpuAlloc')} memReq/alloc={s.get('memReq')}/{s.get('memAlloc')} score={s.get('s')}")
    top = sorted(r["cands"], key=lambda c: (-c["s"], c["n"]))[:5]
    print("   top5:", [(c["n"], c["s"], c["gpuCap"], c["cpuReq"]) for c in top])
    print("   iteration-order first 3:", [c["n"] for c in r["cands"][:3]])
    if r["ties"]: print("   min-name tie member:", min(r["ties"]), " (selected==min tie:", min(r["ties"]) == r["selected"], ")")
# tie statistics
for nm, R in ((a, A), (b, B)):
    nt = [len(r["ties"] or []) for r in R if r["scoresKnown"] and r["numFeasible"] > 1]
    one = sum(1 for r in R if r["numFeasible"] == 1); fe = [r["numFeasible"] for r in R if r["numFeasible"]>0]
    print(f"[{nm}] decisions with tie>1: {sum(t>1 for t in nt)}/{len(nt)}; single-feasible shortcut: {one}; mean feasible {sum(fe)/len(fe):.1f}; failed {sum(r['failed'] for r in R)}")
