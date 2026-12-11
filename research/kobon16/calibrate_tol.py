import sys, math, random
import numpy as np
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, _inter, TOL, disc_all, MARGIN

random.seed(7)
gaps=[]
for _ in range(4000):
    x=sorted(random.uniform(0.05,2*math.pi-0.05) for _ in range(5))
    L=build_lines(np.array(x))
    if L is None: continue
    if min(abs(v) for v in disc_all(L).values()) <= MARGIN: continue
    for i in range(9):
        d=(-L[i][1],L[i][0]); pts=[]
        for j in range(9):
            if i==j: continue
            P=_inter(L[i],L[j])
            if P is None: continue
            pts.append(P[0]*d[0]+P[1]*d[1])
        pts.sort()
        for a,b in zip(pts,pts[1:]):
            g=b-a
            if g>1e-12:
                gaps.append(g)
gaps.sort()
n=len(gaps)
print("samples",n)
for q in (0.001,0.01,0.05,0.5):
    print("quantile",q,"gap",gaps[int(q*n)])
print("min",gaps[0])
