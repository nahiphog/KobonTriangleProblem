import sys, math, random
import numpy as np
from itertools import combinations
from collections import defaultdict, Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, one_disc, MARGIN

SIDE=[(i,j) for i,j in combinations(range(6),2)]

def class_counts(sig):
    pos=[{} for _ in range(9)]
    for i in range(9):
        for bi,blk in enumerate(sig[i]):
            for j in blk: pos[i][j]=bi
    cnt=Counter()
    for a,b,c in combinations(range(9),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        s=sum(1 for x in (a,b,c) if x<6)
        cnt[(s,3-s)]+=1
    return (cnt[(3,0)],cnt[(2,1)],cnt[(1,2)])

def pattern_from_gaps(g):
    th=[0.0]
    for x in g: th.append(th[-1]+x)
    bits=[]
    for i,j in SIDE:
        arc=sum(g[i:j])
        bits.append(1 if arc<math.pi else 0)
    return tuple(bits), th[:6]

random.seed(2028)
seen={}
N=300000
for _ in range(N):
    e=[random.expovariate(1.0) for _ in range(6)]
    s=sum(e); g=[2*math.pi*x/s for x in e]
    pat,th=pattern_from_gaps(g)
    if pat in seen: continue
    x=np.array(th[1:])
    L=build_lines(x)
    if L is None: continue
    sig=signature(L)
    if sig is None: continue
    d=disc_all(L)
    if min(abs(v) for v in d.values())<=MARGIN: continue
    cc=class_counts(sig)
    seen[pat]=(cc,g,th)
print("distinct gap patterns",len(seen))
for pat,(cc,g,th) in sorted(seen.items(), key=lambda kv:(kv[1][0][0]+kv[1][0][1]), reverse=True):
    print("sum",cc[0]+cc[1],cc,"ones",sum(pat),"gaps",[round(x,3) for x in g])
