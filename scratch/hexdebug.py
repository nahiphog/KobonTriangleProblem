from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict
import random, math
random.seed(11)
def rat_pt(t):
    t=F(t); return ((1-t*t)/(1+t*t), 2*t/(1+t*t))
def angle_key(p): return math.atan2(float(p[1]),float(p[0]))
def tangent(p): return (p[0],p[1],F(-1))
def through(P,Q):
    x1,y1=P; x2,y2=Q; a=y1-y2; b=x2-x1; c=x1*y2-x2*y1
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
    return tri,tps,per,pos,pts

ts=list(range(-15,16)); ts=[t for t in ts if t!=0]
for attempt in range(100):
    samp=random.sample(ts,6)
    ptsort=sorted([rat_pt(t) for t in samp], key=angle_key)
    L=[tangent(p) for p in ptsort]
    V=[inter(L,i,(i+1)%6) for i in range(6)]
    if any(v is None for v in V): continue
    D=[through(V[i],V[(i+3)%6]) for i in range(3)]
    res=analyze(L+D)
    if res is None: continue
    tri,tps,per,pos,pts=res
    if len(tps)!=7: continue
    P=inter(D,0,1)
    print("samp",samp,"V",V,"P",P)
    print("triangles",tri)
    for i in range(6):
        b=(i+1)%6
        d1=6+(i%3); d2=6+((i+1)%3)
        t=tuple(sorted((b,d1,d2)))
        print("sector i",i,"candidate",t,"in tri",t in tri)
    break
