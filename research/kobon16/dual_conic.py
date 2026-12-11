import sys, json, math
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature

PAIRS=[(i,j) for i,j in combinations(range(6),2)]

def dual(L):
    pts=[]
    for (a,b,c) in L:
        if abs(c)<1e-12: return None
        pts.append((a/c,b/c))
    return pts

def inside(P,Q,R,S):
    def cross(A,B,C): return (B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
    d1=cross(P,Q,S); d2=cross(Q,R,S); d3=cross(R,P,S)
    neg=(d1<0) or (d2<0) or (d3<0); pos=(d1>0) or (d2>0) or (d3>0)
    return not (neg and pos)

def analyze(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    L=build_lines(np.array(th[1:6]))
    if L is None: return None
    P=dual(L)
    if P is None: return None
    sig=signature(L)
    if sig is None: return None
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
    out={}
    for k in range(3):
        d=6+k
        pairs=[]
        for i,j in combinations(range(6),2):
            if (i,j,d) not in tri: continue
            empt=True
            for m in range(9):
                if m in (i,j,d): continue
                if inside(P[i],P[j],P[d],P[m]): empt=False; break
            pairs.append((i,j,empt))
        out[k]=pairs
    return out,P

c=next(c for c in json.load(open(r"research/kobon16/interior32.json")) if c["cc"]==[6,6,6])
g=np.array(c["g"])
r=analyze(g)
for k,v in r[0].items():
    print("d",6+k,v)
print("\ndual points (q0..q5, Q0..Q2):")
for i,p in enumerate(r[1]): print(i,tuple(round(x,4) for x in p))
