import sys, json, math
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, KEYS

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
BITS=[int(ch) for ch in "110001100110111"]

def signs_ok(g):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if BITS[k]==1 and arc>=0.5: return False
        if BITS[k]==0 and arc<=0.5: return False
    return True

def data(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    L=build_lines(np.array(th[1:6])); d=disc_all(L)
    vals=[d[k] for k in KEYS]
    if min(abs(v) for v in vals)<1e-9: return None
    sig=tuple(1 if v>0 else -1 for v in vals)
    sg=signature(L)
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
    return sig,set(t for t in tri if sum(1 for x in t if x<6)==2)

samples=[]
while len(samples)<500:
    g=np.random.dirichlet(np.ones(6))
    if not signs_ok(g): continue
    r=data(g)
    if r: samples.append(r)

shown=set()
for i in range(len(samples)):
    for j in range(i+1,len(samples)):
        diff=[t for t in range(len(KEYS)) if samples[i][0][t]!=samples[j][0][t]]
        if len(diff)==1:
            key=KEYS[diff[0]]
            if key in shown: continue
            shown.add(key)
            A,B=samples[i][1],samples[j][1]
            print(key,"A-B",sorted(A-B),"B-A",sorted(B-A),"sizes",len(A),len(B))
        if len(shown)>=4: break
    if len(shown)>=4: break
