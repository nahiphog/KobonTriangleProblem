import sys, json, math
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, _inter

def dual_points(L, seed=1):
    rng=np.random.default_rng(seed)
    M=rng.normal(size=(3,3))
    pts=[]
    for (a,b,c) in L:
        v=M@np.array([a,b,c],dtype=float)
        pts.append(v)
    # normalize to affine, requiring all finite
    if any(abs(v[2])<1e-9 for v in pts): return None
    return [np.array([v[0]/v[2],v[1]/v[2]]) for v in pts]

cells=json.load(open(r"research/kobon16/interior32.json"))
c=next(x for x in cells if x["cc"]==[6,6,6])
g=np.array(c["g"]); th=[0.0]
for x in g: th.append(th[-1]+2*math.pi*x)
L=build_lines(np.array(th[1:6]))
P=dual_points(L)
print("dual ok",P is not None)
if P:
    # convex hull size
    from scipy.spatial import ConvexHull
    pts=np.array(P); h=ConvexHull(pts)
    print("hull size",len(h.vertices), "indices",sorted(h.vertices.tolist()))
    # circular order by angle around centroid
    cen=pts.mean(axis=0)
    ang=[math.atan2(p[1]-cen[1],p[0]-cen[0]) for p in pts]
    order=sorted(range(9), key=lambda i: ang[i])
    print("circular order",order)
    # triangles and sign vectors
    sg=signature(L)
    pos=[{} for _ in range(9)]
    for i in range(9):
        for bi,blk in enumerate(sg[i]):
            for j in blk: pos[i][j]=bi
    tri=[]
    for a,b,cc in combinations(range(9),3):
        if abs(pos[a][b]-pos[a][cc])!=1: continue
        if abs(pos[b][a]-pos[b][cc])!=1: continue
        if abs(pos[cc][a]-pos[cc][b])!=1: continue
        tri.append((a,b,cc))
    print("triangles",len(tri))
    for t in tri[:6]:
        V=[_inter(L[t[0]],L[t[1]]),_inter(L[t[1]],L[t[2]]),_inter(L[t[0]],L[t[2]])]
        C=np.mean(np.array(V),axis=0)
        S=frozenset(i for i in range(9) if L[i][0]*C[0]+L[i][1]*C[1]+L[i][2]>0)
        # blocks in circular order
        seq=[1 if x in S else 0 for x in order]
        blocks=sum(1 for i in range(9) if seq[i]==1 and seq[(i-1)%9]==0)
        q=sum(1 for x in S if x<6)
        print("tri",t,"|S|",len(S),"blocks",blocks,"qcount",q)
