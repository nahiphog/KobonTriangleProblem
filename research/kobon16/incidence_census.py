import random, math
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict

random.seed(707)

def randline():
    while True:
        a=random.uniform(-1,1); b=random.uniform(-1,1); c=random.uniform(-1,1)
        if abs(a)+abs(b)>1e-3: return [a,b,c]

def inter(L,i,j):
    a,b=L[i],L[j]; d=a[0]*b[1]-a[1]*b[0]
    if abs(d)<1e-9: return None
    return ((a[1]*b[2]-a[2]*b[1])/d,(a[2]*b[0]-a[0]*b[2])/d)

def through(P,ang):
    u,v=math.cos(ang),math.sin(ang)
    return [v,-u,-(v*P[0]-u*P[1])]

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
    if len(tps)<2: return None
    per={i:sorted([(round(pts[(i,j)][0],6),round(pts[(i,j)][1],6),j) for j in range(m) if j!=i]) for i in range(m)}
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
            s1=(round(pts[(a,o[0])][0],6),round(pts[(a,o[0])][1],6))
            s2=(round(pts[(a,o[1])][0],6),round(pts[(a,o[1])][1],6))
            owner[(a,frozenset((s1,s2)))]+=1
    shared=[(k,v) for k,v in owner.items() if v>1]
    out=[]
    for tp in tps[:2]:
        A,B,C=tp
        P=pts[(A,B)]
        lines_shared=set(); cnt=0
        for (i,s),v in shared:
            if i in (A,B,C):
                if any(abs(p[0]-P[0])<1e-6 and abs(p[1]-P[1])<1e-6 for p in s):
                    lines_shared.add(i); cnt+=1
        r=sum(1 for t in tri if sum(1 for x in t if x in (A,B,C))>=2)
        out.append((tp,r,cnt,frozenset(lines_shared)))
    return out

stats=Counter(); total_sh=Counter(); splits=Counter(); samples=0
for _ in range(800):
    L=[randline() for _ in range(10)]
    P1=inter(L,0,1)
    if P1 is None: continue
    L.append(through(P1,random.uniform(0,6.28)))
    P2=inter(L,2,3)
    if P2 is None: continue
    L.append(through(P2,random.uniform(0,6.28)))
    L += [randline() for _ in range(4)]
    r=analyze(L)
    if r is None: continue
    if len(r)!=2: continue
    samples+=1
    (tp1,r1,c1,s1),(tp2,r2,c2,s2)=r
    sh=c1+c2
    total_sh[sh]+=1
    splits[(c1,c2)]+=1
    set1=set(tp1); set2=set(tp2)
    shared_line=len(set1&set2)
    stats[(sh,shared_line,c1,c2,r1,r2)]+=1
print("samples",samples)
print("total sh",dict(total_sh))
print("splits",dict(splits))
print("top patterns (sh,shared_line,c1,c2,r1,r2):")
for k,v in sorted(stats.items(), key=lambda kv:-kv[1])[:20]: print(k,v)
