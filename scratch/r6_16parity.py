import json, sys
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict
sys.path.insert(0, r"research/kobon16")
from stats_exact import inter, crosses, stats_exact
d=json.load(open(r"research/kobon16/r6_exact_best8.json"))
L=[tuple(F(x) for x in t) for t in d["lines"]]
n=len(L)
vp=defaultdict(set)
for i,j in combinations(range(n),2):
    Q=inter(L[i],L[j])
    if Q is None: continue
    vp[Q].add(i); vp[Q].add(j)
mult={Q:len(s) for Q,s in vp.items()}
lp=[]
for i in range(n):
    pts=sorted([(Q,j) for Q,s in vp.items() if i in s for j in s if j!=i])
    uniq=[]
    for Q,j in pts:
        if not uniq or uniq[-1][0]!=Q: uniq.append((Q,[j]))
        else: uniq[-1][1].append(j)
    lp.append(uniq)
tris=[]
for a,b,c in combinations(range(n),3):
    A=inter(L[a],L[b]); B=inter(L[a],L[c]); C=inter(L[b],L[c])
    if A is None or B is None or C is None: continue
    area=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
    if area==0: continue
    if any(crosses(L[l],A,B,C) for l in range(n) if l not in (a,b,c)): continue
    tris.append((a,b,c))
usage=defaultdict(list)
for t in tris:
    for a in t:
        o=[x for x in t if x!=a]
        Q1=inter(L[a],L[o[0]]); Q2=inter(L[a],L[o[1]])
        idx=[k for k,(Q,js) in enumerate(lp[a]) if Q==Q1 or Q==Q2]
        if len(idx)==2: usage[(a,min(idx))].append(t)
perfect=[]
for i in range(n):
    if all(len(usage[(i,s)])>0 for s in range(len(lp[i])-1)): perfect.append(i)
print("perfect lines",len(perfect),perfect)
sing=[]
for i in perfect:
    for Q,js in [lp[i][0],lp[i][-1]]:
        is_end_j=any((lp[j][0][0]==Q or lp[j][-1][0]==Q) for j in js)
        if not is_end_j: sing.append((i,Q,js))
print("single endpoints of perfect lines",len(sing))
for x in sing: print("  ",x)
