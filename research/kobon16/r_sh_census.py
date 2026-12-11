import random, math
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict

random.seed(505)

def randline():
    while True:
        a=random.randint(-30,30); b=random.randint(-30,30); c=random.randint(-60,60)
        if a==0 and b==0: continue
        return (float(a),float(b),float(c))

def inter(L,i,j):
    a,b=L[i],L[j]; d=a[0]*b[1]-a[1]*b[0]
    if abs(d)<1e-12: return None
    return ((a[1]*b[2]-a[2]*b[1])/d,(a[2]*b[0]-a[0]*b[2])/d)

def through(P,Q):
    x1,y1=P; x2,y2=Q
    return (float(y1-y2),float(x2-x1),float(x1*y2-x2*y1))

def analyze(L):
    m=len(L)
    pts={}
    for i,j in combinations(range(m),2):
        P=inter(L,i,j)
        if P is None: return None
        pts[(i,j)]=P; pts[(j,i)]=P
    tps=[]
    for a,b,c in combinations(range(m),3):
        if abs(pts[(a,b)][0]-pts[(a,c)][0])<1e-6 and abs(pts[(a,b)][1]-pts[(a,c)][1])<1e-6:
            tps.append((a,b,c))
    if not tps: return None
    per={i:sorted([(round(pts[(i,j)][0],7),round(pts[(i,j)][1],7),j) for j in range(m) if j!=i]) for i in range(m)}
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
    segs=set()
    for i in range(m):
        uniq=[]
        for x,y,j in per[i]:
            if not uniq or uniq[-1]!=(x,y): uniq.append((x,y))
        for k in range(len(uniq)-1):
            segs.add((i,frozenset((uniq[k],uniq[k+1]))))
    for t in tri:
        for a in t:
            o=[x for x in t if x!=a]
            s1=(round(pts[(a,o[0])][0],7),round(pts[(a,o[0])][1],7))
            s2=(round(pts[(a,o[1])][0],7),round(pts[(a,o[1])][1],7))
            owner[(a,frozenset((s1,s2)))]+=1
    shared=[k for k,v in owner.items() if v>1]
    out=[]
    for tp in tps:
        A,B,C=tp
        r=sum(1 for t in tri if sum(1 for x in t if x in (A,B,C))>=2)
        # shared segments with P endpoint
        P=pts[(A,B)]
        shl=0
        for (i,s) in shared:
            if any(abs(p[0]-P[0])<1e-6 and abs(p[1]-P[1])<1e-6 for p in s):
                shl+=1
        out.append((r,shl))
    return out

stats=Counter(); tots=Counter(); samples=0
for _ in range(600):
    L=[randline() for _ in range(10)]
    P1=inter(L,0,1)
    if P1 is None: continue
    R1=(random.randint(-20,20),random.randint(-20,20))
    L.append(through(P1,R1))
    P2=inter(L,3,4)
    if P2 is None: continue
    R2=(random.randint(-20,20),random.randint(-20,20))
    L.append(through(P2,R2))
    L.append(randline()); L.append(randline()); L.append(randline()); L.append(randline())
    r=analyze(L)
    if r is None: continue
    samples+=1
    for x in r: stats[x]+=1
    tots[(len(r),sum(x[1] for x in r))]+=1
print("samples",samples)
print("(t3,sh_total) distribution",dict(tots))
for k in sorted(stats): print("(r,sh_local)",k,"count",stats[k])
