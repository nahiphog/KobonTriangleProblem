import sys, json, math
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(61)

def tri_set(sig):
    pos=[{} for _ in range(9)]
    for i in range(9):
        for bi,blk in enumerate(sig[i]):
            for j in blk: pos[i][j]=bi
    tri=set()
    for a,b,c in combinations(range(9),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        tri.add((a,b,c))
    return tri

def edge_neighbor(sig, i, j, k):
    """neighbor across the edge on line i between its intersections with j and k"""
    blocks=sig[i]
    bi=bj=None
    for idx,blk in enumerate(blocks):
        if j in blk: bi=idx
        if k in blk: bk=idx
    if bi is None or bk is None: return None
    lo,hi=min(bi,bk),max(bi,bk)
    if hi-lo!=1: return None  # not consecutive: edge is cut
    if lo-1<0 or hi+1>=len(blocks): return None
    u=blocks[lo-1][0]; v=blocks[hi+1][0]
    return (i,u,v)

def analyze(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    try:
        L=build_lines(np.array(th[1:6]))
        if L is None: return None
        sig=signature(L)
        if sig is None: return None
        tri=tri_set(sig)
        sectors=[t for t in tri if sum(1 for x in t if x>=6)==2]
        if len(sectors)!=6: return ("r",len(sectors),None,None,None)
        neigh=[]; types=Counter()
        for (a,b,c) in sectors:
            diags=[x for x in (a,b,c) if x>=6]; tan=[x for x in (a,b,c) if x<6][0]
            for d in diags:
                other=[x for x in (a,b,c) if x!=d]
                nb=edge_neighbor(sig,d,other[0],other[1])
                if nb is None: neigh.append(None); continue
                nt=tuple(sorted(nb))
                is_tri=nt in tri
                ty=sum(1 for x in nt if x<6)
                neigh.append((nt,is_tri,ty))
                if is_tri: types[(ty,3-ty)]+=1
        p21=set(t for t in tri if sum(1 for x in t if x<6)==2)
        nb21=set(x[0] for x in neigh if x and x[1] and x[2]==2)
        return ("ok",len(sectors),p21,nb21,dict(types))
    except Exception as e:
        return None

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

cells=json.load(open(r"research/kobon16/interior32.json"))
rows=[]
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    res=None
    for _ in range(30000):
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        r=analyze(g)
        if r is None: continue
        res=r; break
    if res is None: print(bits,"FAIL"); continue
    kind,ns,p21,nb21,types=res
    if kind!="ok":
        print(c["bits"],"sectors",ns,flush=True); continue
    cover = (nb21==p21)
    print(c["bits"],"cc",c["cc"],"p21",len(p21),"nb21",len(nb21),"cover",cover,"edge_types",types,flush=True)
    rows.append((c["bits"],len(p21),len(nb21),cover))
print("DONE")
print("cover all:",all(r[3] for r in rows),"p21 values",Counter(r[1] for r in rows),"nb21 values",Counter(r[2] for r in rows))
json.dump(rows,open(r"research/kobon16/sector_neighbors.json","w"))
