import sys, json, math, time
import numpy as np
from itertools import combinations
from collections import Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, _inter

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(41)

def analyze(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    try:
        L=build_lines(np.array(th[1:6]))
        if L is None: return None
        sig=signature(L)
        if sig is None: return None
        pos=[{} for _ in range(9)]
        for i in range(9):
            for bi,blk in enumerate(sig[i]):
                for j in blk: pos[i][j]=bi
        tri=set()
        for a,b,c in combinations(range(9),3):
            if abs(pos[a][b]-pos[a][c])!=1: continue
            if abs(pos[b][a]-pos[b][c])!=1: continue
            if abs(pos[c][a]-pos[c][b])!=1: continue
            tri.add((a,b,c))
        sec=frozenset(t for t in tri if sum(1 for x in t if x>=6)==2)
        P=_inter(L[6],L[7])
        if P is None: return None
        angs=[]
        for i in (6,7,8):
            a,b,c=L[i]; d=(-b,a)
            base=math.atan2(d[1],d[0])
            angs.append(base%(2*math.pi)); angs.append((base+math.pi)%(2*math.pi))
        angs.sort()
        # rotation-normalized cyclic order
        k=min(range(6), key=lambda i: angs[i])
        order=tuple(round(angs[(k+i)%6],9) for i in range(6))
        rel=tuple(round(angs[(k+i)%6]-angs[k],9) for i in range(6))
        return frozenset(tri), sec, rel
    except Exception:
        return None

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

cells=json.load(open(r"research/kobon16/interior32.json"))
t0=time.time(); rows=[]
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    tris=Counter(); secs=Counter(); ords=Counter(); valid=0; tried=0
    while valid<40 and tried<80000:
        tried+=1
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        r=analyze(g)
        if r is None: continue
        valid+=1; tris[r[0]]+=1; secs[r[1]]+=1; ords[r[2]]+=1
    rows.append((c["bits"],valid,len(tris),len(secs),len(ords)))
    print(c["bits"],"valid",valid,"tri_sets",len(tris),"sector_sets",len(secs),"diag_orders",len(ords),flush=True)

print("DONE time",round(time.time()-t0,1))
print("varying tri",sum(1 for r in rows if r[2]>1),"sector",sum(1 for r in rows if r[3]>1),"diag",sum(1 for r in rows if r[4]>1))
json.dump(rows,open(r"research/kobon16/stability_diag.json","w"))
