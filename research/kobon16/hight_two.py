import random, math
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict

random.seed(606); np.random.seed(606)
m=16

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

def count_T(L):
    pts={}
    for i,j in combinations(range(m),2):
        P=inter(L,i,j)
        if P is None: return -1
        pts[(i,j)]=P; pts[(j,i)]=P
    per={i:sorted([(pts[(i,j)][0],pts[(i,j)][1],j) for j in range(m) if j!=i]) for i in range(m)}
    pos=[{} for _ in range(m)]
    for i in range(m):
        blk=-1; last=None
        for x,y,j in per[i]:
            k=(round(x,7),round(y,7))
            if k!=last: blk+=1; last=k
            pos[i][j]=blk
    T=0
    for a,b,c in combinations(range(m),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        T+=1
    return T

def build():
    L=[randline() for _ in range(10)]
    P1=inter(L,0,1)
    if P1 is None: return None
    L.append(through(P1,random.uniform(0,6.28)))
    P2=inter(L,2,3)
    if P2 is None: return None
    L.append(through(P2,random.uniform(0,6.28)))
    L += [randline() for _ in range(4)]
    return L

best_T=-1; best=None
for restart in range(40):
    L=build()
    if L is None: continue
    T=count_T(L)
    if T<0: continue
    for step in range(250):
        k=random.randrange(m)
        L2=[x[:] for x in L]
        if k==10:
            P1=inter(L,0,1)
            if P1 is None: break
            L2[10]=through(P1,random.uniform(0,6.28))
        elif k==11:
            P2=inter(L,2,3)
            if P2 is None: break
            L2[11]=through(P2,random.uniform(0,6.28))
        else:
            L2[k]=[L[k][0]+random.gauss(0,0.05),L[k][1]+random.gauss(0,0.05),L[k][2]+random.gauss(0,0.05)]
        T2=count_T(L2)
        if T2>=T:
            L=L2; T=T2
    if T>best_T:
        best_T=T; best=[x[:] for x in L]
    print("restart",restart,"T",T,"best",best_T,flush=True)
print("BEST T",best_T)
