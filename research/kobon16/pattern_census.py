import sys, json, ast
import numpy as np
from itertools import combinations
from collections import defaultdict, Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, one_disc, signature

PAR=[('par',(i,j)) for i,j in combinations(range(9),2)]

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
    return (cnt[(3,0)],cnt[(2,1)],cnt[(1,2)])

U=json.load(open(r"research/kobon16/union.json"))
groups=defaultdict(list)
for cell in U["cells"]:
    x=np.array(cell["x"]); L=build_lines(x)
    if L is None: continue
    bits=tuple(1 if one_disc(L,k)>0 else 0 for k in PAR)
    cc=class_counts(ast.literal_eval(cell["sig"]))
    groups[bits].append((cc,cell["sig"],cell["T"]))

print("cells",sum(len(v) for v in groups.values()),"distinct patterns",len(groups))
varying=0; maxgroup=0
for bits,vals in groups.items():
    ccs={v[0] for v in vals}
    if len(ccs)>1:
        varying+=1
        if varying<=5:
            print("VARYING group size",len(vals),"counts",ccs)
    maxgroup=max(maxgroup,len(vals))
print("varying patterns",varying,"largest group",maxgroup)
# distribution of pattern sizes
sizes=Counter(len(v) for v in groups.values())
print("pattern size distribution",sorted(sizes.items())[:12],"...")
# equality patterns
eq=Counter(bits for bits,vals in groups.items() if any(v[0]==(6,6,6) for v in vals))
print("patterns containing (6,6,6):",len(eq))
