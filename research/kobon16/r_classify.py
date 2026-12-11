import sys, json, ast
from itertools import combinations
from collections import Counter
sys.path.insert(0, r"research/kobon16")
from cell_engine import signature, build_lines, t_from_sig

def r_from_sig(sig):
    pos=[{} for _ in range(9)]
    for i in range(9):
        for bi,blk in enumerate(sig[i]):
            for j in blk: pos[i][j]=bi
    diags=[6,7,8]
    r=0
    for a,b in combinations(diags,2):
        for s in range(6):
            if abs(pos[a][b]-pos[a][s])!=1: continue
            if abs(pos[b][a]-pos[b][s])!=1: continue
            if abs(pos[s][a]-pos[s][b])!=1: continue
            r+=1
    return r

def classify(path,label):
    d=json.load(open(path))
    cells=d["cells"] if isinstance(d,dict) else d
    out=[]
    for c in cells:
        sig=ast.literal_eval(c["sig"])
        r=r_from_sig(sig)
        out.append((r,c["T"]))
    print(label,"cells",len(out))
    print("  r distribution",Counter(r for r,_ in out))
    print("  (r,T) top",Counter(out).most_common(8))
    return out

allrows=[]
for path,label in ((r"research/kobon16/ds_A.json","A"),
                   (r"research/kobon16/ds_B.json","B"),
                   (r"research/kobon16/shell_new.json","SH")):
    allrows += classify(path,label)
print("TOTAL")
print("  r distribution",Counter(r for r,_ in allrows))
print("  T by r:")
for r in sorted(set(r for r,_ in allrows)):
    Ts=Counter(t for rr,t in allrows if rr==r)
    print("   r=",r,dict(Ts))
print("  r=6 T distribution",Counter(t for r,t in allrows if r==6))
