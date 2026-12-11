import sys, math
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from stats_exact import inter, crosses
from r6_core_analyze import build, ts

T6, diags, V, P = build(ts)
L = T6 + diags
n = 9
tris=[]
for a,b,c in combinations(range(n),3):
    A=inter(L[a],L[b]); B=inter(L[a],L[c]); C=inter(L[b],L[c])
    if A is None or B is None or C is None: continue
    area=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
    if area==0: continue
    if any(crosses(L[l],A,B,C) for l in range(n) if l not in (a,b,c)): continue
    tris.append((a,b,c))
print("T",len(tris))
sec=[]
for t in tris:
    vv=[inter(L[t[0]],L[t[1]]),inter(L[t[0]],L[t[2]]),inter(L[t[1]],L[t[2]])]
    if P in vv: sec.append(t)
print("sector triangles at P",len(sec),sec)
# segments and owners
lp=[[] for _ in range(n)]
for i,j in combinations(range(n),2):
    Q=inter(L[i],L[j])
    if Q is None: continue
    d=(-L[i][1],L[i][0])
    lp[i].append((Q[0]*d[0]+Q[1]*d[1],Q))
for i in range(n):
    dd={}
    for t,Q in lp[i]: dd[Q]=t
    lp[i]=sorted((t,Q) for Q,t in dd.items())
from collections import defaultdict
owner=defaultdict(list)
for t in tris:
    for x in range(3):
        a=t[x]; b=t[(x+1)%3]; c=t[(x+2)%3]
        Q1=inter(L[a],L[b]); Q2=inter(L[a],L[c])
        # find indices on line a
        ii=[q for q,(tt,Q) in enumerate(lp[a]) if Q==Q1 or Q==Q2]
        if len(ii)==2:
            owner[(a,min(ii))].append(t)
shared={k:v for k,v in owner.items() if len(v)>1}
print("number shared segments",len(shared),"sh",sum(len(v)-1 for v in shared.values()))
atP=0
for (i,s),v in shared.items():
    Q1=lp[i][s][1]; Q2=lp[i][s+1][1]
    if P in (Q1,Q2): atP+=1
print("shared segments with endpoint P",atP)
