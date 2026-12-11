import random
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict

random.seed(303)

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

def ev(L,i,P): return L[i][0]*P[0]+L[i][1]*P[1]+L[i][2]

def span_interior(L, D, tri):
    s=[ev(L,D,v) for v in tri]
    pos=sum(1 for x in s if x>0); neg=sum(1 for x in s if x<0)
    z=sum(1 for x in s if x==0)
    if pos>0 and neg>0: return True
    if z==1 and (pos>0 or neg>0) and not (pos>0 and neg>0):
        return False
    if z>=2: return False
    return False

def analyze(L):
    m=len(L)
    pts={}
    for i,j in combinations(range(m),2):
        P=inter(L,i,j)
        if P is None: return None
        pts[(i,j)]=P; pts[(j,i)]=P
    tps=[(a,b,c) for a,b,c in combinations(range(m),3) if pts[(a,b)]==pts[(a,c)]]
    if len(tps)!=1: return None
    tp=tps[0]; P=pts[(tp[0],tp[1])]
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
    shared=[(k,v) for k,v in owner.items() if len(v)>1 and P in k[1]]
    if not shared: return None
    (A,seg),ts=shared[0]
    Q=[x for x in seg if x!=P][0]
    others=[x for x in range(m) if x!=A and x not in ts[0] and x not in ts[1]]
    # common line D: the third line of the triangles
    t1,t2=ts
    D=[x for x in t1 if x!=A and x not in seg and x!=A]
    # find D as the line in t1 not equal A and not the other line
    D=[x for x in t1 if x!=A]
    D=[x for x in D if any(x in t2 for _ in [0])]
    D=[x for x in t1 if x!=A and x in t2][0]
    B=[x for x in t1 if x!=A and x!=D][0]
    C=[x for x in t2 if x!=A and x!=D][0]
    T1=[P,Q,pts[(t1[0],t1[1])] if False else None]
    # vertices of triangles from the triple
    def verts(t):
        return [pts[(t[0],t[1])],pts[(t[1],t[2])],pts[(t[0],t[2])]]
    V1=verts(t1); V2=verts(t2)
    return P,L,A,B,C,D,V1,V2

found=None
for s in range(3000):
    L=[randline() for _ in range(13)]
    P0=inter(L,0,1)
    if P0 is None: continue
    R=(F(random.randint(-20,20)),F(random.randint(-20,20)))
    if R==P0: continue
    L.append(through(P0,R)); L.append(randline()); L.append(randline())
    r=analyze(L)
    if r: found=r; break
print("found",found is not None)
if found:
    P,L,A,B,C,D,V1,V2=found
    print("A,B,C,D",A,B,C,D,"P",P)
    # sample candidate lines D' through points of B
    viol=0; tested=0
    for _ in range(4000):
        t=F(random.randint(-50,50),random.randint(1,50))
        # point on B: P + t*direction of B
        a,b,c=L[B]; dv=(-b,a)
        Qp=(P[0]+t*dv[0],P[1]+t*dv[1])
        if Qp==P: continue
        # random direction
        ang=random.random()*6.28318
        import math
        dirv=(math.cos(ang),math.sin(ang))
        # line through Qp with direction dirv: a=y1-y2 etc via two points
        Q2=(Qp[0]+F(dirv[0]).limit_denominator(1000),Qp[1]+F(dirv[1]).limit_denominator(1000))
        if Q2==Qp: continue
        Lp=L+[through(Qp,Q2)]
        Dp=len(Lp)-1
        PA=inter(Lp,Dp,A); PC=inter(Lp,Dp,C)
        if PA is None or PC is None: continue
        sA=ev(Lp,B,PA); sC=ev(Lp,B,PC)
        if sA==0 or sC==0 or (sA>0)==(sC>0): continue
        tested+=1
        hit=span_interior(Lp,Dp,V1) or span_interior(Lp,Dp,V2)
        if not hit: viol+=1
    print("tested",tested,"violations",viol)
