import json
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict

d = json.load(open(r"research/kobon16/r6_exact_best8.json"))
L = [tuple(F(x) for x in t) for t in d["lines"]]
m = len(L)

def inter(i, j):
    a, b = L[i], L[j]
    dd = a[0]*b[1]-a[1]*b[0]
    if dd == 0:
        return None
    return ((a[1]*b[2]-a[2]*b[1])/dd, (a[2]*b[0]-a[0]*b[2])/dd)

pts = {}
par = []
for i, j in combinations(range(m), 2):
    P = inter(i, j)
    if P is None:
        par.append((i, j))
    else:
        pts[(i, j)] = P
        pts[(j, i)] = P
print("parallel pairs", par)

tps = []
for a, b, c in combinations(range(m), 3):
    ab = pts.get((a, b)); ac = pts.get((a, c)); bc = pts.get((b, c))
    if ab is not None and ab == ac and ab == bc:
        tps.append((a, b, c))
print("triple points", tps)

per = {}
for i in range(m):
    arr = sorted([(pts[(i, j)], j) for j in range(m) if (i, j) in pts])
    per[i] = arr
pos = [dict() for _ in range(m)]
for i in range(m):
    blk = -1; last = None
    for P, j in per[i]:
        if P != last:
            blk += 1; last = P
        pos[i][j] = blk

tri = []
for a, b, c in combinations(range(m), 3):
    if any((x, y) not in pts for x, y in ((a, b), (a, c), (b, c))):
        continue
    if abs(pos[a][b]-pos[a][c]) != 1: continue
    if abs(pos[b][a]-pos[b][c]) != 1: continue
    if abs(pos[c][a]-pos[c][b]) != 1: continue
    tri.append((a, b, c))
print("T", len(tri))

segs = set()
for i in range(m):
    uniq = []
    for P, j in per[i]:
        if not uniq or uniq[-1] != P:
            uniq.append(P)
    for k in range(len(uniq)-1):
        segs.add((i, frozenset((uniq[k], uniq[k+1]))))
print("segments", len(segs))
owner = defaultdict(list)
for t in tri:
    for a in t:
        o = [x for x in t if x != a]
        owner[(a, frozenset((pts[(a, o[0])], pts[(a, o[1])])))].append(t)
used = set(owner)
print("used", len(used), "3T", 3*len(tri), "missing", len(segs)-len(used), "sh", 3*len(tri)-len(used))

shared = {k: v for k, v in owner.items() if len(v) > 1}
print("shared segments:", len(shared))
for k, v in list(shared.items())[:20]:
    print("  line", k[0], sorted([tuple(x) for x in k[1]]), "tris", v)

for tp in tps:
    A, B, C = tp; P = pts[(A, B)]
    sect = [t for t in tri if len([x for x in t if x in tp]) >= 2]
    print("TP", tp, "P", P, "r =", len(sect))
    for t in sect:
        print("   ", t, [pts[(t[0], t[1])], pts[(t[1], t[2])], pts[(t[0], t[2])]])
