import sys, math, random, json, time
import numpy as np
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, bfs, TOL, MARGIN, VERSION, CFG

TWO_PI=2*math.pi
mode=sys.argv[1] if len(sys.argv)>1 else "A"

if mode=="A":
    ts=[4.0,-1.0,-2.0,0.2,-0.2,2/3]
    def t2a(t): return math.atan2(2*t/(1+t*t),(1-t*t)/(1+t*t))%(2*math.pi)
    base=sorted(t2a(t) for t in ts); base=[(a-base[0])%(2*math.pi) for a in base]
    seed=np.array(base[1:])
else:
    random.seed(2026); seed=None
    for _ in range(5000):
        x=np.array(sorted(random.uniform(0.05,TWO_PI-0.05) for _ in range(5)))
        L=build_lines(x)
        if L is None: continue
        d=disc_all(L)
        if min(abs(v) for v in d.values())>MARGIN:
            seed=x; break

print("mode",mode,"config",VERSION,"tol",TOL,"seed",seed,flush=True)
t0=time.time()
v=bfs(seed,limit=3000,verbose=True)
dt=time.time()-t0
out={"meta":{"version":VERSION,"tol":TOL,"margin":MARGIN,"mode":mode,"seed":[float(z) for z in seed],"count":len(v),"time":dt},
     "cells":[{"sig":str(s),"x":[float(z) for z in data[0]],"T":int(__import__("cell_engine").t_from_sig(s))} for s,data in v.items()]}
json.dump(out,open(rf"research/kobon16/ds_{mode}.json","w"))
print("saved",len(v),"time",round(dt,1),flush=True)
