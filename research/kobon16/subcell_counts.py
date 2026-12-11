import sys, json, math, time
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, KEYS

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(101)

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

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

def full(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    try:
        L=build_lines(np.array(th[1:6]))
        if L is None: return None
        d=disc_all(L)
        vals=[d[k] for k in KEYS]
        if min(abs(v) for v in vals)<1e-9: return None
        sig=tuple(1 if v>0 else -1 for v in vals)
        sg=signature(L)
        if sg is None: return None
        return sig,class_counts(sg)
    except Exception:
        return None

cells=json.load(open(r"research/kobon16/interior32.json"))
t0=time.time(); bad=[]; rows=[]
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    groups=defaultdict(Counter); valid=0
    while valid<200:
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        r=full(g)
        if r is None: continue
        valid+=1; groups[r[0]][r[1]]+=1
    mixed={k:v for k,v in groups.items() if len(v)>1}
    vals=set()
    for v in groups.values(): vals.update(v.keys())
    rows.append((c["bits"],len(groups),len(mixed),len(vals)))
    if mixed or len(vals)>1: bad.append((c["bits"],len(groups),mixed,vals))
    print(c["bits"],"subcells",len(groups),"mixed",len(mixed),"distinct counts",vals,flush=True)

print("\nDONE time",round(time.time()-t0,1))
print("patterns with mixed subcell counts",len(bad))
for b in bad: print("BAD",b[0],"subcells",b[1],"mixed",b[2],"values",b[3])
json.dump(rows,open(r"research/kobon16/subcell_counts.json","w"))
