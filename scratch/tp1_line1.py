import json, math
import numpy as np
from itertools import combinations
from collections import defaultdict

d = json.load(open(r"research/kobon16/best72_tp1.json"))
L = [np.array(x, dtype=float) for x in d["lines"]]
m = 16

def inter(i, j):
    a, b = L[i], L[j]
    dd = a[0]*b[1]-a[1]*b[0]
    if abs(dd) < 1e-12: return None
    return np.array([(a[1]*b[2]-a[2]*b[1])/dd, (a[2]*b[0]-a[0]*b[2])/dd])

pts = {}
for i, j in combinations(range(m), 2):
    P = inter(i, j); pts[(i, j)] = P; pts[(j, i)] = P

order = {i: sorted([(round(pts[(i, j)][0], 8), round(pts[(i, j)][1], 8), j) for j in range(m) if j != i]) for i in range(m)}
pos = [dict() for _ in range(m)]
for i in range(m):
    blk = -1; last = None
    for x, y, j in order[i]:
        if (x, y) != last: blk += 1; last = (x, y)
        pos[i][j] = blk

tri = []
for a, b, c in combinations(range(m), 3):
    if abs(pos[a][b]-pos[a][c]) != 1: continue
    if abs(pos[b][a]-pos[b][c]) != 1: continue
    if abs(pos[c][a]-pos[c][b]) != 1: continue
    tri.append((a, b, c))

owner = defaultdict(list)
for t in tri:
    for a in t:
        o = [x for x in t if x != a]
        s1 = (round(pts[(a, o[0])][0], 8), round(pts[(a, o[0])][1], 8))
        s2 = (round(pts[(a, o[1])][0], 8), round(pts[(a, o[1])][1], 8))
        owner[(a, frozenset((s1, s2)))].append(t)

def sign(i, t):
    o = [x for x in t if x != i]
    V = pts[(o[0], o[1])]
    a, b, c = L[i]
    return np.sign(a*V[0] + b*V[1] + c)

for line in (1, 2):
    print("="*80)
    print("perfect line", line)
    arr = order[line]
    seginfo = []
    for k in range(len(arr)-1):
        v0 = (arr[k][0], arr[k][1]); v1 = (arr[k+1][0], arr[k+1][1])
        found = None
        for (ln, s), vv in owner.items():
            if ln == line and v0 in s and v1 in s:
                found = vv; break
        if found:
            t = found[0]
            sg = sign(line, t)
            seginfo.append((k, arr[k][2], arr[k+1][2], t, sg))
        else:
            seginfo.append((k, arr[k][2], arr[k+1][2], None, None))
    for s in seginfo: print("  seg", s)
    for k in range(len(seginfo)-1):
        if seginfo[k][4] is not None and seginfo[k+1][4] is not None and seginfo[k][4] == seginfo[k+1][4]:
            print("  SAME SIGN at vertex; crossing line", seginfo[k][2], "sign", seginfo[k][4])
            vx, vy = arr[k+1][0], arr[k+1][1]
            for (ln, s), vv in owner.items():
                if len(vv) > 1 and ln == seginfo[k][2]:
                    if any(abs(p[0]-vx) < 1e-7 and abs(p[1]-vy) < 1e-7 for p in s):
                        print("    shared segment on crossing line", ln, "endpoints", sorted(s),
                              "used by triangles", vv)
