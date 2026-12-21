"""Recompute Table 7 aggregates from the TRANSCRIBED Table 9 values (task brief, 2nd transcription).
Inputs are [MS]-transcribed, NOT verified against a manuscript file (none containing Tables 7/9 exists in the repo).
No value is altered; the only 'what-if' rows are labelled DIAGNOSTIC."""
import statistics as st, csv, sys
from decimal import Decimal, ROUND_HALF_UP
seeds=[42,123,456,789,1011]
T9={"Proposed":{"adm":[497,499,497,497,490],"nodes":[271,281,278,279,261],"frag":["22.511","22.491","23.235","22.706","22.795"]},
    "ZeroScore":{"adm":[500]*5,"nodes":[243,254,263,263,245],"frag":["20.734","20.091","20.857","20.321","20.622"]}}
T7={"Proposed":{"adm":"99.20","nodes":(274.0,8.2),"frag":(22.75,0.30)},
    "ZeroScore":{"adm":"100.00","nodes":(249.4,9.0),"frag":(20.53,0.31)}}
r2=lambda x,n=2: str(Decimal(repr(x)).quantize(Decimal(1).scaleb(-n),rounding=ROUND_HALF_UP))
rows=[]
def add(metric,t7,rec,status,ev): rows.append(dict(metric=metric,table7=t7,recomputed_from_table9=rec,original_raw_log_value="UNAVAILABLE",status=status,evidence=ev))
for pol in T9:
    adm=T9[pol]["adm"]; nodes=T9[pol]["nodes"]; frag=[Decimal(x) for x in T9[pol]["frag"]]; ff=[float(x) for x in frag]
    am=sum(adm)/len(adm)/500*100
    add(f"{pol} admission %",T7[pol]["adm"],f"{am:.2f}","MATCH" if r2(am)==T7[pol]["adm"] else "MISMATCH","mean(admitted)/500 over 5 seeds")
    for nm,vals,key,nd in (("active nodes",nodes,"nodes",1),("probe fragmentation %",ff,"frag",2)):
        m=st.mean(vals); sp=st.pstdev(vals); ss=st.stdev(vals)
        t7m,t7s=T7[pol][key]
        mm=r2(m,nd); ok_m= float(mm)==t7m
        add(f"{pol} {nm} mean",t7m,f"{m:.4f}","MATCH" if ok_m else "MISMATCH",f"mean of {vals}")
        add(f"{pol} {nm} SD (sample, n-1)",t7s,f"{ss:.4f}","MATCH" if round(ss,1 if key=='nodes' else 2)==t7s else "MISMATCH","statistics.stdev")
        add(f"{pol} {nm} SD (population, n)",t7s,f"{sp:.4f}","MATCH" if round(sp,1 if key=='nodes' else 2)==t7s else "MISMATCH","statistics.pstdev")
# DIAGNOSTICS only (not evidence of true values)
z=T9["ZeroScore"]["nodes"]
need=round(249.4*5-(sum(z)-z[3]))
add("DIAGNOSTIC: seed-789 ZeroScore nodes needed for mean 249.4","249.4",str(need),"DIAGNOSTIC ONLY","5*249.4 - sum(other four); arithmetic, not evidence")
z2=[243,254,263,242,245]
add("DIAGNOSTIC: sample SD if seed-789=242",9.0,f"{st.stdev(z2):.4f}","DIAGNOSTIC ONLY","consistency of SD with the hypothetical; not evidence")
# alternative: which single entry change would fix? list all single-position solutions
alts=[(seeds[i],round(249.4*5-(sum(z)-z[i]))) for i in range(5)]
add("DIAGNOSTIC: any single entry could be the odd one (seed,value needed)","249.4",str(alts),"DIAGNOSTIC ONLY","the arithmetic cannot say WHICH seed is wrong")
for r in rows: print(r["metric"],"|",r["table7"],"|",r["recomputed_from_table9"],"|",r["status"])
w=csv.DictWriter(open(sys.argv[1],"w",newline=""),fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
