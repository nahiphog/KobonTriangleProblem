import json, math
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict

d=json.load(open(r"research/kobon16/best72_tp1.json"))
Lbase=[np.array(x,dtype=float) for x in d["lines"]]
m=16

def inter(L,i,j):
    a,b=L[i],L[j]; dd=a[0]*b[1]-a[1]*b[0]
    if abs(dd)<1e-12: return None
    return np.array([(a[1]*b[2]-a[2]*b[1])/dd,(a[2]*b[0]-a[0]*b[2])/dd])

def through(P,u,v):
    a,b=v,-u
    c=-(a*P[0]+b*P[1])
    return np.array([a,b,c],dtype=float)

def analyze(L):
    pts={}
    for i,j in combinations(range(m),2):
        P=inter(L,i,j)
        if P is None: return None
        pts[(i,j)]=P; pts[(j,i)]=P
    tps=[]
    for a,b,c in combinations(range(m),3):
        if np.linalg.norm(pts[(a,b)]-pts[(a,c)])<1e-7: tps.append((a,b,c))
    if len(tps)!=2: return None
    per={i:sorted([(round(pts[(i,j)][0],6),round(pts[(i,j)][1],6),j) for j in range(m) if j!=i]) for i in range(m)}
    pos=[{} for _ in range(m)]
    for i in range(m):
        blk=-1; last=None
        for x,y,j in per[i]:
            if (x,y)!=last: blk+=1; last=(x,y)
            pos[i][j]=blk
    tri=[]
    for a,b,c in combinations(range(m),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        tri.append((a,b,c))
    owner=defaultdict(int)
    for t in tri:
        for a in t:
            o=[x for x in t if x!=a]
            s1=(round(pts[(a,o[0])][0],6),round(pts[(a,o[0])][1],6))
            s2=(round(pts[(a,o[1])][0],6),round(pts[(a,o[1])][1],6))
            owner[(a,frozenset((s1,s2)))]+=1
    shared=[k for k,v in owner.items() if v>1]
    rs=[]; cs=[]
    for tp in tps:
        A,B,C=tp; P=pts[(A,B)]
        r=sum(1 for t in tri if sum(1 for x in t if x in (A,B,C))>=2)
        c=sum(1 for (i,s) in shared if i in (A,B,C) and any(np.linalg.norm(np.array(p)-P)<1e-6 for p in s))
        rs.append(r); cs.append(c)
    return len(tri),tuple(sorted(rs)),tuple(sorted(cs))

stats=Counter(); high=Counter()
for (i,j) in combinations(range(15),2):
    P=inter(Lbase,i,j)
    if P is None: continue
    for (u,v) in [(1,0),(0,1),(1,1),(1,-1),(1,2),(2,1),(1,3),(3,1)]:
        L=list(Lbase); L[15]=through(P,u,v)
        r=analyze(L)
        if r is None: continue
        T,rs,cs=r
        stats[(T,rs,cs)]+=1
        if T>=69: high[(T,rs,cs)]+=1
print("patterns T>=69 (T,rs,cs):")
for k,v in sorted(high.items(), key=lambda kv:-kv[0][0])[:20]: print(k,v)
print("max T",max(k[0] for k in stats))
