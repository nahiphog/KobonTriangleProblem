from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict

# n=8 Lean certificate lines
L0=[(0,13478,-9805),(1,2,-27),(20217,13478,152180),(47173,13478,40866),
    (17,-2,277),(26956,-13478,153053),(13478,-13478,117795),(1,-2,-11)]
L=[tuple(F(x) for x in t) for t in L0]
TRI=[(0,1,7),(0,2,4),(0,2,5),(0,3,5),(0,3,7),(0,4,6),(0,5,6),(1,2,4),(1,3,4),(1,3,5),(1,5,6),(2,3,7),(2,5,7),(4,5,7),(4,6,7)]
m=len(L)

def inter(i,j):
    a,b=L[i],L[j]
    d=a[0]*b[1]-a[1]*b[0]
    if d==0: return None
    return ((a[1]*b[2]-a[2]*b[1])/d,(a[2]*b[0]-a[0]*b[2])/d)

pts={}
for i,j in combinations(range(m),2):
    P=inter(i,j)
    if P: pts[(i,j)]=P; pts[(j,i)]=P
# distinct points per line
per=defaultdict(list)
for (i,j),P in pts.items(): per[i].append((P,j))
for i in per: per[i].sort()
segments=set()
for i in range(m):
    arr=per[i]
    uniq=[]
    for P,j in arr:
        if not uniq or uniq[-1][0]!=P: uniq.append((P,[j]))
        else: uniq[-1][1].append(j)
    for k in range(len(uniq)-1):
        segments.add((i,frozenset((uniq[k][0],uniq[k+1][0]))))
print("total segments",len(segments))
# used segments per triangle
used=set()
for tri in TRI:
    for a in tri:
        others=[x for x in tri if x!=a]
        P=pts[(a,others[0])]; Q=pts[(a,others[1])]
        used.add((a,frozenset((P,Q))))
print("triangles",len(TRI),"used segments",len(used),"3T",3*len(TRI))
print("missing",len(segments)-len(used))
# imperfect lines
byline=defaultdict(int)
for (i,s) in segments:
    if (i,s) not in used: byline[i]+=1
print("imperfect lines",dict(byline),"count",len(byline))
# triple points
tp=[t for t in combinations(range(m),3) if abs(
    (L[t[0]][0]*(L[t[1]][1]*L[t[2]][2]-L[t[1]][2]*L[t[2]][1])
     -L[t[0]][1]*(L[t[1]][0]*L[t[2]][2]-L[t[1]][2]*L[t[2]][0])
     +L[t[0]][2]*(L[t[1]][0]*L[t[2]][1]-L[t[1]][1]*L[t[2]][0])))==0]
print("triple points",tp)
