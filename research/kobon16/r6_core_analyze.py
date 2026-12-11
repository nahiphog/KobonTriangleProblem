import sys, math
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from stats_exact import inter, crosses

def circle_pt(t):
    return ((1 - t*t) / (1 + t*t), 2*t / (1 + t*t))

def tangent(pt):
    return (pt[0], pt[1], F(-1))

def line_through(P, Q):
    x1, y1 = P; x2, y2 = Q
    return (y1 - y2, x2 - x1, x1*y2 - x2*y1)

def build(ts):
    pts = sorted([circle_pt(t) for t in ts], key=lambda p: math.atan2(float(p[1]), float(p[0])))
    T6 = [tangent(p) for p in pts]
    V = [inter(T6[i], T6[(i+1) % 6]) for i in range(6)]
    if any(v is None for v in V):
        return None, None, None, None
    P = inter(line_through(V[0], V[3]), line_through(V[1], V[4]))
    diags = [line_through(P, V[i]) for i in range(3)]
    return T6, diags, V, P

ts = [F(0), F(1,4), F(1,3), F(1,2), F(-3), F(-4)]
T6, diags, V, P = build(ts)
L = T6 + diags
n = 9
# points per line
lp = [[] for _ in range(n)]
for i, j in combinations(range(n), 2):
    Q = inter(L[i], L[j])
    if Q is None: continue
    for idx in (i, j):
        d = (-L[idx][1], L[idx][0])
        lp[idx].append((Q[0]*d[0] + Q[1]*d[1], Q))
for i in range(n):
    dd = {}
    for tt, Q in lp[i]:
        dd[Q] = tt
    lp[i] = sorted((tt, Q) for Q, tt in dd.items())
# usage
usage = {}
for i in range(n):
    for s in range(len(lp[i]) - 1):
        usage[(i, s)] = 0
for a, b, c in combinations(range(n), 3):
    A = inter(L[a], L[b]); B = inter(L[a], L[c]); C = inter(L[b], L[c])
    if A is None or B is None or C is None: continue
    area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
    if area == 0: continue
    if any(crosses(L[l], A, B, C) for l in range(n) if l not in (a, b, c)): continue
    for x, y, z in ((a, b, c), (b, a, c), (c, a, b)):
        Px = inter(L[x], L[y]); Py = inter(L[x], L[z])
        idx = []
        for Q in (Px, Py):
            for q, (t, R) in enumerate(lp[x]):
                if R == Q:
                    idx.append(q); break
        if len(idx) == 2 and abs(idx[0]-idx[1]) == 1:
            usage[(x, min(idx))] += 1

print("P", P, "V", V)
for i in range(6):
    seq = [usage[(i, s)] for s in range(len(lp[i]) - 1)]
    # hexagon side: segment between intersections with diagonals 6,7,8 that are not P
    # find positions of diagonal intersections
    pos = {}
    for q, (t, Q) in enumerate(lp[i]):
        for d in range(6, 9):
            if Q == inter(L[i], L[d]):
                pos[d] = q
    hexidx = None
    for d1, d2 in combinations(pos, 2):
        if abs(pos[d1]-pos[d2]) == 1 and P not in (lp[i][pos[d1]][1], lp[i][pos[d2]][1]):
            hexidx = min(pos[d1], pos[d2])
    print("line", i, "segments", seq, "hexside index", hexidx,
          "adjacent", (seq[hexidx-1] if hexidx and hexidx>0 else None,
                       seq[hexidx+1] if hexidx is not None and hexidx+1 < len(seq) else None))
print("total u", sum(1 for v in usage.values() if v == 0), "d", sum(1 for v in usage.values() if v >= 2))
