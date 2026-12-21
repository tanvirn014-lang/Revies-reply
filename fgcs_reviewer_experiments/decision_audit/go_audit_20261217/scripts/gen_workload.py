"""Generate a Go-simulator cluster dir (1213 OpenB GPU nodes + 500 synthetic pods) for one seed.
Reuses fgcs_reviewer_experiments/scripts/workload_generator.py read-only. NO soft-gpu-preference annotation is emitted
(matches the manuscript statement that the primary workload carries none)."""
import sys, shutil, hashlib, json
from pathlib import Path
repo = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(repo / "fgcs_reviewer_experiments" / "scripts"))
from workload_generator import generate_synthetic_workload
seed = int(sys.argv[1]); out = Path(sys.argv[2])
if out.exists(): sys.exit(f"refusing to overwrite {out}")
(out / "node").mkdir(parents=True); (out / "pod").mkdir()
shutil.copy(repo / "data/node_yaml/openb_node_list_gpu_node.yaml", out / "node" / "nodes.yaml")
pods = generate_synthetic_workload(seed=seed, num_pods=500)
docs = []
for p in pods:
    ann = {}
    if p["num_gpu"] > 0:
        ann = {"alibabacloud.com/gpu-milli": "1000", "alibabacloud.com/gpu-count": str(p["num_gpu"])}
    a = "".join(f"    {k}: \"{v}\"\n" for k, v in ann.items())
    docs.append(f"""apiVersion: v1
kind: Pod
metadata:
  name: {p['name']}
  namespace: audit
{('  annotations:\n' + a) if a else ''}spec:
  containers:
  - image: tensorflow:latest
    name: main
    resources:
      limits:
        cpu: {p['cpu_milli']}m
        memory: {p['memory_mib']}Mi
      requests:
        cpu: {p['cpu_milli']}m
        memory: {p['memory_mib']}Mi
""")
(out / "pod" / "pods.yaml").write_text("---\n".join(docs))
(out / "workload.json").write_text(json.dumps(pods, indent=0))
print(seed, len(pods), "gpu pods", sum(p["num_gpu"] > 0 for p in pods), "sha256", hashlib.sha256((out/"pod"/"pods.yaml").read_bytes()).hexdigest())
