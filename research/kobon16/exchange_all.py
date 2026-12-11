import sys, json, math, time
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, KEYS

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(141)

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

def data(g):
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
        p21=frozenset(t for t in tri if sum(1 for x in t if x<6)==2)
        return sig,p21
    except Exception:
        return None

cells=json.load(open(r"research/kobon16/interior32.json"))
t0=time.time(); allbad=[]; stat=Counter()
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    table={}; valid=0
    while valid<400:
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        r=data(g)
        if r is None: continue
        valid+=1
        if r[0] not in table: table[r[0]]=r[1]
    sigs=list(table)
    seen=set(); moves=0; bad=0
    for s in sigs:
        for j in range(len(s)):
            t=list(s); t[j]=-t[j]; t=tuple(t)
            if t in table and (t,s) not in seen and (s,t) not in seen:
                seen.add((t,s)); moves+=1
                A=table[s]; B=table[t]
                if len(A)!=len(B) or len(A^B)!=2:
                    bad+=1
                    if len(allbad)<10: allbad.append((c["bits"],j,KEYS[j],sorted(A-B),sorted(B-A),len(A),len(B)))
    stat[(moves,bad)]+=1
    print(c["bits"],"cells",len(sigs),"moves",moves,"bad",bad,flush=True)

print("\nDONE time",round(time.time()-t0,1))
print("distribution (moves,bad):",dict(stat))
for b in allbad: print("BAD",b)
json.dump([[c["bits"],len(table)] for c in cells],open(r"research/kobon16/exchange_all.json","w"))
