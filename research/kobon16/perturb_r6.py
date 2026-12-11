import json
from fractions import Fraction as F
from itertools import combinations

d=json.load(open(r"research/kobon16/r6_exact_best8.json"))
L=[tuple(F(x) for x in t) for t in d["lines"]]
m=len(L)

def det3(i,j,k):
    a,b,c=L[i],L[j],L[k]
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))

def inter(i,j):
    a,b=L[i],L[j]
    dd=a[0]*b[1]-a[1]*b[0]
    if dd==0: return None
    return ((a[1]*b[2]-a[2]*b[1])/dd,(a[2]*b[0]-a[0]*b[2])/dd)

def count():
    pts={}
    for i,j in combinations(range(m),2):
        P=inter(i,j)
        if P is None: continue
        pts[(i,j)]=P; pts[(j,i)]=P
    orders=[]
    for i in range(m):
        arr=[(pts[(i,j)],j) for j in range(m) if j!=i and (i,j) in pts]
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
        if (a,b) not in pts or (a,c) not in pts or (b,c) not in pts: continue
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        tri.append((a,b,c))
    return tri

tri=count()
print("T",len(tri))
tps=[t for t in combinations(range(m),3) if det3(*t)==0]
print("triple points",tps)
for idx in [6,7,8]:
    save=L[idx]; a,b,c=L[idx]
    L[idx]=(a,b,c+F(1,10**6))
    t2=count()
    L[idx]=save
    print("perturb line",idx,"-> T",None if t2 is None else len(t2))
