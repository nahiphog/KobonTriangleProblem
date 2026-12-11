from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict

# rational points on unit circle (angles 0,53,127,180,233,307 deg)
PTS=[(F(1),F(0)),(F(4,5),F(3,5)),(F(3,5),F(4,5)),(F(0),F(1)),(F(-3,5),F(4,5)),(F(-4,5),F(3,5))]

def tangent(p):
    x0,y0=p
    return (x0,y0,F(-1))

# line through two rational points
def through(P,Q):
    x1,y1=P; x2,y2=Q
    a=y1-y2; b=x2-x1; c=x1*y2-x2*y1
    # normalize sign
    if a<0 or (a==0 and b<0): a,b,c=-a,-b,-c
    return (F(a),F(b),F(c))

def inter(L,i,j):
    a,b=L[i],L[j]; d=a[0]*b[1]-a[1]*b[0]
    if d==0: return None
    return ((a[1]*b[2]-a[2]*b[1])/d,(a[2]*b[0]-a[0]*b[2])/d)

L=[tangent(p) for p in PTS]
# hexagon vertices
V=[]
for i in range(6):
    V.append(inter(L,i,(i+1)%6))
# diagonals V0V3, V1V4, V2V5
D=[through(V[i],V[(i+3)%6]) for i in range(3)]
# check concurrency
P0=inter(D,0,1); P1=inter(D,0,2)
print("diagonal concurrency:",P0,P1,P0==P1)
allL=L+D
# projective transform to remove parallels: l -> (a-c, b-c, c)
def proj(l):
    a,b,c=l
    return (a-c,b-c,c)
allL=[proj(l) for l in allL]
m=len(allL)
nm={0:'L0',1:'L1',2:'L2',3:'L3',4:'L4',5:'L5',6:'D0',7:'D1',8:'D2'}
def analyze(L,verbose=True):
    m=len(L)
    pts={}
    for i,j in combinations(range(m),2):
        Pi=inter(L,i,j)
        if Pi is None: return None
        pts[(i,j)]=Pi; pts[(j,i)]=Pi
    tps=[]
    for a,b,c in combinations(range(m),3):
        if pts[(a,b)]==pts[(a,c)]: tps.append((a,b,c))
    per={}
    for i in range(m):
        arr=sorted([(pts[(i,j)],j) for j in range(m) if j!=i])
        per[i]=arr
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
        for k in range(len(uniq)-1):
            segs.add((i,frozenset((uniq[k],uniq[k+1]))))
    owner=defaultdict(list)
    for t in tri:
        for a in t:
            o=[x for x in t if x!=a]
            owner[(a,frozenset((pts[(a,o[0])],pts[(a,o[1])])))].append(t)
    shared={k:v for k,v in owner.items() if len(v)>1}
    return len(tri),len(segs),len(owner),shared,tps,per,pos,tri,pts

res=analyze(allL)
T,S,U,shared,tps,per,pos,tri,pts=res
print("T",T,"segments",S,"used distinct",U,"sh",3*T-U,"t3",len(tps))
print("triple points:",[tuple(nm[x] for x in tp) for tp in tps])
print("shared segments:")
for (i,s),v in shared.items():
    print("  line",nm[i],[ (tuple(map(str,p))) for p in s], "owners",v)
# count triangular sectors at P (triangles incident to P)
P=P0
sec=[t for t in tri if P in [pts[(t[k],t[l])] for k,l in combinations(range(3),2)]]
print("triangles with vertex P:",len(sec),sec)
