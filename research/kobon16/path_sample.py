import sys, json, math, random, ast, time
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, t_from_sig, MARGIN

random.seed(7)
A=json.load(open(r"research/kobon16/ds_A.json"))["cells"]
B=json.load(open(r"research/kobon16/ds_B.json"))["cells"]
print("A",len(A),"B",len(B))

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
    seq=[]; last_t=None; gaps=0
    for k in range(N+1):
        t=k/N
        z=x0+t*(x1-x0)
        if not inside(z): continue
        L=build_lines(z)
        if L is None: continue
        d=disc_all(L)
        if min(abs(v) for v in d.values())<=MARGIN: continue
        s=signature(L)
        if s is None: continue
        key=str(s)
        if not seq or key!=seq[-1][0]:
            seq.append((key,t))
        if last_t is not None and t-last_t>0.01: gaps+=1
        last_t=t
    return seq,gaps

t0=time.time()
results=[]
for i in range(20):
    a=random.choice(A); b=random.choice(B)
    seq,gaps=path(a,b)
    if not seq: continue
    connected = (seq[0][0]==a["sig"] and seq[-1][0]==b["sig"])
    rs=[r_from_sig(ast.literal_eval(s)) for s,_ in seq]
    ts=[t_from_sig(ast.literal_eval(s)) for s,_ in seq]
    results.append((connected,len(seq),gaps,max(ts),min(rs),max(rs)))
    print(f"pair {i:2d}: connected={connected} cells={len(seq):3d} gaps={gaps} "
          f"Tmax={max(ts)} r in [{min(rs)},{max(rs)}] time={time.time()-t0:.0f}s",flush=True)
print("connected paths",sum(1 for r in results if r[0]),"/",len(results))
print("max T along paths",max(r[3] for r in results) if results else None)
