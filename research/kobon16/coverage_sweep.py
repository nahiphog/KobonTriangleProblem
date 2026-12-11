import sys, json, math, random, ast, time
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, t_from_sig, MARGIN

random.seed(31415)
U=json.load(open(r"research/kobon16/union.json"))
sigs={c["sig"] for c in U["cells"]}
print("union cells",len(sigs),flush=True)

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
    return all(y[i]>y[i-1]+1e-5 for i in range(1,5)) and y[0]>1e-5 and y[4]<2*math.pi-1e-5

N=1000000
t0=time.time(); valid=0; r6=0; miss=0; examples=[]
for k in range(N):
    x=np.array(sorted(random.uniform(0.02,2*math.pi-0.02) for _ in range(5)))
    if not inside(x): continue
    L=build_lines(x)
    if L is None: continue
    d=disc_all(L)
    if min(abs(v) for v in d.values())<=MARGIN: continue
    valid+=1
    s=signature(L)
    if s is None: continue
    key=str(s)
    rr=r_from_sig(s)
    if rr==6:
        r6+=1
        if key not in sigs:
            miss+=1
            if len(examples)<10:
                examples.append({"x":[float(v) for v in x],"T":int(t_from_sig(s)),"r":rr})
                print("MISS T",t_from_sig(s),"x",x,flush=True)
    if (k+1)%100000==0:
        print("samples",k+1,"valid",valid,"r6",r6,"miss",miss,"time",round(time.time()-t0,1),flush=True)

print("DONE samples",N,"valid",valid,"r6",r6,"miss",miss,"time",round(time.time()-t0,1))
json.dump(examples,open(r"research/kobon16/coverage_misses.json","w"))
