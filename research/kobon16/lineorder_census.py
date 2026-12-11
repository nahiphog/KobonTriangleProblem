import sys, json, math, time
import numpy as np
from itertools import combinations
from collections import Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, _inter

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(31)

def line_orders(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    try:
        L=build_lines(np.array(th[1:6]))
        if L is None: return None
        orders=[]
        for i in range(9):
            a,b,c=L[i]; d=(-b,a)
            pts=[]
            for j in range(9):
                if i==j: continue
                P=_inter(L[i],L[j])
                if P is None: return None
                pts.append((P[0]*d[0]+P[1]*d[1], j))
            pts.sort()
            orders.append(tuple(j for _,j in pts))
        return tuple(orders)
    except Exception:
        return None

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

cells=json.load(open(r"research/kobon16/interior32.json"))
t0=time.time(); varying=[]; rows=[]
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    sigs=Counter(); valid=0; tried=0
    while valid<60 and tried<60000:
        tried+=1
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        s=line_orders(g)
        if s is None: continue
        valid+=1; sigs[s]+=1
    rows.append((c["bits"],valid,len(sigs)))
    if len(sigs)>1: varying.append((c["bits"],valid,len(sigs)))
    print(c["bits"],"valid",valid,"orders",len(sigs),flush=True)

print("DONE patterns",len(rows),"varying",len(varying),"time",round(time.time()-t0,1))
for b,valid,ns in varying: print("VARY",b,"valid",valid,"nsig",ns)
json.dump(rows,open(r"research/kobon16/lineorder_census.json","w"))
