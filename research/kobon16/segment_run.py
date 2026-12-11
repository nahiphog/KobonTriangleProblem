import sys, math, random, json, time
import numpy as np
sys.path.insert(0, r"research/kobon16")
from segment_engine import bfs_seg, eval_at
from cell_engine import t_from_sig, VERSION, TOL, MARGIN

TWO_PI=2*math.pi
mode=sys.argv[1] if len(sys.argv)>1 else "A"

if mode=="A":
    ts=[4.0,-1.0,-2.0,0.2,-0.2,2/3]
    def t2a(t): return math.atan2(2*t/(1+t*t),(1-t*t)/(1+t*t))%(2*math.pi)
    base=sorted(t2a(t) for t in ts); base=[(a-base[0])%(2*math.pi) for a in base]
    seed=np.array(base[1:])
else:
    A=json.load(open(r"research/kobon16/ds_A.json"))
    ref={c["sig"] for c in A["cells"]}
    random.seed(2026); seed=None
    for _ in range(5000):
        x=np.array(sorted(random.uniform(0.05,TWO_PI-0.05) for _ in range(5)))
        s,L,d=eval_at(x)
        if s is not None and str(s) in ref:
            seed=x; break

print("mode",mode,"seed",seed,flush=True)
t0=time.time()
v=bfs_seg(seed,limit=3000,verbose=True)
dt=time.time()-t0
out={"meta":{"version":VERSION+"-seg","tol":TOL,"margin":MARGIN,"mode":mode,
             "seed":[float(z) for z in seed],"count":len(v),"time":dt},
     "cells":[{"sig":str(s),"x":[float(z) for z in x],"T":int(t_from_sig(s))} for s,x in v.items()]}
json.dump(out,open(rf"research/kobon16/ds_seg_{mode}.json","w"))
print("saved",len(v),"time",round(dt,1),flush=True)
