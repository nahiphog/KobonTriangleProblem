import sys, random
from fractions import Fraction as F
from itertools import combinations
from collections import Counter

random.seed(2026)

def randline():
    while True:
        a=random.randint(-30,30); b=random.randint(-30,30); c=random.randint(-60,60)
        if a==0 and b==0: continue
        return (F(a),F(b),F(c))

def inter(L,i,j):
    a,b=L[i],L[j]; d=a[0]*b[1]-a[1]*b[0]
    if d==0: return None
    return ((a[1]*b[2]-a[2]*b[1])/d,(a[2]*b[0]-a[0]*b[2])/d)

def through(P,Q):
    x1,y1=P; x2,y2=Q
    a=y1-y2; b=x2-x1; c=x1*y2-x2*y1
    return (F(a),F(b),F(c))

def analyze(L):
    m=len(L)
    pts={}
    for i,j in combinations(range(m),2):
        P=inter(L,i,j)
        if P is None: return None
        pts[(i,j)]=P; pts[(j,i)]=P
    per={}
    for i in range(m):
        arr=sorted([(pts[(i,j)],j) for j in range(m) if j!=i])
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
        arr=per[i]; uniq=[]
        for P,j in arr:
            if not uniq or uniq[-1][0]!=P: uniq.append(P)
        for k in range(len(uniq)-1):
            segs.add((i,frozenset((uniq[k],uniq[k+1]))))
    used=set()
    for t in tri:
        for a in t:
            o=[x for x in t if x!=a]
            used.add((a,frozenset((pts[(a,o[0])],pts[(a,o[1])]))))
    sh=len(used)-3*len(tri)  # negative of sharing; recompute as 3T-used
    sh=3*len(tri)-len(used)
    tp=sum(1 for t in combinations(range(m),3) if pts[(t[0],t[1])]==pts[(t[0],t[2])])
    return len(tri),len(segs),len(used),sh,tp

best=[]; cnt=Counter()
for s in range(1500):
    L=[randline() for _ in range(13)]
    P=inter(L,0,1)
    if P is None: continue
    R=(F(random.randint(-20,20)),F(random.randint(-20,20)))
    L.append(through(P,R))
    L.append(randline()); L.append(randline())
    r=analyze(L)
    if r is None: continue
    T,S,U,sh,tp=r
    cnt[(sh,tp)]+=1
    if sh>=2: best.append((T,sh,S,U,tp))
print("samples",sum(cnt.values()))
print("sh,tp distribution",dict(cnt))
print("sh>=2 examples",best[:10])
print("max sh",max((k[0] for k in cnt), default=None))
