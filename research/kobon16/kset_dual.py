import sys, json, math
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature

def dual_points(L, seed=1):
    rng=np.random.default_rng(seed)
    M=rng.normal(size=(3,3))
    pts=[]
    for (a,b,c) in L:
        v=M@np.array([a,b,c],dtype=float)
        if abs(v[2])<1e-9: return None
        pts.append(np.array([v[0]/v[2], v[1]/v[2]]))
    return pts

def ksets(pts):
    n=len(pts); out=[]
    for i in range(n):
        for j in range(n):
            if i==j: continue
            left=[]
            for r in range(n):
                if r in (i,j): continue
                d=(pts[j][0]-pts[i][0])*(pts[r][1]-pts[i][1])-(pts[j][1]-pts[i][1])*(pts[r][0]-pts[i][0])
                if d>1e-9: left.append(r)
            if len(left)==3:
                out.append(frozenset(left))
    return set(out)

cells=json.load(open(r"research/kobon16/interior32.json"))
c=next(x for x in cells if x["cc"]==[6,6,6])
g=np.array(c["g"]); th=[0.0]
for x in g: th.append(th[-1]+2*math.pi*x)
L=build_lines(np.array(th[1:6]))
pts=dual_points(L)
print("dual points ok",pts is not None)
K=ksets(pts)
print("3-sets",len(K))
bytype={}
for t in K:
    q=sum(1 for x in t if x<6)
    bytype[(q,3-q)]=bytype.get((q,3-q),0)+1
print("types",bytype)
# per diagonal
for k in range(3):
    d=6+k
    ts=[t for t in K if d in t and sum(1 for x in t if x<6)==2]
    print("Q",k,"count",len(ts),sorted(tuple(sorted(t)) for t in ts))
