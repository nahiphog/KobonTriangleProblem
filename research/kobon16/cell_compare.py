import sys, json, math
import numpy as np
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, disc_all, t_from_sig, KEYS

A=json.load(open(r"research/kobon16/ds_A.json"))
B=json.load(open(r"research/kobon16/ds_B.json"))
print("versions", A["meta"]["version"], B["meta"]["version"])
assert A["meta"]["version"]==B["meta"]["version"]
sa={c["sig"]:c for c in A["cells"]}
sb={c["sig"]:c for c in B["cells"]}
print("A",len(sa),"B",len(sb),"overlap",len(set(sa)&set(sb)),
      "A-only",len(set(sa)-set(sb)),"B-only",len(set(sb)-set(sa)))

extras=[sb[s] for s in set(sb)-set(sa)]
print("extras",len(extras))
# nearest A cell and separating discriminants for first 15 extras
for e in extras[:15]:
    x=np.array(e["x"])
    best=None
    for c in A["cells"]:
        y=np.array(c["x"]); d=np.linalg.norm(x-y)
        if best is None or d<best[0]: best=(d,c)
    d,c=best
    Lx=build_lines(x); Ly=build_lines(np.array(c["x"]))
    dx=disc_all(Lx); dy=disc_all(Ly)
    diff=[k for k in KEYS if dx[k]*dy[k]<0]
    print("extra T",e["T"],"nearest dist",round(d,3),"ref T",c["T"],
          "diff keys",len(diff),diff[:4])
