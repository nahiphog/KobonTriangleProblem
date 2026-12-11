import sys, json, math, time
import numpy as np
from collections import Counter
sys.path.insert(0, r"research/kobon16")
from iv_certify import I, line_iv, build_iv, signs_iv
from cell_engine import build_lines, signature

PAIRS6=[(i,j) for i in range(6) for j in range(i+1,6)]

def class_counts(sig):
    pos=[{} for _ in range(9)]
    for i in range(9):
        for bi,blk in enumerate(sig[i]):
            for j in blk: pos[i][j]=bi
    cnt=Counter()
    for a,b,c in __import__("itertools").combinations(range(9),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        s=sum(1 for x in (a,b,c) if x<6)
        cnt[(s,3-s)]+=1
    return (cnt[(3,0)],cnt[(2,1)],cnt[(1,2)])

def counts_at(g5):
    g=list(g5)+[1-sum(g5)]
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    L=build_lines(np.array(th[1:6]))
    if L is None: return None
    sg=signature(L)
    if sg is None: return None
    return class_counts(sg)

def tangents_iv(gaps):
    L=[line_iv(I(0))]; cum=I(0)
    for g in gaps[:5]:
        cum=cum+g; L.append(line_iv(cum))
    return L

def def_state(L6,bits):
    for k,(i,j) in enumerate(PAIRS6):
        a1,b1,_=L6[i]; a2,b2,_=L6[j]
        v=a1*b2-a2*b1
        if v.a>0: s=1
        elif v.b<0: s=-1
        else: return None
        want=1 if bits[k]==1 else -1
        if s!=want: return False
    return True

cells=json.load(open(r"research/kobon16/interior32.json"))
c=next(x for x in cells if x["bits"]=="110001100110111")
bits=[int(ch) for ch in c["bits"]]
# bounding box by sampling the cell
rng=np.random.default_rng(7); pts=[]
while len(pts)<4000:
    g=rng.dirichlet(np.ones(6))
    ok=True
    for k,(i,j) in enumerate(PAIRS6):
        arc=sum(g[i:j])
        if bits[k]==1 and arc>=0.5: ok=False; break
        if bits[k]==0 and arc<=0.5: ok=False; break
    if ok: pts.append(g[:5])
pts=np.array(pts)
lo=pts.min(axis=0)-1e-3; hi=pts.max(axis=0)+1e-3
print("start box",lo,hi)

def box_gaps(lo,hi):
    gaps=[I(lo[i],hi[i]) for i in range(5)]
    s=I(0)
    for g in gaps: s=s+g
    gaps.append(1-s)
    return gaps

MAXDEPTH=24; LIMIT=20000
stack=[((lo.copy(),hi.copy()),0)]
cert=[]; disc=0; sub=0; fail=0; t0=time.time()
while stack and len(cert)+sub+disc<LIMIT:
    (l,h),d=stack.pop()
    gaps=box_gaps(l,h)
    if any(g.b<0 for g in gaps): disc+=1; continue
    L6=tangents_iv(gaps)
    st=def_state(L6,bits)
    if st is False: disc+=1; continue
    if st is None:
        if d>=MAXDEPTH: fail+=1; continue
        w=h-l; k=int(np.argmax(w)); mid=(l[k]+h[k])/2
        l1=l.copy(); h1=h.copy(); h1[k]=mid
        l2=l.copy(); h2=h.copy(); l2[k]=mid
        stack.append(((l1,h1),d+1)); stack.append(((l2,h2),d+1)); sub+=1; continue
    L=build_iv(gaps)
    if L is None:
        if d>=MAXDEPTH: fail+=1; continue
        w=h-l; k=int(np.argmax(w)); mid=(l[k]+h[k])/2
        l1=l.copy(); h1=h.copy(); h1[k]=mid
        l2=l.copy(); h2=h.copy(); l2[k]=mid
        stack.append(((l1,h1),d+1)); stack.append(((l2,h2),d+1)); sub+=1; continue
    s=signs_iv(L)
    definite=True
    for key,v in s.items():
        if not (v.a>0 or v.b<0): definite=False; break
    if definite:
        cen=(l+h)/2
        cc=counts_at(cen)
        if cc is None: fail+=1; continue
        cert.append(cc)
    else:
        if d>=MAXDEPTH: fail+=1; continue
        w=h-l; k=int(np.argmax(w)); mid=(l[k]+h[k])/2
        l1=l.copy(); h1=h.copy(); h1[k]=mid
        l2=l.copy(); h2=h.copy(); l2[k]=mid
        stack.append(((l1,h1),d+1)); stack.append(((l2,h2),d+1)); sub+=1

print("time",round(time.time()-t0,1),"certified",len(cert),"discarded",disc,"subdivided",sub,"failed",fail,"stack",len(stack))
print("counts",Counter(cert))
