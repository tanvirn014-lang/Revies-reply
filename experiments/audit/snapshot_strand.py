import pandas as pd, glob
rows=[]
for seed in [42,123,456,789,1011]:
    for arm,d in (("proposed","TBP"),("noceil","TBP_noceil"),("zero","ZeroScore")):
        df=pd.read_csv(f"{d}/{seed}/snapshot/ds01/InitSchedule/node-snapshot.csv")
        g=[c for c in df.columns if c.startswith("gpu_milli_left_")]
        free=df[g].fillna(0).sum(axis=1)
        cpu_left=df["cpu_milli_left"]
        r=dict(seed=seed,arm=arm,free_gpu_milli=free.sum(),total_gpu_milli=df["gpu"].sum()*1000,
               cpu_milli_left_total=cpu_left.sum(),cpu_total_milli=df["cpu"].sum()*1000)
        for t in (4000,8000):
            r[f"free_gpu_milli_on_nodes_cpu_left_lt_{t}"]=free[cpu_left<t].sum()
        r["nodes_with_free_gpu_milli_ge_1000"]=int((free>=1000).sum())
        r["nodes_cpu_left_lt_8000"]=int((cpu_left<8000).sum())
        rows.append(r)
o=pd.DataFrame(rows); o["free_gpu_pct"]=100*o.free_gpu_milli/o.total_gpu_milli; o["cpu_left_pct"]=100*o.cpu_milli_left_total/o.cpu_total_milli
o["stranded_by_cpu_lt8000_pct_of_free"]=100*o.free_gpu_milli_on_nodes_cpu_left_lt_8000/o.free_gpu_milli
o.to_csv("snapshot_strand_summary.csv",index=False); print(o.round(2).to_string())
