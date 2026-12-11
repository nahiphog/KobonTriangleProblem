from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict
# 4-line example: L:y=0, M:x=0, B:x-y+1=0? B through (-1,0),(0,1): y=x+1 -> x-y+1=0
L=[(0,1,0),(1,0,0),(1,-1,1),(1,1,-1)]
L=[tuple(F(x) for x in t) for t in L]
m=4
def inter(i,j):
    a,b=L[i],L[j]; d=a[0]*b[1]-a[1]*b[0]
    if d==0: return None
    return ((a[1]*b[2]-a[2]*b[1])/d,(a[2]*b[0]-a[0]*b[2])/d)
pts={}
for i,j in combinations(range(m),2):
    P=inter(i,j)
    if P: pts[(i,j)]=P; pts[(j,i)]=P
per={}
for i in range(m):
    per[i]=sorted([(pts[(i,j)],j) for j in range(m) if j!=i])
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
print("triangles",tri,"T",len(tri))
segs=set()
for i in range(m):
    uniq=[]
    for P,j in per[i]:
        if not uniq or uniq[-1]!=P: uniq.append(P)
    for k in range(len(uniq)-1): segs.add((i,frozenset((uniq[k],uniq[k+1]))))
used=set()
for t in tri:
    for a in t:
        o=[x for x in t if x!=a]
        used.add((a,frozenset((pts[(a,o[0])],pts[(a,o[1])]))))
print("segments",len(segs),"used",len(used),"3T",3*len(tri),"sh",3*len(tri)-len(used),"missing",len(segs)-len(used))
byl=defaultdict(int)
for (i,s) in segs:
    if (i,s) not in used: byl[i]+=1
print("imperfect",dict(byl))
for i in range(m):
    arr=per[i]; extr=[arr[0][1],arr[-1][1]]
    print("line",i,"vertices",[j for _,j in arr],"extremes",extr,"perfect",byl[i]==0)
    for j in extr:
        arrj=per[j]
        extj=[arrj[0][1],arrj[-1][1]]
        print("   endpoint with line",j,"is endpoint of j?",i in extj)
print("triple points",[(a,b,c) for a,b,c in combinations(range(m),3) if pts[(a,b)]==pts[(a,c)]])
