import sys, json, math
import numpy as np
from itertools import combinations
from collections import Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, _inter

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(151)

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

def sides(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    L=build_lines(np.array(th[1:6]))
    if L is None: return None
    sg=signature(L)
    if sg is None: return None
    pos=[{} for _ in range(9)]
    for i in range(9):
        for bi,blk in enumerate(sg[i]):
            for j in blk: pos[i][j]=bi
    tri=set()
    for a,b,c in combinations(range(9),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        tri.add((a,b,c))
    P=_inter(L[6],L[7])
    out=[]
    for k in range(3):
        d=L[6+k]; a,b,c=d; dv=(-b,a)
        def t(Q): return Q[0]*dv[0]+Q[1]*dv[1]
        tP=t(P)
        cnt=Counter()
        for tr in tri:
            if 6+k not in tr or sum(1 for x in tr if x<6)!=2: continue
            tans=[x for x in tr if x<6]
            A=_inter(d,L[tans[0]]); B=_inter(d,L[tans[1]])
            tm=(t(A)+t(B))/2
            cnt[1 if tm>tP else -1]+=1
        out.append(dict(cnt))
    return out

cells=[c for c in json.load(open(r"research/kobon16/interior32.json")) if c["cc"][2]==6]
agg=Counter(); bad=[]
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    for _ in range(5):
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        r=sides(g)
        if r is None: continue
        for s in r:
            agg[(s.get(1,0),s.get(-1,0))]+=1
            if s.get(1,0)!=1 or s.get(-1,0)!=1:
                bad.append((c["bits"],s))
print("side-count distribution (pos,neg):",dict(agg))
print("violations",len(bad))
for b in bad[:8]: print("BAD",b)
