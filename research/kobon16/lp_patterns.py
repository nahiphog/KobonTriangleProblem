import sys, math, json, time
import numpy as np
from itertools import combinations
from collections import Counter
from scipy.optimize import linprog
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
DELTA=1e-4; EPS=1e-6

def class_counts(sig):
    pos=[{} for _ in range(9)]
    for i in range(9):
        for bi,blk in enumerate(sig[i]):
            for j in blk: pos[i][j]=bi
    cnt=Counter()
    for a,b,c in combinations(range(9),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        s=sum(1 for x in (a,b,c) if x<6)
        cnt[(s,3-s)]+=1
    return (cnt[(3,0)],cnt[(2,1)],cnt[(1,2)])

def arc_coeffs(i,j):
    c=np.zeros(6)
    for k in range(i,j): c[k]=1.0
    return c

A_UB=[]; 
for i,j in PAIRS:
    A_UB.append(arc_coeffs(i,j))
A_UB=np.array(A_UB)

t0=time.time()
feasible=[]
for p in range(1<<15):
    bits=[(p>>k)&1 for k in range(15)]
    Aub=[]; bub=[]
    for k,(i,j) in enumerate(PAIRS):
        c=A_UB[k]
        if bits[k]==1:   # arc < 1/2
            Aub.append(c); bub.append(0.5-DELTA)
        else:            # arc > 1/2
            Aub.append(-c); bub.append(-(0.5+DELTA))
    res=linprog(np.zeros(6), A_ub=np.array(Aub), b_ub=np.array(bub),
                A_eq=np.ones((1,6)), b_eq=[1.0],
                bounds=[(EPS,1.0)]*6, method="highs")
    if res.success:
        g=res.x
        th=[0.0]
        for x in g: th.append(th[-1]+x)
        L=build_lines(np.array(th[1:6]))
        sig=signature(L) if L else None
        cc=class_counts(sig) if sig else None
        feasible.append({"bits":"".join(map(str,bits)),"g":[float(x) for x in g],"cc":cc})
    if (p+1)%8000==0:
        print("patterns",p+1,"feasible",len(feasible),"time",round(time.time()-t0,1),flush=True)

print("DONE feasible",len(feasible),"time",round(time.time()-t0,1))
print("sum distribution",Counter(sum(f["cc"][:2]) for f in feasible if f["cc"]))
print("cc distribution",Counter(f["cc"] for f in feasible if f["cc"]))
json.dump(feasible,open(r"research/kobon16/lp_patterns.json","w"))
