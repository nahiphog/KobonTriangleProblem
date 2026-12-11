import sys, math
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict
sys.path.insert(0, r"research/kobon16")
from stats_exact import inter, crosses
from r6_core_analyze import build, ts

T6, diags, V, P = build(ts)
L=T6+diags
n=9
# vertex points and multiplicities
vp=defaultdict(list)
for i,j in combinations(range(n),2):
    Q=inter(L[i],L[j])
    if Q is None: continue
    vp[Q].append((i,j))
mult={Q:len(set([x for p in ps for x in p])) for Q,ps in vp.items()}
# per-line sorted distinct vertices
lp=[]
for i in range(n):
    arr=sorted([(inter(L[i],j),j) for j in range(n) if j!=i and inter(L[i],j) is not None])
    uniq=[]
    for Q,j in arr:
        if not uniq or uniq[-1][0]!=Q: uniq.append((Q,[j]))
        else: uniq[-1][1].append(j)
    lp.append(uniq)
# triangles
tris=[]
for a,b,c in combinations(range(n),3):
    A=inter(L[a],L[b]); B=inter(L[a],L[c]); C=inter(L[b],L[c])
    if A is None or B is None or C is None: continue
    area=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
    if area==0: continue
    if any(crosses(L[l],A,B,C) for l in range(n) if l not in (a,b,c)): continue
    tris.append((a,b,c))
print("T",len(tris))
usage=defaultdict(list)
for t in tris:
    for a in t:
        o=[x for x in t if x!=a]
        Q1=inter(L[a],L[o[0]]); Q2=inter(L[a],L[o[1]])
        idx=[k for k,(Q,js) in enumerate(lp[a]) if Q==Q1 or Q==Q2]
        if len(idx)==2:
            usage[(a,min(idx))].append(t)
        else:
            print("BAD",t,a,Q1,Q2)
shared={k:v for k,v in usage.items() if len(v)>1}
print("shared count",len(shared),"sh",sum(len(v)-1 for v in shared.values()))
for (a,s),v in shared.items():
    Q1=lp[a][s][0]; Q2=lp[a][s+1][0]
    print("line",a,"seg",s,"endpoints mult",mult[Q1],mult[Q2],"usage",len(v),"owners",v)
# perfect lines
perfect=[]
for i in range(n):
    ok=all(len(usage[(i,s)])>0 for s in range(len(lp[i])-1))
    if ok: perfect.append(i)
print("perfect lines",perfect)
# single endpoints of perfect lines
sing=[]
for i in perfect:
    for Q,js in [lp[i][0],lp[i][-1]]:
        # is Q endpoint of other line j?
        others=[j for j in js if j!=i]
        for j in js:
            arrj=lp[j]
            if arrj[0][0]==Q or arrj[-1][0]==Q: pass
        # Q is endpoint of i; endpoint of j if Q is first or last on j
        is_end_j=any((lp[j][0][0]==Q or lp[j][-1][0]==Q) for j in js)
        if not is_end_j: sing.append((i,Q,js))
print("single endpoints of perfect lines",len(sing),sing)
