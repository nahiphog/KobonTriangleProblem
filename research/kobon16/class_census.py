import sys, json, math, random, ast
import numpy as np
from itertools import combinations
from collections import Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, t_from_sig, MARGIN

U=json.load(open(r"research/kobon16/union.json"))
known={c["sig"] for c in U["cells"]}

def class_counts(sig):
    pos=[{} for _ in range(9)]
    for i in range(9):
        for bi,blk in enumerate(sig[i]):
            for j in blk: pos[i][j]=bi
    cnt=Counter()
    for a,b,c in combinations(range(9),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        s=sum(1 for x in (a,b,c) if x<6)
        cnt[(s,3-s)]+=1
    return cnt

print("UNION CELLS",len(known))
for c in U["cells"][:0]: pass
agg=Counter(); sums=Counter(); maxsum=-1
for c in U["cells"]:
    sig=ast.literal_eval(c["sig"]); cc=class_counts(sig)
    v=cc[(3,0)]+cc[(2,1)]
    sums[v]+=1
    maxsum=max(maxsum,v)
    agg[(cc[(3,0)],cc[(2,1)],cc[(1,2)])]+=1
print("union (3,0)+(2,1) distribution",dict(sorted(sums.items())))
print("union max sum",maxsum)
print("union top patterns",agg.most_common(8))

# sample misses
random.seed(2718)
missing=[]; miss_sums=Counter(); miss_max=-1; tested=0
while len(missing)<500 and tested<200000:
    tested+=1
    x=np.array(sorted(random.uniform(0.02,2*math.pi-0.02) for _ in range(5)))
    L=build_lines(x)
    if L is None: continue
    d=disc_all(L)
    if min(abs(v) for v in d.values())<=MARGIN: continue
    s=signature(L)
    if s is None: continue
    key=str(s)
    if key in known: continue
    cc=class_counts(s)
    if cc[(1,2)]!=6: continue
    v=cc[(3,0)]+cc[(2,1)]
    miss_sums[v]+=1
    miss_max=max(miss_max,v)
    missing.append((v,cc[(3,0)],cc[(2,1)],cc[(1,2)]))
print("misses sampled",len(missing),"tested",tested)
print("miss (3,0)+(2,1) distribution",dict(sorted(miss_sums.items())))
print("miss max sum",miss_max)
print("miss top patterns",Counter(missing).most_common(8))
