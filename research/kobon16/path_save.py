import sys, json, math, random, ast, time
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, t_from_sig, MARGIN

random.seed(2027)
A=json.load(open(r"research/kobon16/ds_A.json"))["cells"]
B=json.load(open(r"research/kobon16/ds_B.json"))["cells"]
SH=json.load(open(r"research/kobon16/shell_new.json"))

def r_from_sig(sig):
    pos=[{} for _ in range(9)]
    for i in range(9):
        for bi,blk in enumerate(sig[i]):
            for j in blk: pos[i][j]=bi
    r=0
    for a,b in combinations([6,7,8],2):
        for s in range(6):
            if abs(pos[a][b]-pos[a][s])!=1: continue
            if abs(pos[b][a]-pos[b][s])!=1: continue
            if abs(pos[s][a]-pos[s][b])!=1: continue
            r+=1
    return r

def inside(y):
    return all(y[i]>y[i-1]+1e-6 for i in range(1,5)) and y[0]>1e-6 and y[4]<2*math.pi-1e-6

def path(a,b,N=2000):
    x0=np.array(a["x"]); x1=np.array(b["x"])
    seq=[]
    for k in range(N+1):
        t=k/N; z=x0+t*(x1-x0)
        if not inside(z): continue
        L=build_lines(z)
        if L is None: continue
        d=disc_all(L)
        if min(abs(v) for v in d.values())<=MARGIN: continue
        s=signature(L)
        if s is None: continue
        key=str(s)
        if not seq or key!=seq[-1][0]:
            seq.append((key,z.copy(),L))
    return seq

cells={}; edges={}
def add_cell(key,z):
    if key not in cells:
        L=build_lines(z); s=ast.literal_eval(key)
        cells[key]={"x":[float(v) for v in z],"T":int(t_from_sig(s)),"r":int(r_from_sig(s))}

t0=time.time()
for i in range(40):
    a=random.choice(A); b=random.choice(B)
    seq=path(a,b)
    if not seq: continue
    for key,z,L in seq: add_cell(key,z)
    for (k1,z1,L1),(k2,z2,L2) in zip(seq,seq[1:]):
        d1=disc_all(L1); d2=disc_all(L2)
        diff=[kk for kk in d1 if d1[kk]*d2[kk]<0]
        if len(diff)==1:
            ek=tuple(sorted((k1,k2)))+(str(diff[0]),)
            edges[ek]=(k1,k2,str(diff[0]))
print("path cells",len(cells),"edges",len(edges),"time",round(time.time()-t0,1))

# merge
known={}
for c in A: known[c["sig"]]={"x":c["x"],"T":c["T"],"r":6}
for c in B: known[c["sig"]]={"x":c["x"],"T":c["T"],"r":6}
for c in SH: known.setdefault(c["sig"],{"x":c["x"],"T":c["T"],"r":r_from_sig(ast.literal_eval(c["sig"]))})
new=0
for k,v in cells.items():
    if k not in known:
        known[k]=v; new+=1
print("merged union",len(known),"new from paths",new)
print("T distribution", {t: sum(1 for v in known.values() if v["T"]==t) for t in sorted({v["T"] for v in known.values()})})
print("r distribution", {r: sum(1 for v in known.values() if v["r"]==r) for r in sorted({v["r"] for v in known.values()})})
json.dump({"cells":[{"sig":k,**v} for k,v in known.items()],
           "edges":[list(e) for e in edges]}, open(r"research/kobon16/union.json","w"))
