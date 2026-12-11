import sys, json, math, random, time
import numpy as np
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, t_from_sig, MARGIN, TOL, VERSION

random.seed(99)
A=json.load(open(r"research/kobon16/ds_A.json"))
B=json.load(open(r"research/kobon16/ds_B.json"))
cells=[("A",c) for c in A["cells"]]+[("B",c) for c in B["cells"]]
knownA={c["sig"] for c in A["cells"]}; knownB={c["sig"] for c in B["cells"]}
print("cells",len(cells),"A",len(knownA),"B",len(knownB),flush=True)

def inside(y):
    return all(y[i]>y[i-1]+1e-5 for i in range(1,5)) and y[0]>1e-5 and y[4]<2*math.pi-1e-5

new={}  # sig -> {"parents":set(), "x":..., "T":...}
t0=time.time()
count=0
for idx,(comp,c) in enumerate(cells):
    x=np.array(c["x"])
    for _ in range(100):
        u=np.array([random.gauss(0,1) for _ in range(5)])
        n=np.linalg.norm(u)
        if n<1e-9: continue
        u/=n
        for r in (0.01,0.03,0.1,0.3):
            y=x+r*u
            if not inside(y): continue
            L=build_lines(y)
            if L is None: continue
            d=disc_all(L)
            if min(abs(v) for v in d.values())<=MARGIN: continue
            sig=signature(L)
            if sig is None: continue
            s=str(sig)
            if s in knownA or s in knownB: continue
            if s not in new:
                new[s]={"parents":set(),"x":y.tolist(),"T":t_from_sig(sig),"src":comp}
                if t_from_sig(sig)>=19:
                    print("COUNTEREXAMPLE T",t_from_sig(sig),y,flush=True)
            new[s]["parents"].add(comp)
            count+=1
    if (idx+1)%50==0:
        print("processed",idx+1,"new",len(new),"elapsed",round(time.time()-t0,1),flush=True)

print("evaluations accepted",count,"new signatures",len(new),"time",round(time.time()-t0,1))
both=[s for s,v in new.items() if len(v["parents"])==2]
onlyA=[s for s,v in new.items() if v["parents"]=={"A"}]
onlyB=[s for s,v in new.items() if v["parents"]=={"B"}]
print("new found from A only",len(onlyA),"B only",len(onlyB),"BOTH (bridges)",len(both))
print("T distribution new", {t: sum(1 for v in new.values() if v["T"]==t) for t in sorted({v["T"] for v in new.values()})})
json.dump([{"sig":s,"x":v["x"],"T":v["T"],"parents":sorted(v["parents"])} for s,v in new.items()],
          open(r"research/kobon16/shell_new.json","w"))
for s in both[:5]:
    print("bridge example", new[s]["T"], new[s]["x"][:2])
