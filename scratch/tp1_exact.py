import json, sys
sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, frac
from fractions import Fraction as F
from itertools import combinations

lines = [[1,6,24],[2,5,-7],[6,10,-5],[3,3,-31],[3,2,-13],[14,6,-83],[33,6,23],
         [145,-6,-541],[88,-20,-185],[6,-3,-56],[15,-12,-62],[25,-30,-168],
         [3,-6,20],[1,-4,-3],[5,-30,48],[15,-15,-361]]
r = analyze(lines, want_triangles=True)
print("T", r["T"], "S", r["S"], "used", r["used"], "sh", r["sh"], "m", r["m_missing"])
print("parallels", r["parallels"])
print("multiplicities", r["multiplicities"])
print("tps", r["tps"])
for P, info in r["per_point"].items():
    print(" TP", info["xy"], info["lines"], "r", info["r"], "c", info["c"])
# missing per line and single endpoints
from collections import Counter, defaultdict
owner = r["owner"]
segs = r["segs"]
st = {s: (0 if s not in owner else len(owner[s])) for s in segs}
miss = Counter()
for (i,s),c in st.items():
    if c == 0: miss[i] += 1
print("missing per line", dict(miss), "imperfect", len(miss))
# order per line already in r["pos"]; need blocks. Reconstruct order from r
# use analyze raw order not returned; recompute via pts
import v04_engine as E
L = [E.norm_line(t) for t in lines]
m=16
pts={}
for i,j in combinations(range(m),2):
    pts[(i,j)] = E.inter(L[i],L[j]); pts[(j,i)] = pts[(i,j)]
order={}
for i in range(m):
    a,b,_=L[i]
    arr=[]
    for j in range(m):
        if j==i: continue
        xn,yn,d=pts[(i,j)]
        arr.append((F(-b*xn+a*yn,d),j,pts[(i,j)]))
    arr.sort(key=lambda z:z[0]); order[i]=arr
tpset=set(r["tps"][0]) if r["tps"] else set()
print("tp lines", tpset)
for i in range(m):
    if miss[i]>0: continue
    first=order[i][0]; last=order[i][-1]
    singles=[]
    for t,j,P in (first,last):
        # is P extreme on j?
        arrj=order[j]
        if arrj[0][2] != P and arrj[-1][2] != P:
            singles.append(j)
    print("perfect line",i,"avoids TP",i not in tpset,"single endpoints",singles)
