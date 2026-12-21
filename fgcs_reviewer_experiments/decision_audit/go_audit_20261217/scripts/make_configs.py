import sys
from pathlib import Path
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
DISABLED = """RandomScore DotProductScore GpuClusteringScore GpuPackingScore BestFitScore FGDScore ImageLocality NodeAffinity PodTopologySpread TaintToleration NodeResourcesBalancedAllocation InterPodAffinity NodeResourcesLeastAllocated NodePreferAvoidPods""".split()
def sched(enabled="", plugincfg="", sel="best"):
    d = "\n".join(f"          - name: {n}" for n in DISABLED)
    en = f"        enabled:\n          - name: TierBinPackingScore\n            weight: 1000\n" if enabled else ""
    return f"""apiVersion: kubescheduler.config.k8s.io/v1beta1
kind: KubeSchedulerConfiguration
percentageOfNodesToScore: 100
profiles:
  - schedulerName: simon-scheduler
    plugins:
      filter:
        enabled:
          - name: Open-Gpu-Share
      score:
        disabled:
{d}
{en}      reserve:
        enabled:
          - name: Open-Gpu-Share
      bind:
        disabled:
          - name: DefaultBinder
        enabled:
          - name: Simon
{plugincfg or "    pluginConfig:\n"}      - name: Open-Gpu-Share
        args:
          dimExtMethod: share
          normMethod: max
          gpuSelMethod: {sel}
"""
def tbp(bits, ceiling_value=.85, penalty=.40):
    t, c, l = (b == "1" for b in bits)
    j = lambda b: "true" if b else "false"
    return sched(True, f"""    pluginConfig:
      - name: TierBinPackingScore
        args:
          gpuWeight: 0.625
          cpuWeight: 0.375
          memoryWeight: 0
          tier: {j(t)}
          ceiling: {j(c)}
          lookahead: {j(l)}
          cpuNodeBonus: true
          ceilingValue: {ceiling_value}
          penalty: {penalty}
          activation: 4
          remainder: 4
""", sel="TierBinPackingScore")
for b in ["000","001","010","011","100","101","110","111"]:
    (out / f"scheduler_tbp_{b}.yaml").write_text(tbp(b))
(out / "scheduler_zeroscore.yaml").write_text(sched(False))
