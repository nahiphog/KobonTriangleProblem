from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict

L0=[(0,13478,-9805),(1,2,-27),(20217,13478,152180),(47173,13478,40866),
    (17,-2,277),(26956,-13478,153053),(13478,-13478,117795),(1,-2,-11)]
L=[tuple(F(x) for x in t) for t in L0]
m=8

def inter(i,j):
    a,b=L[i],L[j]; d=a[0]*b[1]-a[1]*b[0]
    if d==0: return None
    return ((a[1]*b[2]-a[2]*b[1])/d,(a[2]*b[0]-a[0]*b[2])/d)
pts={}
for i,j in combinations(range(m),2):
    P=inter(i,j); pts[(i,j)]=P; pts[(j,i)]=P
per={i:sorted([(pts[(i,j)],j) for j in range(m) if j!=i]) for i in range(m)}
pos=[{} for _ in range(m)]
for i in range(m):
    blk=-1; last=None
    for P,j in per[i]:
        if P!=last: blk+=1; last=P
        pos[i][j]=blk
tri=[]
for a,b,c in combinations(range(m),3):
    if abs(pos[a][b]-pos[a][c])!=1: continue
    if abs(pos[b][a]-pos[b][c])!=1: continue
    if abs(pos[c][a]-pos[c][b])!=1: continue
    tri.append((a,b,c))
# triangles using line 4
print("triangles using line 4:")
for t in tri:
    if 4 in t:
        other=[x for x in t if x!=4]
        P=pts[(4,other[0])]; Q=pts[(4,other[1])]
        # side of line 4: evaluate line 4 at third vertex (intersection other0,other1)
        V=pts[(other[0],other[1])]
        a,b,c=L[4]
        s=a*V[0]+b*V[1]+c
        print("  ",t,"P,Q",P,Q,"third",V,"side sign",s)
print("line 4 order:", [(str(P),j) for P,j in per[4]])
