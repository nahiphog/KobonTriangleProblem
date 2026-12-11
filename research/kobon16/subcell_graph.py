import sys, json, math, time
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict, deque
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, KEYS

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(111)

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
        return sig,class_counts(sg),g
    except Exception:
        return None

cells=json.load(open(r"research/kobon16/interior32.json"))
t0=time.time(); rows=[]
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    pts=[]
    while len(pts)<250:
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        r=full(g)
        if r: pts.append(r)
    sigs=[p[0] for p in pts]; gs=np.array([p[2] for p in pts]); ccs=[p[1] for p in pts]
    uniq=list(dict.fromkeys(sigs))
    idx={s:i for i,s in enumerate(uniq)}
    # neighbors: for each point, nearest point with a different signature
    adj=defaultdict(set)
    n=len(pts)
    for i in range(n):
        dm=1e9; best=None
        for j in range(n):
            if sigs[i]==sigs[j]: continue
            d=float(np.linalg.norm(gs[i]-gs[j]))
            if d<dm: dm=d; best=j
        if best is not None and dm<0.35:
            a,b=idx[sigs[i]],idx[sigs[best]]
            adj[a].add(b); adj[b].add(a)
    # connectivity over signature graph
    seen={0}; q=deque([0])
    while q:
        u=q.popleft()
        for v in adj[u]:
            if v not in seen: seen.add(v); q.append(v)
    counts=Counter(ccs)
    rows.append((c["bits"],len(uniq),len(seen),len(counts),counts))
    print(c["bits"],"subcells",len(uniq),"reached",len(seen),"counts",dict(counts),flush=True)

print("\nDONE time",round(time.time()-t0,1))
print("all connected",all(r[1]==r[2] for r in rows))
print("all constant",all(r[3]==1 for r in rows))
json.dump([[r[0],r[1],r[2],r[3],{str(k):v for k,v in r[4].items()}] for r in rows],open(r"research/kobon16/subcell_graph.json","w"))
