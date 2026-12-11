import sys, math, random, time
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, inter, crosses

def tangents(angles):
    return [(math.cos(t), math.sin(t), -1.0) for t in angles]

def line_through(P, Q):
    # line through two points
    (x1, y1), (x2, y2) = P, Q
    a = y1 - y2; b = x2 - x1; c = x1*y2 - x2*y1
    n = math.hypot(a, b)
    return (a/n, b/n, c/n)

def core_from_angles(angles):
    T6 = tangents(angles)
    # vertices of the tangential hexagon
    V = []
    for i in range(6):
        V.append(inter(T6[i], T6[(i+1) % 6]))
    # Brianchon point: intersection of diagonals v0v3 and v1v4
    d1 = line_through(V[0], V[3])
    d2 = line_through(V[1], V[4])
    P = inter(d1, d2)
    if P is None:
        return None, None
    # three diagonals through P and v0, v1, v2 (should be the three main diagonals)
    diags = [line_through(P, V[i]) for i in range(3)]
    L = T6 + diags
    return L, P

def r_at(L, P):
    cnt = 0
    for a, b, c in combinations(range(len(L)), 3):
        A = inter(L[a], L[b]); B = inter(L[a], L[c]); C = inter(L[b], L[c])
        if A is None or B is None or C is None:
            continue
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if abs(area) < 1e-9:
            continue
        if not any(abs(V[0]-P[0]) < 1e-6 and abs(V[1]-P[1]) < 1e-6 for V in (A, B, C)):
            continue
        if any(crosses(L[l], A, B, C) for l in range(len(L)) if l not in (a, b, c)):
            continue
        cnt += 1
    return cnt

random.seed(17)
best = (-1, None)
t0 = time.time()
for trial in range(20000):
    # six angles on the circle, sorted, with a minimum gap
    angs = sorted(random.uniform(0, 2*math.pi) for _ in range(6))
    gaps = [(angs[(i+1) % 6] - angs[i]) % (2*math.pi) for i in range(6)]
    if min(gaps) < 0.15:
        continue
    L, P = core_from_angles(angs)
    if L is None:
        continue
    T = len(base_triangles(L))
    if T > best[0]:
        r = r_at(L, P)
        if r == 6:
            best = (T, (angs, L, P))
            print("core T", T, "r", r, "elapsed", round(time.time()-t0, 1), flush=True)
print("best", best[0])
if best[1]:
    import json
    json.dump({"T": best[0], "lines": best[1][1]}, open(r"research/kobon16/r6_best_core.json", "w"))
