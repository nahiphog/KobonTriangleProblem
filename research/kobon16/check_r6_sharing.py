"""Exact check of Lemma 2 (shared sector pairs) on the r = 6 core.

Reads r6_exact_best8.json, rebuilds the arrangement over Q, and reports:
  * all triple points and their number,
  * T, S (bounded segments), used, sh,
  * at every triple point: number r of triangular sectors, the six sector
    triangles when r = 6, and the shared segments incident to the point.

Run:  python check_r6_sharing.py
"""
import json
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict
import math

import os
path = "r6_exact_best8.json" if os.path.exists("r6_exact_best8.json") else r"research/kobon16/r6_exact_best8.json"
d = json.load(open(path))
L = [tuple(F(x) for x in t) for t in d["lines"]]
m = len(L)

def inter(i, j):
    a, b = L[i], L[j]
    dd = a[0] * b[1] - a[1] * b[0]
    if dd == 0:
        return None
    return ((a[1] * b[2] - a[2] * b[1]) / dd,
            (a[2] * b[0] - a[0] * b[2]) / dd)

pts = {}
for i, j in combinations(range(m), 2):
    P = inter(i, j)
    if P is not None:
        pts[(i, j)] = P
        pts[(j, i)] = P

# triple points
tps = []
for a, b, c in combinations(range(m), 3):
    if (a, b) in pts and (a, c) in pts and pts[(a, b)] == pts[(a, c)]:
        tps.append((a, b, c))
print("lines", m, "triple points", len(tps))

# order of vertices along each line, blocks
per = {}
for i in range(m):
    per[i] = sorted([(pts[(i, j)], j) for j in range(m) if j != i and (i, j) in pts])
pos = [dict() for _ in range(m)]
for i in range(m):
    blk = -1
    last = None
    for P, j in per[i]:
        if P != last:
            blk += 1
            last = P
        pos[i][j] = blk

# triangles
tri = []
for a, b, c in combinations(range(m), 3):
    if b not in pos[a] or c not in pos[a]:
        continue
    if a not in pos[b] or c not in pos[b]:
        continue
    if a not in pos[c] or b not in pos[c]:
        continue
    if abs(pos[a][b] - pos[a][c]) != 1:
        continue
    if abs(pos[b][a] - pos[b][c]) != 1:
        continue
    if abs(pos[c][a] - pos[c][b]) != 1:
        continue
    tri.append((a, b, c))
print("T =", len(tri))

# bounded segments
segs = set()
for i in range(m):
    uniq = []
    for P, j in per[i]:
        if not uniq or uniq[-1] != P:
            uniq.append(P)
    for k in range(len(uniq) - 1):
        segs.add((i, frozenset((uniq[k], uniq[k + 1]))))
print("bounded segments S =", len(segs))

# ownership of triangle sides
owner = defaultdict(list)
for t in tri:
    for a in t:
        o = [x for x in t if x != a]
        owner[(a, frozenset((pts[(a, o[0])], pts[(a, o[1])])))].append(t)
shared = [(k, v) for k, v in owner.items() if len(v) > 1]
used = len(owner)
print("used =", used, "  shared sh =", len(shared))
print("check 3T = used + sh:", 3 * len(tri) == used + len(shared))

# sector data at each triple point
def sector_of(P, pt, rays):
    """Index of the ray closest in direction to pt-P (0..5)."""
    ang = math.atan2(float(pt[1] - P[1]), float(pt[0] - P[0])) % (2 * math.pi)
    best, bi = 9e9, -1
    for k, (a, l, sgn) in enumerate(rays):
        dd = abs((ang - a + math.pi) % (2 * math.pi) - math.pi)
        if dd < best:
            best, bi = dd, k
    return bi

for tp in tps:
    P = pts[(tp[0], tp[1])]
    # the six ray angles at P
    rays = []
    for l in tp:
        a, b, c = L[l]
        dirv = (-b, a)
        base = math.atan2(float(dirv[1]), float(dirv[0])) % (2 * math.pi)
        rays.append((base, l, '+'))
        rays.append(((base + math.pi) % (2 * math.pi), l, '-'))
    rays.sort()
    # sector triangles: triangles containing two of the three lines
    sect = []
    bad = 0
    for t in tri:
        common = [x for x in t if x in tp]
        if len(common) >= 2:
            others = [x for x in t if x not in tp]
            if len(others) != 1:
                continue
            V = [pts[(x, others[0])] for x in common]
            k = sector_of(P, V[0], rays)
            k2 = sector_of(P, V[1], rays)
            if (k2 - k) % 6 == 1:
                s = k
            elif (k - k2) % 6 == 1:
                s = k2
            else:
                bad += 1
                continue
            sect.append((s, t))
    r = len(set(s for s, t in sect))
    # shared segments at P
    shP = [(k, v) for k, v in shared if P in k[1]]
    print("\ntriple point", tp, "P =", P, " r =", r, " shared at P =", len(shP), "bad =", bad)
    if r == 6:
        print("  sector triangles:", sorted((s, t) for s, t in sect))
        for (i, s), v in shP:
            print("  shared on line", i, "endpoints", sorted(tuple(x) for x in s), "used by", v)
