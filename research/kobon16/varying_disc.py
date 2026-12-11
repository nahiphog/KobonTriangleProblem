import sys, json, math, time
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, disc_all, KEYS

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(81)

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

def sig_of(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    try:
        L=build_lines(np.array(th[1:6]))
        if L is None: return None
        d=disc_all(L)
        vals=[d[k] for k in KEYS]
        if min(abs(v) for v in vals)<1e-9: return None
        return [1 if v>0 else -1 for v in vals]
    except Exception:
        return None

def det_type(t):
    return sum(1 for x in t if x<6)  # tangents in triple

def par_type(p):
    s=sum(1 for x in p if x<6)
    return {2:'side-side',1:'side-diag',0:'diag-diag'}[s]

cells=json.load(open(r"research/kobon16/interior32.json"))
agg_det=Counter(); agg_par=Counter(); rows=[]; t0=time.time()
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    sigs=[]
    tried=0
    while len(sigs)<60 and tried<200000:
        tried+=1
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        s=sig_of(g)
        if s is None: continue
        sigs.append(s)
    arr=np.array(sigs)
    vary=[j for j in range(len(KEYS)) if arr[:,j].min()!=arr[:,j].max()]
    dt=Counter(); pt=Counter(); names=[]
    for j in vary:
        k=KEYS[j]
        if k[0]=='det':
            dt[det_type(k[1])]+=1; names.append(('det',k[1],det_type(k[1])))
        else:
            pt[par_type(k[1])]+=1; names.append(('par',k[1],par_type(k[1])))
    agg_det.update(dt); agg_par.update(pt)
    rows.append((c["bits"],len(vary),dict(dt),dict(pt)))
    print(c["bits"],"varying",len(vary),"det types",dict(dt),"par types",dict(pt),flush=True)

print("\nDONE time",round(time.time()-t0,1))
print("aggregate det varying by tangent-count",dict(agg_det))
print("aggregate par varying by type",dict(agg_par))
json.dump(rows,open(r"research/kobon16/varying_disc.json","w"))
