from fractions import Fraction as F
from itertools import combinations
from collections import Counter, defaultdict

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
tps=[]
for a,b,c in combinations(range(m),3):
    if pts[(a,b)]==pts[(a,c)]: tps.append((a,b,c))
print("triple points",tps)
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
segs=set()
for i in range(m):
    uniq=[]
    for P,j in per[i]:
        if not uniq or uniq[-1]!=P: uniq.append(P)
    for k in range(len(uniq)-1): segs.add((i,frozenset((uniq[k],uniq[k+1]))))
owner=defaultdict(int)
for t in tri:
    for a in t:
        o=[x for x in t if x!=a]
        owner[(a,frozenset((pts[(a,o[0])],pts[(a,o[1])])))]+=1
st={s:("missing" if owner.get(s,0)==0 else ("used" if owner.get(s,0)==1 else "shared")) for s in segs}
miss_by=Counter()
for (i,s),v in st.items():
    if v=="missing": miss_by[i]+=1
print("T",len(tri),"S",len(segs),"missing",sum(miss_by.values()),"imperfect",dict(miss_by))
perfect=[i for i in range(m) if miss_by[i]==0]
print("perfect lines",perfect)
tplines=set()
for tp in tps: tplines|=set(tp)
print("lines through TPs",sorted(tplines),"avoiding",[i for i in perfect if i not in tplines])
# count single endpoints of perfect lines avoiding TPs vs all perfect
def single(i):
    out=[]
    for v in (per[i][0][0], per[i][-1][0]):
        j=[x for x in range(m) if x!=i and pts[(i,x)]==v][0]
        if v not in (per[j][0][0], per[j][-1][0]):
            out.append((j,v))
    return out
for i in perfect:
    print("line",i,"single endpoints",single(i),"avoids TPs",i not in tplines)
