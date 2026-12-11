import sys
from fractions import Fraction as F
from itertools import combinations

L0=[(0,13478,-9805),(1,2,-27),(20217,13478,152180),(47173,13478,40866),
    (17,-2,277),(26956,-13478,153053),(13478,-13478,117795),(1,-2,-11)]
L=[tuple(F(x) for x in t) for t in L0]

def det3(i,j,k):
    a=L[i]; b=L[j]; c=L[k]
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))

def inter(i,j):
    a,b=L[i],L[j]
    d=a[0]*b[1]-a[1]*b[0]
    if d==0: return None
    x=(a[1]*b[2]-a[2]*b[1])/d
    y=(a[2]*b[0]-a[0]*b[2])/d
    return (x,y)

def count(Lx):
    global L
    save=L; L=Lx
    m=len(L)
    pts={}
    for i,j in combinations(range(m),2):
        P=inter(i,j)
        if P is None: return None
        pts[(i,j)]=P; pts[(j,i)]=P
    orders=[]
    for i in range(m):
        arr=[(pts[(i,j)],j) for j in range(m) if j!=i]
        arr.sort(key=lambda t:(t[0][0],t[0][1]))
        blocks=[]
        for p,j in arr:
            if blocks and blocks[-1][0]==p: blocks[-1][1].append(j)
            else: blocks.append([p,[j]])
        orders.append(blocks)
    pos=[{} for _ in range(m)]
    for i in range(m):
        for bi,blk in enumerate(orders[i]):
            for j in blk[1]: pos[i][j]=bi
    tri=[]
    for a,b,c in combinations(range(m),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        tri.append((a,b,c))
    L=save
    return tri

tri=count(L)
print("original triangles",len(tri))
tps=[t for t in combinations(range(8),3) if det3(*t)==0]
print("triple points",tps)
for tp in tps[:2]:
    for idx in tp:
        Lp=list(L); a,b,c=Lp[idx]; Lp[idx]=(a,b,c+F(1,1000000))
        t2=count(Lp)
        print("perturb line",idx,"of",tp,"-> T",None if t2 is None else len(t2))
