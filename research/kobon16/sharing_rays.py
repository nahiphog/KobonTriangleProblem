import random
from fractions import Fraction as F
from itertools import combinations
from collections import Counter, defaultdict

random.seed(77)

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
    return (F(y1-y2),F(x2-x1),F(x1*y2-x2*y1))

def analyze(L):
    m=len(L)
    pts={}
    for i,j in combinations(range(m),2):
        P=inter(L,i,j)
        if P is None: return None
        pts[(i,j)]=P; pts[(j,i)]=P
    # triple points
    tps=[]
    for a,b,c in combinations(range(m),3):
        if pts[(a,b)]==pts[(a,c)]: tps.append((a,b,c))
    if len(tps)!=1: return None
    tp=tps[0]; P=pts[(tp[0],tp[1])]
    per={}
    for i in range(m):
        per[i]=sorted([(pts[(i,j)],j) for j in range(m) if j!=i])
    pos=[{} for _ in range(m)]
    for i in range(m):
        blk=-1; last=None
        for Pt,j in per[i]:
            if Pt!=last: blk+=1; last=Pt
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
        for Pt,j in arr:
            if not uniq or uniq[-1]!=Pt: uniq.append(Pt)
        for k in range(len(uniq)-1):
            segs.add((i,frozenset((uniq[k],uniq[k+1]))))
    owner=defaultdict(list)
    for t in tri:
        for a in t:
            o=[x for x in t if x!=a]
            owner[(a,frozenset((pts[(a,o[0])],pts[(a,o[1])])))].append(t)
    shared=[(k,v) for k,v in owner.items() if len(v)>1]
    rays=[]
    for (i,s),v in shared:
        if P in s:
            Q=[x for x in s if x!=P][0]
            # side: parameter along line i direction
            a,b,c=L[i]; d=(-b,a)
            t=(Q[0]-P[0])*d[0]+(Q[1]-P[1])*d[1]
            rays.append((i,1 if t>0 else -1))
        else:
            rays.append(('noP',i))
    return len(tri), tuple(sorted(rays)), tp

sh2=Counter(); allpat=Counter(); samples=0
for s in range(4000):
    L=[randline() for _ in range(13)]
    P=inter(L,0,1)
    if P is None: continue
    R=(F(random.randint(-20,20)),F(random.randint(-20,20)))
    if R==P: continue
    L.append(through(P,R)); L.append(randline()); L.append(randline())
    r=analyze(L)
    if r is None: continue
    samples+=1
    T,rays,tp=r
    allpat[(len(rays),rays)]+=1
print("samples",samples)
for k,v in sorted(allpat.items(), key=lambda kv:-kv[1])[:15]:
    print(k,v)
print("max shared",max((k[0] for k in allpat), default=0))
