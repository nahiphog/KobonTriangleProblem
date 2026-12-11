from fractions import Fraction as F
from itertools import combinations
from collections import Counter, defaultdict

L = [(1,6,24),(2,5,-7),(6,10,-5),(3,3,-31),(3,2,-13),(14,6,-83),(33,6,23),
     (145,-6,-541),(88,-20,-185),(6,-3,-56),(15,-12,-62),(25,-30,-168),
     (3,-6,20),(1,-4,-3),(5,-30,48),(114,-114,3811)]
L = [tuple(F(x) for x in t) for t in L]
m = 16

def inter(i, j):
    a, b = L[i], L[j]
    d = a[0]*b[1]-a[1]*b[0]
    if d == 0:
        return None
    return ((a[1]*b[2]-a[2]*b[1])/d, (a[2]*b[0]-a[0]*b[2])/d)

pts = {}
for i, j in combinations(range(m), 2):
    P = inter(i, j)
    pts[(i, j)] = P; pts[(j, i)] = P

per = {i: sorted([(pts[(i, j)], j) for j in range(m) if j != i]) for i in range(m)}
pos = [dict() for _ in range(m)]
for i in range(m):
    blk = -1; last = None
    for P, j in per[i]:
        if P != last:
            blk += 1; last = P
        pos[i][j] = blk

tri = []
for a, b, c in combinations(range(m), 3):
    if abs(pos[a][b]-pos[a][c]) != 1: continue
    if abs(pos[b][a]-pos[b][c]) != 1: continue
    if abs(pos[c][a]-pos[c][b]) != 1: continue
    tri.append((a, b, c))

segs = set()
for i in range(m):
    uniq = []
    for P, j in per[i]:
        if not uniq or uniq[-1] != P:
            uniq.append(P)
    for k in range(len(uniq)-1):
        segs.add((i, frozenset((uniq[k], uniq[k+1]))))

owner = defaultdict(int)
for t in tri:
    for a in t:
        o = [x for x in t if x != a]
        owner[(a, frozenset((pts[(a, o[0])], pts[(a, o[1])])))] += 1
st = {s: ("missing" if owner.get(s, 0) == 0 else ("used" if owner.get(s, 0) == 1 else "shared")) for s in segs}
miss_by = Counter()
for (i, s), v in st.items():
    if v == "missing": miss_by[i] += 1

res = Counter(); bad = []
for i in range(m):
    if miss_by[i] > 0:
        continue
    first, last = per[i][0], per[i][-1]
    for v in (first[0], last[0]):
        cross = None
        for j in range(m):
            if j != i and pts[(i, j)] == v:
                cross = j; break
        if cross is None: continue
        ext_cross = (per[cross][0][0], per[cross][-1][0])
        if v in ext_cross: continue  # double endpoint
        adj = [val for (k, s), val in st.items() if k == cross and v in s]
        res[tuple(sorted(adj))] += 1
        if "missing" not in adj: bad.append((i, cross, v, adj))
print("statuses:", dict(res))
print("violations:", len(bad), bad[:3])
print("perfect lines:", 16 - len(miss_by), "missing segments:", sum(miss_by.values()))
