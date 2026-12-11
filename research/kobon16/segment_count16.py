from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict

L=[(1,6,24),(2,5,-7),(6,10,-5),(3,3,-31),(3,2,-13),(14,6,-83),(33,6,23),
   (145,-6,-541),(88,-20,-185),(6,-3,-56),(15,-12,-62),(25,-30,-168),
   (3,-6,20),(1,-4,-3),(5,-30,48),(114,-114,3811)]
L=[tuple(F(x) for x in t) for t in L]
m=16

def inter(i,j):
    a,b=L[i],L[j]
    d=a[0]*b[1]-a[1]*b[0]
    if d==0: return None
    return ((a[1]*b[2]-a[2]*b[1])/d,(a[2]*b[0]-a[0]*b[2])/d)

pts={}
for i,j in combinations(range(m),2):
    P=inter(i,j)
    if P: pts[(i,j)]=P; pts[(j,i)]=P
print("intersecting pairs",len(pts)//2,"of",m*(m-1)//2)

# order along each line
per={}
for i in range(m):
    arr=[(pts[(i,j)],j) for j in range(m) if j!=i and (i,j) in pts]
    arr.sort(key=lambda t:(t[0][0],t[0][1]))
    per[i]=arr

# triple points
tp=[]
for a,b,c in combinations(range(m),3):
    if (a,b) in pts and (a,c) in pts:
        if pts[(a,b)]==pts[(a,c)]: tp.append((a,b,c))
print("triple points",len(tp),tp[:10])

# blocks and triangles
pos=[{} for _ in range(m)]
for i in range(m):
    arr=per[i]; blk=0
    for k in range(len(arr)):
        if k>0 and arr[k][0]!=arr[k-1][0]: blk+=1
        pos[i][arr[k][1]]=blk

tri=[]
for a,b,c in combinations(range(m),3):
    if b not in pos[a] or c not in pos[a]: continue
    if abs(pos[a][b]-pos[a][c])!=1: continue
    if abs(pos[b][a]-pos[b][c])!=1: continue
    if abs(pos[c][a]-pos[c][b])!=1: continue
    tri.append((a,b,c))
print("T",len(tri))

# segments
segments=set()
for i in range(m):
    arr=per[i]; uniq=[]
    for P,j in arr:
        if not uniq or uniq[-1][0]!=P: uniq.append((P,[j]))
        else: uniq[-1][1].append(j)
    for k in range(len(uniq)-1):
        segments.add((i,frozenset((uniq[k][0],uniq[k+1][0]))))
print("segments",len(segments))

used=set()
for t in tri:
    for a in t:
        o=[x for x in t if x!=a]
        used.add((a,frozenset((pts[(a,o[0])],pts[(a,o[1])]))))
print("used distinct",len(used),"3T",3*len(tri),"missing",len(segments)-len(used))

# imperfect lines, endpoints
byl=defaultdict(int)
for (i,s) in segments:
    if (i,s) not in used: byl[i]+=1
print("imperfect",len(byl),dict(byl))
# single endpoints of perfect lines
single=0; perfect=0
for i in range(m):
    if byl[i]>0: continue
    perfect+=1
    arr=per[i]
    if not arr: continue
    extr={arr[0][1],arr[-1][1]}
    for j in extr:
        # vertex at arr extreme; is it extreme on line j too?
        arrj=per[j]
        if arrj and (arrj[0][1]==i or arrj[-1][1]==i):
            pass
    # count single: extreme on i but not extreme on j
    for j in extr:
        arrj=per[j]
        if not arrj: continue
        if not (arrj[0][1]==i or arrj[-1][1]==i): single+=1
print("perfect lines",perfect,"single endpoints of perfect lines",single)
