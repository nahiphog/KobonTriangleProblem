import sys, math, random, time
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, inter, crosses

def core(ds):
    L = []
    for th in (0, 60, 120):
        nn = math.radians(th + 90)
        L.append((math.cos(nn), math.sin(nn), 0.0))
    for th, d in zip((30, 90, 150, 210, 270, 330), ds):
        nn = math.radians(th)
        L.append((math.cos(nn), math.sin(nn), -d))
    return L

def r_at_P(L):
    P = (0.0, 0.0)
    cnt = 0
    for a, b, c in combinations(range(len(L)), 3):
        A = inter(L[a], L[b]); B = inter(L[a], L[c]); C = inter(L[b], L[c])
        if A is None or B is None or C is None:
            continue
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if abs(area) < 1e-9:
            continue
        if not any(abs(V[0]) < 1e-7 and abs(V[1]) < 1e-7 for V in (A, B, C)):
            continue
        if any(crosses(L[l], A, B, C) for l in range(len(L)) if l not in (a, b, c)):
            continue
        cnt += 1
    return cnt

random.seed(3)
best = (-1, None)
t0 = time.time()
for trial in range(4000):
    ds = [random.uniform(0.97, 1.03) for _ in range(6)]
    L = core(ds)
    T = len(base_triangles(L))
    if T >= best[0]:
        r = r_at_P(L)
        if r == 6:
            best = (T, (ds, r))
            print("core T", T, "r", r, "ds", [round(x, 3) for x in ds], flush=True)
print("best", best[0], best[1][1] if best[1] else None)


