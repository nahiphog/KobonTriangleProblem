import sys, math, itertools, time
from fractions import Fraction as F
sys.path.insert(0, r"research/kobon16")
from stats_exact import inter, crosses
from kobon import all_triangles

def circle_pt(t):
    return ((1 - t*t) / (1 + t*t), 2*t / (1 + t*t))

def tangent(pt):
    return (pt[0], pt[1], F(-1))

def line_through(P, Q):
    x1, y1 = P; x2, y2 = Q
    return (y1 - y2, x2 - x1, x1*y2 - x2*y1)

def core_from_points(pts):
    pts = sorted(pts, key=lambda p: math.atan2(float(p[1]), float(p[0])))
    T6 = [tangent(p) for p in pts]
    V = [inter(T6[i], T6[(i+1) % 6]) for i in range(6)]
    if any(v is None for v in V):
        return None, None
    P = inter(line_through(V[0], V[3]), line_through(V[1], V[4]))
    if P is None:
        return None, None
    diags = [line_through(P, V[i]) for i in range(3)]
    return T6 + diags, P

def r_at(L, P):
    cnt = 0
    for a, b, c in itertools.combinations(range(9), 3):
        A = inter(L[a], L[b]); B = inter(L[a], L[c]); C = inter(L[b], L[c])
        if A is None or B is None or C is None: continue
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if area == 0: continue
        if not any(Q == P for Q in (A, B, C)): continue
        if any(crosses(L[l], A, B, C) for l in range(9) if l not in (a, b, c)): continue
        cnt += 1
    return cnt

ts = [F(0), F(1,4), F(1,3), F(1,2), F(1), F(2), F(3), F(4),
      F(-1,4), F(-1,3), F(-1,2), F(-1), F(-2), F(-3), F(-4), F(1,5), F(-1,5)]
best = (-1, None)
t0 = time.time()
cnt = 0
for sub in itertools.combinations(ts, 6):
    pts = [circle_pt(t) for t in sub]
    L, P = core_from_points(pts)
    if L is None: continue
    T = len(all_triangles(L))
    if T > best[0]:
        r = r_at(L, P)
        if r == 6:
            best = (T, sub)
            print("core T", T, "r", r, "ts", sub, "elapsed", round(time.time()-t0, 1), flush=True)
    cnt += 1
print("tested", cnt, "best", best[0], best[1])
