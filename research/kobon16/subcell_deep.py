import sys, json, math, time
import numpy as np
from itertools import combinations
from collections import Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, KEYS

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(131)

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
prev={r[0]:r[1] for r in json.load(open(r"research/kobon16/subcell_graph.json"))}
t0=time.time(); rows=[]
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    sigs=set(); cc=Counter(); valid=0
    while valid<1000:
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        r=full(g)
        if r is None: continue
        valid+=1; sigs.add(r[0]); cc[r[1]]+=1
    rows.append((c["bits"],len(sigs),prev.get(c["bits"]),len(cc)))
    print(c["bits"],"cells",len(sigs),"prev",prev.get(c["bits"]),"counts",dict(cc),flush=True)

print("\nDONE time",round(time.time()-t0,1))
print("all counts constant",all(r[3]==1 for r in rows))
print("plateau (same as 250-run)",all(r[1]==r[2] for r in rows))
json.dump(rows,open(r"research/kobon16/subcell_deep.json","w"))
