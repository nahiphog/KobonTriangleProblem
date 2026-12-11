import sys, math, json, time
import numpy as np
from itertools import combinations
from collections import Counter
from scipy.optimize import linprog
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, MARGIN

PAIRS=[(i,j) for i,j in combinations(range(6),2)]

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

def coeff(i,j):
    c=np.zeros(7)
    for k in range(i,j): c[k]=1.0
    return c

t0=time.time(); feasible=[]
for p in range(1<<15):
    bits=[(p>>k)&1 for k in range(15)]
    Aub=[]; bub=[]
    for k,(i,j) in enumerate(PAIRS):
        c=coeff(i,j)
        if bits[k]==1:   # arc + t <= 1/2
            row=c.copy(); row[6]=1.0; Aub.append(row); bub.append(0.5)
        else:            # -arc + t <= -1/2
            row=-c; row[6]=1.0; Aub.append(row); bub.append(-0.5)
    for i in range(6):
        row=np.zeros(7); row[i]=-1.0; row[6]=1.0
        Aub.append(row); bub.append(0.0)
    cobj=np.zeros(7); cobj[6]=-1.0
    Aeq=np.zeros((1,7)); Aeq[0,:6]=1.0
    res=linprog(cobj, A_ub=np.array(Aub), b_ub=np.array(bub),
                A_eq=Aeq, b_eq=[1.0],
                bounds=[(0,1)]*6+[(0,0.5)], method="highs")
    if res.success and res.x[6] > 1e-7:
        g=res.x[:6]; t=res.x[6]
        th=[0.0]
        for x in g: th.append(th[-1]+2*math.pi*x)
        L=build_lines(np.array(th[1:6]))
        if L is None: continue
        d=disc_all(L)
        if min(abs(v) for v in d.values())<=MARGIN: continue
        sg=signature(L)
        if sg is None: continue
        cc=class_counts(sg)
        feasible.append({"bits":"".join(map(str,bits)),"g":[float(x) for x in g],
                         "t":float(t),"cc":cc,"T":sum(cc)})
    if (p+1)%8000==0:
        print("patterns",p+1,"feasible",len(feasible),"time",round(time.time()-t0,1),flush=True)

print("DONE",len(feasible),"time",round(time.time()-t0,1))
print("sum dist",Counter(f["cc"][0]+f["cc"][1] for f in feasible))
print("cc dist",Counter(f["cc"] for f in feasible))
print("min margin t",min(f["t"] for f in feasible) if feasible else None)
json.dump(feasible,open(r"research/kobon16/lp_patterns2.json","w"))
