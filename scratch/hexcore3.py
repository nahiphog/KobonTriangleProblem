from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict
import random, math
random.seed(11)

def rat_pt(t):
    t=F(t)
    return ((1-t*t)/(1+t*t), 2*t/(1+t*t))
def angle_key(p): return math.atan2(float(p[1]),float(p[0]))
def tangent(p): return (p[0],p[1],F(-1))
def through(P,Q):
    x1,y1=P; x2,y2=Q
    a=y1-y2; b=x2-x1; c=x1*y2-x2*y1
    if a<0 or (a==0 and b<0): a,b,c=-a,-b,-c
    return (F(a),F(b),F(c))
def inter(L,i,j):
    a,b=L[i],L[j]; d=a[0]*b[1]-a[1]*b[0]
    if d==0: return None
    return ((a[1]*b[2]-a[2]*b[1])/d,(a[2]*b[0]-a[0]*b[2])/d)
def analyze(L):
    m=len(L); pts={}
    for i,j in combinations(range(m),2):
        Pi=inter(L,i,j)
        if Pi is None: return None
        pts[(i,j)]=Pi; pts[(j,i)]=Pi
    tps=[]
    for a,b,c in combinations(range(m),3):
        if pts[(a,b)]==pts[(a,c)]: tps.append((a,b,c))
    per={i:sorted([(pts[(i,j)],j) for j in range(m) if j!=i]) for i in range(m)}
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
        uniq=[]
        for Pt,j in per[i]:
            if not uniq or uniq[-1]!=Pt: uniq.append(Pt)
        for k in range(len(uniq)-1): segs.add((i,frozenset((uniq[k],uniq[k+1]))))
    owner=defaultdict(list)
    for t in tri:
        for a in t:
            o=[x for x in t if x!=a]
            owner[(a,frozenset((pts[(a,o[0])],pts[(a,o[1])])))].append(t)
    shared={k:v for k,v in owner.items() if len(v)>1}
    return len(tri),len(segs),len(owner),shared,tps,per,tri,pts

ts=list(range(-15,16)); ts=[t for t in ts if t!=0]
best=None; r6=0; tried=0
for attempt in range(4000):
    samp=random.sample(ts,6)
    ptsort=sorted([rat_pt(t) for t in samp], key=angle_key)
    L=[tangent(p) for p in ptsort]
    V=[inter(L,i,(i+1)%6) for i in range(6)]
    if any(v is None for v in V): continue
    D=[through(V[i],V[(i+3)%6]) for i in range(3)]
    res=analyze(L+D)
    if res is None: continue
    T,S,U,shared,tps,per,tri,pts=res
    if len(tps)!=7: continue
    tried+=1
    P=inter(D,0,1)
    sec=[]
    for t in tri:
        vv=[pts[(t[0],t[1])],pts[(t[0],t[2])],pts[(t[1],t[2])]]
        if P in vv: sec.append(t)
    if len(sec)==6:
        r6+=1
        if best is None or T>best[0]:
            best=(T,S,U,3*T-U,shared,tps,tri,pts,P,sec,samp)
        if r6<=3:
            print("r6 found attempt",attempt,"T",T,"sh",3*T-U,"samp",samp)
print("tried",tried,"r6",r6)
if best:
    T,S,U,sh,shared,tps,tri,pts,P,sec,samp=best
    print("BEST r6: T",T,"S",S,"U",U,"sh",sh,"t3",len(tps),"samp",samp)
    print("sector triangles",sec)
    print("shared incident to P",sum(1 for (i,s) in shared if P in s))
    for (i,s),v in shared.items():
        if P in s: print("  shared at P: line",i,"owners",v)
