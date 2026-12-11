import sys, json, ast
import numpy as np
from itertools import combinations
from collections import defaultdict, Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, one_disc

SIDE=[(i,j) for i,j in combinations(range(6),2)]
SD=[(i,j) for i in range(6) for j in range(6,9)]
DD=[(i,j) for i,j in combinations(range(6,9),2)]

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
cells=[]
for c in U["cells"]:
    L=build_lines(np.array(c["x"]))
    if L is None: continue
    bits={pair:(1 if one_disc(L,('par',pair))>0 else 0) for pair in SIDE+SD+DD}
    cells.append((bits,class_counts(ast.literal_eval(c["sig"]))))

def test(name, keys):
    groups=defaultdict(set)
    for bits,cc in cells:
        pat=tuple(bits[k] for k in keys)
        groups[pat].add(cc)
    varying=sum(1 for v in groups.values() if len(v)>1)
    print(f"{name:16s} patterns {len(groups):4d} varying {varying}")

test("side-side", SIDE)
test("side-diag", SD)
test("diag-diag", DD)
test("side+sd", SIDE+SD)
test("side+dd", SIDE+DD)
test("all", SIDE+SD+DD)
