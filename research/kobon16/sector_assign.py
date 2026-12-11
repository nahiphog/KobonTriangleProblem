import sys, json, math
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(51)

def sector_set(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    try:
        L=build_lines(np.array(th[1:6]))
        if L is None: return None
        sig=signature(L)
        if sig is None: return None
        pos=[{} for _ in range(9)]
        for i in range(9):
            for bi,blk in enumerate(sig[i]):
                for j in blk: pos[i][j]=bi
        out=[]
        for a,b,c in combinations(range(9),3):
            if sum(1 for x in (a,b,c) if x>=6)!=2: continue
            if abs(pos[a][b]-pos[a][c])!=1: continue
            if abs(pos[b][a]-pos[b][c])!=1: continue
            if abs(pos[c][a]-pos[c][b])!=1: continue
            out.append((a,b,c))
        return frozenset(out)
    except Exception:
        return None

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

cells=json.load(open(r"research/kobon16/interior32.json"))
groups=defaultdict(list)
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    got=None
    for _ in range(20000):
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        s=sector_set(g)
        if s is None: continue
        got=s; break
    key=tuple(sorted(got)) if got else None
    groups[key].append((c["bits"],tuple(c["cc"])))
    print(c["bits"],c["cc"],"sectors",sorted(got) if got else None,flush=True)

print("\nGROUPS",len(groups))
for k,v in groups.items():
    ccs=set(x[1] for x in v)
    print("assignment",k,"patterns",len(v),"counts",ccs, [x[0] for x in v])
json.dump([[list(k) if k else None,[[b,list(c)] for b,c in v]] for k,v in groups.items()],open(r"research/kobon16/sector_assign.json","w"))
