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
    # cluster points with tolerance
    clusters=[]
    for P in set(pts.values()):
        found=False
        for c in clusters:
            if abs(c[0][0]-P[0])<1e-6 and abs(c[0][1]-P[1])<1e-6:
                c[1].append(P); found=True; break
        if not found: clusters.append([P,[P]])
    mult=[]
    for c in clusters:
        lines=set()
        for (i,j),P in pts.items():
            if abs(P[0]-c[0][0])<1e-6 and abs(P[1]-c[0][1])<1e-6:
                lines.add(i); lines.add(j)
        mult.append((c[0],len(lines)))
    tps=[]
    for a,b,c in combinations(range(m),3):
        if pts[(a,b)]==pts[(a,c)]: tps.append((a,b,c))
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
    segs=set()
    for i in range(m):
        uniq=[]
        for x,y,j in per[i]:
            if not uniq or uniq[-1]!=(x,y): uniq.append((x,y))
        for k in range(len(uniq)-1): segs.add((i,frozenset((uniq[k],uniq[k+1]))))
    owner=set()
    for t in tri:
        for a in t:
            o=[x for x in t if x!=a]
            s1=(round(pts[(a,o[0])][0],7),round(pts[(a,o[0])][1],7))
            s2=(round(pts[(a,o[1])][0],7),round(pts[(a,o[1])][1],7))
            owner.add((a,frozenset((s1,s2))))
    sh=3*len(tri)-len(owner)
    return len(tri),len(segs),len(owner),sh,len(tps),len(mult),sorted(mult,key=lambda z:-z[1])[:8]

for s in range(600):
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
    T,S,U,sh,ntp,npts,mults=r
    if ntp>=6 and sh>=14:
        print("sample",s,"T",T,"S",S,"U",U,"sh",sh,"ntriples",ntp,"npts",npts,"m",S-U)
        print("top mults (point, multiplicity):",mults)
        print("lines",L)
