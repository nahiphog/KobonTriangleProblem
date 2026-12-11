import random, math
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict

random.seed(909)
m=16

def randline():
    return [random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1)]
def inter(L,i,j):
    a,b=L[i],L[j]; d=a[0]*b[1]-a[1]*b[0]
    if abs(d)<1e-9: return None
    return ((a[1]*b[2]-a[2]*b[1])/d,(a[2]*b[0]-a[0]*b[2])/d)
def through(P,ang):
    u,v=math.cos(ang),math.sin(ang)
    return [v,-u,-(v*P[0]-u*P[1])]

def check(L):
    pts={}
    for i,j in combinations(range(m),2):
        P=inter(L,i,j)
        if P is None: return None
        pts[(i,j)]=P; pts[(j,i)]=P
    order={i:sorted([(round(pts[(i,j)][0],7),round(pts[(i,j)][1],7),j) for j in range(m) if j!=i]) for i in range(m)}
    pos=[{} for _ in range(m)]
    for i in range(m):
        blk=-1; last=None
        for x,y,j in order[i]:
            if (x,y)!=last: blk+=1; last=(x,y)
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
        for x,y,j in order[i]:
            if not uniq or uniq[-1]!=(x,y): uniq.append((x,y))
        for t in range(len(uniq)-1): segs.add((i,frozenset((uniq[t],uniq[t+1]))))
    owner=defaultdict(int)
    for t in tri:
        for a in t:
            o=[x for x in t if x!=a]
            s1=(round(pts[(a,o[0])][0],7),round(pts[(a,o[0])][1],7))
            s2=(round(pts[(a,o[1])][0],7),round(pts[(a,o[1])][1],7))
            owner[(a,frozenset((s1,s2)))]+=1
    st={s:("missing" if owner.get(s,0)==0 else ("used" if owner.get(s,0)==1 else "shared")) for s in segs}
    ext={}
    for i in range(m):
        ext[i]=( (round(order[i][0][0],7),round(order[i][0][1],7)), (round(order[i][-1][0],7),round(order[i][-1][1],7)) )
    miss_by=Counter()
    for (i,s),v in st.items():
        if v=="missing": miss_by[i]+=1
    res=Counter()
    for i in range(m):
        if miss_by[i]>0: continue
        for side in (0,1):
            v=ext[i][side]
            cross=None
            for j in range(m):
                if j!=i and (round(pts[(i,j)][0],7),round(pts[(i,j)][1],7))==v: cross=j; break
            if cross is None: continue
            if v in ext.get(cross,()): continue
            adj=[val for (k,s),val in st.items() if k==cross and v in s]
            res[tuple(sorted(adj))]+=1
    return res

agg=Counter(); samples=0
for _ in range(120):
    L=[randline() for _ in range(13)]
    P=inter(L,0,1)
    if P is None: continue
    L.append(through(P,random.uniform(0,6.28)))
    L.append(randline()); L.append(randline())
    r=check(L)
    if r is None: continue
    samples+=1; agg.update(r)
print("samples",samples)
for k,v in agg.items(): print(k,v)
