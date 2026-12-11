import json, math
import numpy as np
from itertools import combinations
from collections import Counter

d=json.load(open(r"research/kobon16/best72_tp1.json"))
Lbase=[np.array(x,dtype=float) for x in d["lines"]]
m=16

def inter(L,i,j):
    a,b=L[i],L[j]; dd=a[0]*b[1]-a[1]*b[0]
    if abs(dd)<1e-12: return None
    return np.array([(a[1]*b[2]-a[2]*b[1])/dd,(a[2]*b[0]-a[0]*b[2])/dd])

def count(L):
    pts={}
    for i,j in combinations(range(m),2):
        P=inter(L,i,j)
        if P is None: return None,0
        pts[(i,j)]=P; pts[(j,i)]=P
    tp=0
    for a,b,c in combinations(range(m),3):
        if np.linalg.norm(pts[(a,b)]-pts[(a,c)])<1e-7: tp+=1
    per={i:sorted([(round(pts[(i,j)][0],7),round(pts[(i,j)][1],7),j) for j in range(m) if j!=i]) for i in range(m)}
    pos=[{} for _ in range(m)]
    for i in range(m):
        blk=-1; last=None
        for x,y,j in per[i]:
            if (x,y)!=last: blk+=1; last=(x,y)
            pos[i][j]=blk
    T=0
    for a,b,c in combinations(range(m),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        T+=1
    return T,tp

def through(P,u,v):
    a,b=v,-u
    c=-(a*P[0]+b*P[1])
    return np.array([a,b,c],dtype=float)

best=[]; stats=Counter()
for (i,j) in combinations(range(m),2):
    P=inter(Lbase,i,j)
    if P is None: continue
    for k in range(m):
        if k in (i,j): continue
        for (u,v) in [(1,0),(0,1),(1,1),(1,-1),(1,2),(2,1),(1,3),(3,1)]:
            L=list(Lbase); L[k]=through(P,u,v)
            T,tp=count(L)
            if T is None: continue
            stats[(T,tp)]+=1
            if T>=71: best.append((T,tp,i,j,k,u,v))
print("distribution top:")
for k in sorted(stats, reverse=True)[:12]: print(k,stats[k])
print("T>=71 examples",best[:15])
