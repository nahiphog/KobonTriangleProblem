import random, math
from itertools import combinations
from collections import Counter, defaultdict

random.seed(4242)

def line_through(P, ang):
    u, v = math.cos(ang), math.sin(ang)
    # direction (u,v), normal (-v,u): -v x + u y = -v Px + u Py
    a, b = -v, u
    c = -(a*P[0] + b*P[1])
    return (a, b, c)

def randline():
    while True:
        a = random.uniform(-1, 1); b = random.uniform(-1, 1); c = random.uniform(-1, 1)
        if abs(a)+abs(b) > 1e-3:
            return (a, b, c)

def inter(L, i, j):
    a, b = L[i], L[j]
    d = a[0]*b[1]-a[1]*b[0]
    if abs(d) < 1e-12:
        return None
    return ((a[1]*b[2]-a[2]*b[1])/d, (a[2]*b[0]-a[0]*b[2])/d)

def analyze(L):
    m = len(L)
    pts = {}
    for i, j in combinations(range(m), 2):
        P = inter(L, i, j)
        if P is None:
            return None
        pts[(i, j)] = P; pts[(j, i)] = P
    tps = []
    for a, b, c in combinations(range(m), 3):
        ab = pts[(a, b)]
        if abs(ab[0]-pts[(a, c)][0]) < 1e-7 and abs(ab[1]-pts[(a, c)][1]) < 1e-7:
            tps.append((a, b, c))
    per = {i: sorted([(round(pts[(i, j)][0], 8), round(pts[(i, j)][1], 8), j) for j in range(m) if j != i]) for i in range(m)}
    pos = [dict() for _ in range(m)]
    for i in range(m):
        blk = -1; last = None
        for x, y, j in per[i]:
            if (x, y) != last:
                blk += 1; last = (x, y)
            pos[i][j] = blk
    tri = []
    for a, b, c in combinations(range(m), 3):
        if abs(pos[a][b]-pos[a][c]) != 1: continue
        if abs(pos[b][a]-pos[b][c]) != 1: continue
        if abs(pos[c][a]-pos[c][b]) != 1: continue
        tri.append((a, b, c))
    # sharing
    owner = defaultdict(int)
    for t in tri:
        for a in t:
            o = [x for x in t if x != a]
            s1 = (round(pts[(a, o[0])][0], 8), round(pts[(a, o[0])][1], 8))
            s2 = (round(pts[(a, o[1])][0], 8), round(pts[(a, o[1])][1], 8))
            owner[(a, frozenset((s1, s2)))] += 1
    sh = sum(v-1 for v in owner.values() if v > 1)
    return len(tri), tps, tri, pts, sh

found = Counter()
examples = {}
N = 60000
for it in range(N):
    P = (0.0, 0.0)
    angs = sorted([random.uniform(0, 2*math.pi) for _ in range(3)])
    # ensure distinct rays / no opposite coincidence
    if min((angs[1]-angs[0]), (angs[2]-angs[1]), (2*math.pi - (angs[2]-angs[0]))) < 0.05:
        continue
    L = [line_through(P, a) for a in angs]
    L += [randline() for _ in range(6)]
    res = analyze(L)
    if res is None:
        continue
    T, tps, tri, pts, sh = res
    if len(tps) != 1:
        continue
    tp = tps[0]
    if set(tp) != {0, 1, 2}:
        continue
    r = sum(1 for t in tri if len([x for x in t if x in tp]) >= 2)
    found[(r, sh)] += 1
    if r >= 6 and (r, sh) not in examples:
        examples[(r, sh)] = [list(x) for x in L]
print("samples with exactly one TP at lines (0,1,2):", sum(found.values()))
for k in sorted(found):
    print(k, found[k])
print("max r", max((k[0] for k in found), default=None))
for k, v in examples.items():
    print("EXAMPLE r,sh", k)
    for row in v: print("  ", row)
