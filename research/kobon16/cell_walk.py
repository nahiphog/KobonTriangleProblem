import sys, math, random, time
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, inter

def lines_from_theta(x):
    th = [0.0] + list(x)
    L = [(math.cos(t), math.sin(t), -1.0) for t in th]
    V = [inter(L[i], L[(i+1) % 6]) for i in range(6)]
    if any(v is None for v in V): return None
    def lt(P,Q):
        x1,y1=P; x2,y2=Q
        return (y1-y2, x2-x1, x1*y2-x2*y1)
    P = inter(lt(V[0],V[3]), lt(V[1],V[4]))
    if P is None: return None
    d = [lt(P,V[i]) for i in range(3)]
    return L + d

def det3(L1,L2,L3):
    return (L1[0]*(L2[1]*L3[2]-L2[2]*L3[1])
            - L1[1]*(L2[0]*L3[2]-L2[2]*L3[0])
            + L1[2]*(L2[0]*L3[1]-L2[1]*L3[0]))

def disc_values(x):
    L = lines_from_theta(x)
    if L is None: return None
    out = {}
    for tri in combinations(range(9),3):
        out[('det',tri)] = det3(L[tri[0]],L[tri[1]],L[tri[2]])
    for i,j in combinations(range(9),2):
        out[('par',(i,j))] = L[i][0]*L[j][1] - L[j][0]*L[i][1]
    return out

def signature(x):
    L = lines_from_theta(x)
    if L is None: return None
    n=9; out=[]
    for i in range(n):
        d=(-L[i][1], L[i][0]); pts=[]
        for j in range(n):
            if i==j: continue
            P=inter(L[i],L[j])
            if P is None: return None
            t=P[0]*d[0]+P[1]*d[1]
            pts.append((t,j))
        pts.sort()
        blocks=[]; cur=[]; last=None
        for t,j in pts:
            if last is not None and abs(t-last) > 1e-5*max(1.0,abs(t)):
                blocks.append(tuple(sorted(cur))); cur=[]
            cur.append(j); last=t
        if cur: blocks.append(tuple(sorted(cur)))
        out.append(tuple(blocks))
    return tuple(out)

def t_from_sig(sig):
    n=9
    # map pair -> block index per line
    pos = [{} for _ in range(n)]
    for i in range(n):
        for bi, blk in enumerate(sig[i]):
            for j in blk:
                pos[i][j] = bi
    T=0
    for a,b,c in combinations(range(n),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        T+=1
    return T

random.seed(1)
# seed: the T=18 core angles
ts=[4.0,-1.0,-2.0,0.2,-0.2,2/3]
def t_to_angle(t): return math.atan2(2*t/(1+t*t),(1-t*t)/(1+t*t))%(2*math.pi)
base=sorted(t_to_angle(t) for t in ts)
base=[(a-base[0])%(2*math.pi) for a in base]
seed=np.array(base[1:])
print("seed", seed)
L=lines_from_theta(seed)
print("seed T", len(base_triangles(L)), "sig T", t_from_sig(signature(seed)))

# classify discriminants over random samples
vals = {}
for trial in range(300):
    x = np.array(sorted(random.uniform(0.05, 2*math.pi-0.05) for _ in range(5)))
    d = disc_values(x)
    if d is None: continue
    for k,v in d.items():
        vals.setdefault(k, []).append(abs(v))
zero=[]; nonzero=[]; active=[]
for k, arr in vals.items():
    m=max(arr)
    if m < 1e-7: zero.append(k)
    elif m > 1e-2: nonzero.append(k)
    else: active.append(k)
print("identically zero", len(zero), zero[:10])
print("never small (likely nonzero)", len(nonzero))
print("active", len(active))
from collections import Counter
print("active types", Counter(k[0] for k in active))
