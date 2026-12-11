import sys, json, math, random, time
import numpy as np
from itertools import combinations
from collections import Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, KEYS

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
random.seed(7); np.random.seed(7)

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

def signs_ok(g,bits,tol=1e-7):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1:
            if arc > 0.5-tol: return False
        else:
            if arc < 0.5+tol: return False
    return True

def eval_point(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    try:
        L=build_lines(np.array(th[1:6]))
        if L is None: return None
        d=disc_all(L)
        m=min(abs(v) for v in d.values())
        sg=signature(L)
        if sg is None: return None
        return m,sg
    except Exception:
        return None

cells=json.load(open(r"research/kobon16/lp_patterns.json"))
out=[]; t0=time.time()
for ci,c in enumerate(cells):
    bits=[int(ch) for ch in c["bits"]]
    seed=np.array(c["g"],dtype=float)
    best=None
    for sigma in (0.01,0.003,0.001,0.0003,0.0001):
        for _ in range(300):
            g=seed+np.random.normal(0,sigma,6)
            g=np.clip(g,1e-9,None)
            g=g/g.sum()
            if not signs_ok(g,bits): continue
            r=eval_point(g)
            if r is None: continue
            m,sg=r
            if best is None or m>best[0]:
                best=(m,g.copy(),class_counts(sg))
        if best is not None and best[0]>1e-4: break
    if best is None:
        print("FAILED",c["bits"],flush=True); continue
    out.append({"bits":c["bits"],"g":[float(x) for x in best[1]],"margin":float(best[0]),"cc":best[2]})
    print(ci,c["bits"],"margin",round(best[0],6),"cc",best[2],flush=True)

print("DONE",len(out),"time",round(time.time()-t0,1))
print("cc dist",Counter(tuple(o["cc"]) for o in out))
json.dump(out,open(r"research/kobon16/interior32.json","w"))
