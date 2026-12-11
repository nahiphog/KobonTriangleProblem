import sys, json, math
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, _inter

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(121)

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

def sector_map(g):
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
    P=_inter(L[6],L[7])
    if P is None: return None
    rays=[]
    for i in (6,7,8):
        a,b,c=L[i]; d=(-b,a); base=math.atan2(d[1],d[0])
        rays.append(base%(2*math.pi)); rays.append((base+math.pi)%(2*math.pi))
    rays.sort()
    def sec_of(M):
        ang=math.atan2(M[1]-P[1],M[0]-P[0])%(2*math.pi)
        for i in range(6):
            a=rays[i]; b=rays[(i+1)%6] if i<5 else rays[0]+2*math.pi
            aa=ang if ang>=a else ang+2*math.pi
            if a<=aa<b: return i
        return None
    out=[]
    for tr in tri:
        if sum(1 for x in tr if x<6)!=2: continue
        d=[x for x in tr if x>=6][0]
        tans=[x for x in tr if x<6]
        A=_inter(L[d],L[tans[0]]); B=_inter(L[d],L[tans[1]])
        if A is None or B is None: return None
        M=((A[0]+B[0])/2,(A[1]+B[1])/2)
        out.append((tr,sec_of(M)))
    return out

cells=json.load(open(r"research/kobon16/interior32.json"))
for c in [x for x in cells if x["cc"][2]==6][:6]:
    bits=[int(ch) for ch in c["bits"]]
    for _ in range(20000):
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        r=sector_map(g)
        if r is None: continue
        none_n=sum(1 for _,s in r if s is None); cnt=Counter(s for _,s in r if s is not None)
        print(c["bits"],c["cc"],"triangles",len(r),"sector counts",dict(sorted(cnt.items())),
              "distinct sectors",len(cnt),"max",max(cnt.values()) if cnt else 0,"none",none_n,flush=True)
        print("  assignment",[(t,s) for t,s in r],flush=True)
        break
