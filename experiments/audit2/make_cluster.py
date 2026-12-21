#!/usr/bin/env python3
"""Writes data/audit_cluster (topology A, no tier preferences) and data/audit_cluster_tier (topology B: same nodes and
pod order, plus fgcs.example/soft-gpu-preference annotations fixed in advance by pod size). Fixed by hand, not tuned to results."""
import os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
NODES = [("node-a", 8, 64000, 262144, "V100M32"), ("node-b", 8, 32000, 131072, "V100M16"),
         ("node-c", 4, 64000, 262144, "P100"), ("node-d", 2, 32000, 131072, "P100")]
# (name, gpus, cpu_m, mem_Mi)
PODS = [("p01", 1, 4000, 8192), ("p02", 1, 4000, 8192), ("p03", 1, 4000, 8192), ("p04", 2, 8000, 16384),
        ("p05", 4, 16000, 32768), ("p06", 1, 4000, 8192), ("p07", 1, 4000, 8192), ("p08", 2, 8000, 16384),
        ("p09", 1, 4000, 8192), ("p10", 1, 4000, 8192), ("p11", 2, 8000, 16384), ("p12", 8, 32000, 65536),
        ("p13", 1, 4000, 8192), ("p14", 4, 16000, 32768)]
PREF = {1: "P100", 2: "V100M16", 4: "V100M32", 8: "V100M32"}  # topology B only

def node_yaml():
    out = []
    for n, g, cpu, mem, model in NODES:
        res = f"    alibabacloud.com/gpu-count: '{g}'\n    alibabacloud.com/gpu-milli: '{g*1000}'\n    cpu: {cpu}m\n    memory: {mem}Mi\n    pods: '1001'\n"
        out.append(f"apiVersion: v1\nkind: Node\nmetadata:\n  labels:\n    alibabacloud.com/gpu-card-model: {model}\n    beta.kubernetes.io/os: linux\n    kubernetes.io/hostname: {n}\n    kubernetes.io/os: linux\n  name: {n}\nstatus:\n  allocatable:\n{res}  capacity:\n{res}\n")
    return "---\n".join(out)

def pod_yaml(tier):
    out = []
    for i, (n, g, cpu, mem) in enumerate(PODS):
        ann = f"    alibabacloud.com/creation-time: '2026-01-01T00:00:{i:02d}Z'\n    alibabacloud.com/gpu-count: '{g}'\n    alibabacloud.com/gpu-milli: '1000'\n"
        if tier:
            ann += f"    fgcs.example/soft-gpu-preference: {PREF[g]}\n"
        out.append(f"apiVersion: v1\nkind: Pod\nmetadata:\n  annotations:\n{ann}  name: audit-{n}\n  namespace: paib-gpu\nspec:\n  containers:\n  - image: tensorflow:latest\n    imagePullPolicy: Always\n    name: main\n    resources:\n      limits:\n        cpu: {cpu}m\n        memory: {mem}Mi\n      requests:\n        cpu: {cpu}m\n        memory: {mem}Mi\n  dnsPolicy: Default\n  restartPolicy: OnFailure\n")
    return "---\n".join(out)

for d, tier in (("audit_cluster", False), ("audit_cluster_tier", True)):
    p = os.path.join(ROOT, "data", d); os.makedirs(p, exist_ok=True)
    open(os.path.join(p, "audit_node_list.yaml"), "w", newline="\n").write(node_yaml())
    open(os.path.join(p, "audit_pod_list.yaml"), "w", newline="\n").write(pod_yaml(tier))
    print("wrote", p)
