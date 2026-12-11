import random, math
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict

random.seed(404)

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

def find():
    while True:
        L=[randline() for _ in range(13)]
        P=inter(L,0,1)
        if P is None: continue
        R=(F(random.randint(-20,20)),F(random.randint(-20,20)))
        if R==P: continue
        L.append(through(P,R)); L.append(randline()); L.append(randline())
        m=len(L)
        pts={}
        ok=True
        for i,j in combinations(range(m),2):
            Q=inter(L,i,j)
            if Q is None: ok=False; break
            pts[(i,j)]=Q; pts[(j,i)]=Q
        if not ok: continue
        tps=[(a,b,c) for a,b,c in combinations(range(m),3) if pts[(a,b)]==pts[(a,c)]]
        if len(tps)!=1: continue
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
        owner=defaultdict(list)
        for t in tri:
            for a in t:
                o=[x for x in t if x!=a]
                owner[(a,frozenset((pts[(a,o[0])],pts[(a,o[1])])))].append(t)
        sh=[(k,v) for k,v in owner.items() if len(v)>1 and P in k[1]]
        if sh: return L,P,tp,sh,pts,tri

L,P,tp,sh,pts,tri=find()
print("triple",tp,"P",P,"shared",len(sh))
A,seg=sh[0][0]
Q=[x for x in seg if x!=P][0]
t1,t2=sh[0][1]
D=[x for x in t1 if x!=A and x in t2][0]
B=[x for x in t1 if x!=A and x!=D][0]
C=[x for x in t2 if x!=A and x!=D][0]
print("A,B,C,D",A,B,C,D)
# rays
rays=[]
for i in (A,B,C):
    a,b,c=L[i]; d=(-b,a); base=math.atan2(float(d[1]),float(d[0]))
    rays.append((base%(2*math.pi),i,'+')); rays.append(((base+math.pi)%(2*math.pi),i,'-'))
rays.sort()
print("rays",[(round(r[0],3),r[1],r[2]) for r in rays])
def sector_of(pt):
    ang=math.atan2(float(pt[1]-P[1]),float(pt[0]-P[0]))%(2*math.pi)
    for k in range(6):
        a=rays[k][0]; b=rays[(k+1)%6][0] if k<5 else rays[0][0]+2*math.pi
        aa=ang if ang>=a else ang+2*math.pi
        if a<=aa<b: return k
    return None
def centroid(t):
    V=[pts[(t[0],t[1])],pts[(t[1],t[2])],pts[(t[0],t[2])]]
    return ((V[0][0]+V[1][0]+V[2][0])/3,(V[0][1]+V[1][1]+V[2][1])/3)
s1=sector_of(centroid(t1)); s2=sector_of(centroid(t2))
print("occupied sectors",s1,s2)
# for each B/C ray, adjacent sectors
for k,(ang,i,sgn) in enumerate(rays):
    if i in (B,C):
        adj=[(k-1)%6,k]
        print("ray",i,sgn,"sector",k,"adjacent",adj,"free?",[x not in (s1,s2) for x in adj])
