import sys, json, math
import numpy as np
from itertools import combinations
from collections import Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, _inter

PAIRS=[(i,j) for i,j in combinations(range(6),2)]
np.random.seed(71)

def signs_ok(g,bits):
    for k,(i,j) in enumerate(PAIRS):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: return False
        if bits[k]==0 and arc<=0.5: return False
    return True

def tri_set(sig):
    pos=[{} for _ in range(9)]
    for i in range(9):
        for bi,blk in enumerate(sig[i]):
            for j in blk: pos[i][j]=bi
    out=[]
    for a,b,c in combinations(range(9),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        out.append((a,b,c))
    return out

def analyze(g):
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    L=build_lines(np.array(th[1:6]))
    if L is None: return None
    sig=signature(L)
    if sig is None: return None
    tri=tri_set(sig)
    P=_inter(L[6],L[7])
    if P is None: return None
    res=[]
    for k in range(3):
        diag=L[6+k]; a,b,c=diag; d=(-b,a)
        def t(Q): return Q[0]*d[0]+Q[1]*d[1]
        Vk=_inter(L[k],L[(k+1)%6]); Vk3=_inter(L[(k+3)%6],L[(k+4)%6])
        A=_inter(diag,L[(k+2)%6]); B=_inter(diag,L[(k+5)%6])
        if any(x is None for x in (Vk,Vk3,A,B)): return None
        pts=[(t(Vk),'V'),(t(Vk3),'W'),(t(A),'A'),(t(B),'B'),(t(P),'P')]
        pts.sort()
        order=''.join(l for _,l in pts)
        ts=sorted(q for q,_ in pts)
        # (2,1) triangles on this diagonal: locate interval
        ints=[]
        for tr in tri:
            if sum(1 for x in tr if x<6)!=2: continue
            if 6+k not in tr: continue
            tans=[x for x in tr if x<6]
            t1,t2=sorted(t(L[x]) for x in tans)
            # count points strictly between
            between=sum(1 for q in ts if t1<q<t2)
            ints.append(between)
        res.append((order,ints))
    return res

cells=json.load(open(r"research/kobon16/interior32.json"))
order_dist=Counter(); between_ok=0; between_tot=0; int_dist=Counter(); rows=[]
for c in cells:
    bits=[int(ch) for ch in c["bits"]]
    for _ in range(40000):
        g=np.random.dirichlet(np.ones(6))
        if not signs_ok(g,bits): continue
        r=analyze(g)
        if r is None: continue
        for order,ints in r:
            order_dist[order]+=1
            between_tot+=1
            posP=order.index('P'); posA=order.index('A'); posB=order.index('B')
            if (posA<posP<posB) or (posB<posP<posA): between_ok+=1
            for btw in ints: int_dist[btw]+=1
        rows.append((c["bits"],[x[0] for x in r],[x[1] for x in r]))
        break
print("orders",dict(order_dist))
print("P between A,B:",between_ok,"/",between_tot)
print("(2,1) interval blocked-points distribution",dict(int_dist))
json.dump(rows,open(r"research/kobon16/five_point_order.json","w"))
