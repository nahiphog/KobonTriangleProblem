import sys, math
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

def fast_T(L):
    pts={}
    for i,j in combinations(range(m),2):
        P=inter_lines(L[i],L[j])
        if P is None: return None,0
        pts[(i,j)]=P; pts[(j,i)]=P
    tp=0
    for a,b,c in combinations(range(m),3):
        if abs(pts[(a,b)][0]-pts[(a,c)][0])<1e-6 and abs(pts[(a,b)][1]-pts[(a,c)][1])<1e-6: tp+=1
    per={}
    for i in range(m):
        per[i]=sorted([(pts[(i,j)][0],pts[(i,j)][1],j) for j in range(m) if j!=i])
    pos=[{} for _ in range(m)]
    for i in range(m):
        blk=-1; last=None
        for x,y,j in per[i]:
            key=(round(x,9),round(y,9))
            if key!=last: blk+=1; last=key
            pos[i][j]=blk
    T=0
    for a,b,c in combinations(range(m),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        T+=1
    return T,tp

def full(L):
    T,tp=fast_T(L)
    if T is None: return None
    pts={}
    for i,j in combinations(range(m),2):
        P=inter_lines(L[i],L[j])
        pts[(i,j)]=P; pts[(j,i)]=P
    per={i:sorted([(round(pts[(i,j)][0],9),round(pts[(i,j)][1],9),j) for j in range(m) if j!=i]) for i in range(m)}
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
            seg=(a,frozenset(( (round(pts[(a,o[0])][0],9),round(pts[(a,o[0])][1],9)),(round(pts[(a,o[1])][0],9),round(pts[(a,o[1])][1],9)) )))
            owner[seg]+=1
    sh=sum(1 for v in owner.values() if v>1)
    return T,tp,sh

def through_dir(P,u,v):
    a,b=v,-u
    c=-(a*P[0]+b*P[1])
    return np.array([a,b,c],dtype=float)

high=[]; stats=Counter(); tested=0
for (i,j) in combinations(range(m),2):
    P=inter_lines(Lbase[i],Lbase[j])
    if P is None: continue
    for k in range(m):
        if k in (i,j): continue
        for u in range(-2,3):
            for v in range(-2,3):
                if u==0 and v==0: continue
                L=list(Lbase); L[k]=through_dir(P,u,v)
                T,tp=fast_T(L); tested+=1
                if T is None or tp!=1 or T<66: continue
                r=full(L)
                if r is None: continue
                T2,tp2,sh=r
                stats[(T2,sh)]+=1
                if T2>=68: high.append((T2,sh,i,j,k,u,v))
print("tested",tested)
print("high-T (T,sh) distribution:")
for k in sorted(stats): print(k,stats[k])
print("examples:",high[:12])
