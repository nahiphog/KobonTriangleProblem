import json, math
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict

d = json.load(open(r"research/kobon16/best72_tp1.json"))
L = [np.array(x, dtype=float) for x in d["lines"]]
m = 16

def inter(i, j):
    a, b = L[i], L[j]
    dd = a[0]*b[1]-a[1]*b[0]
    if abs(dd) < 1e-12:
        return None
    return np.array([(a[1]*b[2]-a[2]*b[1])/dd, (a[2]*b[0]-a[0]*b[2])/dd])

pts = {}
for i, j in combinations(range(m), 2):
    P = inter(i, j)
    pts[(i, j)] = P; pts[(j, i)] = P

tps = []
for a, b, c in combinations(range(m), 3):
    if np.linalg.norm(pts[(a, b)]-pts[(a, c)]) < 1e-7:
        tps.append((a, b, c))
print("tps", tps)

order = {i: sorted([(round(pts[(i, j)][0], 8), round(pts[(i, j)][1], 8), j) for j in range(m) if j != i]) for i in range(m)}
pos = [dict() for _ in range(m)]
for i in range(m):
    blk = -1; last = None
    for x, y, j in order[i]:
        if (x, y) != last:
            blk += 1; last = (x, y)
        pos[i][j] = blk

tri = []
for a, b, c in combinations(range(m), 3):
    if abs(pos[a][b]-pos[a][c]) != 1: continue
    if abs(pos[b][a]-pos[b][c]) != 1: continue
    if abs(pos[c][a]-pos[c][b]) != 1: continue
    tri.append((a, b, c))
print("T", len(tri))

segs = set()
for i in range(m):
    uniq = []
    for x, y, j in order[i]:
        if not uniq or uniq[-1] != (x, y): uniq.append((x, y))
    for k in range(len(uniq)-1):
        segs.add((i, frozenset((uniq[k], uniq[k+1]))))
owner = defaultdict(int)
for t in tri:
    for a in t:
        o = [x for x in t if x != a]
        s1 = (round(pts[(a, o[0])][0], 8), round(pts[(a, o[0])][1], 8))
        s2 = (round(pts[(a, o[1])][0], 8), round(pts[(a, o[1])][1], 8))
        owner[(a, frozenset((s1, s2)))] += 1
st = {s: ("missing" if owner.get(s, 0) == 0 else ("used" if owner.get(s, 0) == 1 else "shared")) for s in segs}
miss_by = Counter()
for (i, s), v in st.items():
    if v == "missing": miss_by[i] += 1
print("S", len(segs), "missing", sum(miss_by.values()), "imperfect", dict(miss_by))
perfect = [i for i in range(m) if miss_by[i] == 0]
tplines = set()
for tp in tps: tplines |= set(tp)
print("perfect", perfect, "through TP", sorted(tplines), "avoiding", [i for i in perfect if i not in tplines])

for i in perfect:
    first, last = order[i][0], order[i][-1]
    singles = []
    for v in ((first[0], first[1]), (last[0], last[1])):
        j = [x for x in range(m) if x != i and (round(pts[(i, x)][0], 8), round(pts[(i, x)][1], 8)) == v][0]
        ext = [(order[j][0][0], order[j][0][1]), (order[j][-1][0], order[j][-1][1])]
        if v not in ext:
            singles.append(j)
    print("perfect line", i, "avoids TP", i not in tplines, "single endpoints", singles, "extreme crosses", first[2], last[2])
