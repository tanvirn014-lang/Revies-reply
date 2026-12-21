import sys
d, seed, out = sys.argv[1], sys.argv[2], sys.argv[3]
open(out, "w").write(f"""apiVersion: simon/v1alpha1
kind: Config
metadata:
  name: audit
spec:
  cluster:
    customConfig: {d}
  customConfig:
    shufflePod: false
    workloadTuningConfig:
      ratio: 0
      seed: {seed}
""")
