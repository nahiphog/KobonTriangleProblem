import sys, math
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, candidates, inter, crosses

def core():
    L = []
    for th in (0, 60, 120):
        nn = math.radians(th + 90)
        L.append((math.cos(nn), math.sin(nn), 0.0))
    for th in (30, 90, 150, 210, 270, 330):
        nn = math.radians(th)
        L.append((math.cos(nn), math.sin(nn), -1.0))
    return L

def r_at_P(L):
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

L = core()
T0 = len(base_triangles(L))
print("core T", T0, "r", r_at_P(L), flush=True)
cands, nv = candidates(L, n_angles=6, min_eps=1e-3)
print("candidates", len(cands), "vertices", nv, flush=True)
best = (-1, None)
hist = {}
for m, b in cands:
    arr = L + [(m, -1.0, b)]
    T = len(base_triangles(arr))
    gain = T - T0
    hist[gain] = hist.get(gain, 0) + 1
    if gain > best[0] and r_at_P(arr) == 6:
        best = (gain, (m, b), T)
print("max gain preserving r=6:", best)
print("gain histogram", sorted(hist.items(), reverse=True)[:15])
