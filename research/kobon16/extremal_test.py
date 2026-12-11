import sys, json, math
import numpy as np
from itertools import combinations
from collections import Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(91)

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

def analyze(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    L=build_lines(np.array(th[1:6]))
    if L is None: return None
    sig=signature(L)
    if sig is None: return None
    pos=[{} for _ in range(9)]
    for i in range(9):
        for bi,blk in enumerate(sig[i]):
            for j in blk: pos[i][j]=bi
    tri=[]
    for a,b,c in combinations(range(9),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        tri.append((a,b,c))
    out=[]
    for k in range(3):
        blocks=sig[6+k]
        tb=[]; tpos={}
        for blk in blocks:
            tans=[x for x in blk if x<6]
            if tans:
                for x in tans: tpos[x]=len(tb)
                tb.append(tans)
        n=len(tb)
        first=last=0; noext=0
        for tr in tri:
            if 6+k not in tr: continue
            tans=[x for x in tr if x<6]
            if len(tans)!=2: continue
            ps=[tpos[x] for x in tans]
            ext=[p for p in ps if p==0 or p==n-1]
            if not ext: noext+=1
            else:
                if 0 in ext: first+=1
                if n-1 in ext: last+=1
        out.append((n,first,last,noext))
    return out

cells=[c for c in json.load(open(r"research/kobon16/interior32.json")) if c["cc"][2]==6]
print("r=6 patterns",len(cells))
viol=Counter(); rows=[]
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    res=None
    for _ in range(40000):
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        r=analyze(g)
        if r is None: continue
        res=r; break
    if res is None: print(bits,"FAIL"); continue
    bad=[x for x in res if x[1]!=1 or x[2]!=1 or x[3]!=0]
    if bad: viol[c["bits"]]=bad
    print(c["bits"],c["cc"],"diagonals(n,first,last,noext)",res,flush=True)
print("\nviolations",len(viol))
for b,v in viol.items(): print("BAD",b,v)
json.dump(rows,open(r"research/kobon16/extremal_test.json","w"))
