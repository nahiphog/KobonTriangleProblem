import sys, math, random, time
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, candidates, inter, crosses
from r6_gain import core, r_at_P

def transform(lines, M):
    Minv = np.linalg.inv(M)
    T = Minv.T
    out = []
    for l in lines:
        v = T @ np.array(l)
        n = math.hypot(v[0], v[1])
        if n < 1e-12:
            return None
        out.append(tuple(v / n))
    return out

def six_triangles(L, P):
    six = []
    for a, b, c in combinations(range(9), 3):
        A = inter(L[a], L[b]); B = inter(L[a], L[c]); C = inter(L[b], L[c])
        if A is None or B is None or C is None:
            continue
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if abs(area) < 1e-9:
            continue
        if not any(abs(V[0]-P[0]) < 1e-6 and abs(V[1]-P[1]) < 1e-6 for V in (A, B, C)):
            continue
        if any(crosses(L[l], A, B, C) for l in range(9) if l not in (a, b, c)):
            continue
        six.append((A, B, C))
    return six

def run(L0, P, beam=5):
    six = six_triangles(L0, P)
    if len(six) != 6:
        return None
    def preserves(m, b):
        new = (m, -1.0, b)
        return all(not crosses(new, A, B, C) for (A, B, C) in six)
    def sig(L):
        return tuple(sorted((round(a, 6), round(b, 6), round(c, 6)) for a, b, c in L))
    states = [(len(base_triangles(L0)), L0)]
    for step in range(7):
        pool = []
        for score, L in states:
            cands, _ = candidates(L, n_angles=6, min_eps=1e-3)
            for m, b in cands:
                if preserves(m, b):
                    arr = L + [(m, -1.0, b)]
                    pool.append((len(base_triangles(arr)), arr))
        pool.sort(key=lambda x: -x[0])
        seen = set(); keep = []
        for s, L in pool:
            k = sig(L)
            if k in seen:
                continue
            seen.add(k); keep.append((s, L))
            if len(keep) >= beam:
                break
        states = keep
    return states[0][0] if states else None

random.seed(5)
for trial in range(3):
    M = np.eye(3) + np.array([[random.uniform(-0.3, 0.3) for _ in range(3)] for _ in range(3)])
    if abs(np.linalg.det(M)) < 0.2:
        continue
    L = transform(core(), M)
    if L is None:
        continue
    P = (M[0][2]/M[2][2], M[1][2]/M[2][2])
    print("trial", trial, "core T", len(base_triangles(L)), "six", len(six_triangles(L,P)), flush=True)
    print("  best16", run(L, P), flush=True)
