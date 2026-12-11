import sys, json, math, random, time
import numpy as np
from itertools import combinations
from collections import Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(11)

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

def count_at(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    try:
        L=build_lines(np.array(th[1:6]))
        if L is None: return None
        sg=signature(L)
        if sg is None: return None
        return class_counts(sg)
    except Exception:
        return None

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

cells=json.load(open(r"research/kobon16/interior32.json"))
bad=[]; rows=[]; t0=time.time()
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    counts=Counter(); tried=0; valid=0
    while valid<40 and tried<40000:
        tried+=1
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        cc=count_at(g)
        if cc is None: continue
        valid+=1; counts[cc]+=1
    rows.append((c["bits"],valid,{str(k):v for k,v in counts.items()}))
    if len(counts)>1: bad.append((c["bits"],dict(counts)))
    print(c["bits"],"valid",valid,"counts",dict(counts),flush=True)

print("DONE patterns",len(rows),"varying",len(bad),"time",round(time.time()-t0,1))
for b in bad: print("VARY",b)
json.dump(rows,open(r"research/kobon16/constancy32.json","w"))
