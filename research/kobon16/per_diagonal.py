import sys, json, math
import numpy as np
from itertools import combinations
from collections import Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature

PAIRS=[(i,j) for i,j in combinations(range(6),2)]

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

def per_diag(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    L=build_lines(np.array(th[1:6])); sig=signature(L)
    pos=[{} for _ in range(9)]
    for i in range(9):
        for bi,blk in enumerate(sig[i]):
            for j in blk: pos[i][j]=bi
    cnt=Counter()
    for a,b,c in combinations(range(9),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        if sum(1 for x in (a,b,c) if x<6)==2:
            cnt[[x for x in (a,b,c) if x>=6][0]]+=1
    return cnt

cells=json.load(open(r"research/kobon16/interior32.json"))
seen=set(); rows=[]
for c in cells:
    key=tuple(c["cc"])
    if key in seen: continue
    seen.add(key)
    bits=[int(ch) for ch in c["bits"]]
    for _ in range(30000):
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        cnt=per_diag(g)
        row=(c["bits"],tuple(c["cc"]),dict(cnt))
        print(row,flush=True); rows.append(row); break
json.dump(rows,open(r"research/kobon16/per_diagonal.json","w"))
