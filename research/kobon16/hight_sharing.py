import sys, math, json
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict

L0=[(1,6,24),(2,5,-7),(6,10,-5),(3,3,-31),(3,2,-13),(14,6,-83),(33,6,23),
   (145,-6,-541),(88,-20,-185),(6,-3,-56),(15,-12,-62),(25,-30,-168),
   (3,-6,20),(1,-4,-3),(5,-30,48),(114,-114,3811)]
Lbase=[np.array(t,dtype=float) for t in L0]
m=16

def inter_lines(A,B):
    d=A[0]*B[1]-A[1]*B[0]
    if abs(d)<1e-12: return None
    return np.array([(A[1]*B[2]-A[2]*B[1])/d,(A[2]*B[0]-A[0]*B[2])/d])

def analyze(L):
    pts={}
    for i,j in combinations(range(m),2):
        P=inter_lines(L[i],L[j])
        if P is None: return None
        pts[(i,j)]=P; pts[(j,i)]=P
    tp=0
    for a,b,c in combinations(range(m),3):
        if np.linalg.norm(pts[(a,b)]-pts[(a,c)])<1e-7: tp+=1
    per={}
    for i in range(m):
        arr=sorted([(tuple(np.round(pts[(i,j)],12)),j) for j in range(m) if j!=i])
        per[i]=arr
    pos=[{} for _ in range(m)]
    for i in range(m):
        blk=-1; last=None
        for P,j in per[i]:
            if P!=last: blk+=1; last=P
            pos[i][j]=blk
    tri=[]
    for a,b,c in combinations(range(m),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        tri.append((a,b,c))
    segs=set()
    for i in range(m):
        uniq=[]
        for P,j in per[i]:
            if not uniq or uniq[-1]!=P: uniq.append(P)
        for k in range(len(uniq)-1): segs.add((i,frozenset((uniq[k],uniq[k+1]))))
    owner=defaultdict(list)
    for t in tri:
        for a in t:
            o=[x for x in t if x!=a]
            owner[(a,frozenset((tuple(np.round(pts[(a,o[0])],12)),tuple(np.round(pts[(a,o[1])],12)))) )].append(t)
    sh=3*len(tri)-len(owner)
    return len(tri), len(segs), len(owner), sh, tp

def through_dir(P,u,v):
    # line through P with direction (u,v)
    a,b=v,-u
    c=-(a*P[0]+b*P[1])
    return np.array([a,b,c],dtype=float)

best=[]; stats=Counter()
for (i,j) in combinations(range(m),2):
    P=inter_lines(Lbase[i],Lbase[j])
    if P is None: continue
    for k in range(m):
        if k in (i,j): continue
        for u in range(-4,5):
            for v in range(-4,5):
                if u==0 and v==0: continue
                L=list(Lbase); L[k]=through_dir(P,u,v)
                r=analyze(L)
                if r is None: continue
                T,S,U,sh,tp=r
                if tp!=1: continue
                stats[(T,sh)]+=1
                if T>=70 and sh>=2: best.append((T,sh,S,U,i,j,k,u,v))
print("configs with tp=1:",sum(stats.values()))
print("max T",max(k[0] for k in stats))
for (T,sh),c in sorted(stats.items()):
    if T>=68: print("T",T,"sh",sh,"count",c)
print("examples T>=70,sh>=2:",best[:10])
