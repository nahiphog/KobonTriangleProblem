"""Geometric search for sh = 3 on the combinatorially feasible host pattern.

Cyclic order of rays: A+ (0), B+ (60), C+ (120), A- (180), B- (240), C- (300).
Feasible host triples from sh3_combinatorial.py: (A+,B-,C+) and (A-,B+,C-).

For hosts (A+,B-,C+) the six triangles are:
  (A,C,D_A) in sector (C-,A+), (A,B,D_A) in (A+,B+),
  (A,B,D_B) in (A-,B-),     (B,C,D_B) in (B-,C-),
  (B,C,D_C) in (B+,C+),     (A,C,D_C) in (C+,A-).
"""
import sys
import numpy as np

P = np.array([0.0, 0.0])


def line_through(pt, ang):
    d = np.array([np.cos(ang), np.sin(ang)])
    n = np.array([-d[1], d[0]])
    return np.array([n[0], n[1], -n @ pt])


A = np.array([0.0, 1.0, 0.0])                       # y = 0, A+ direction 0
B = np.array([np.sqrt(3) / 2, -0.5, 0.0])           # y = sqrt3 x, B+ at 60
C = np.array([np.sqrt(3) / 2, 0.5, 0.0])            # y = -sqrt3 x, C+ at 120

TRI = [(0, 2, 3), (0, 1, 3), (0, 1, 5), (1, 2, 5), (1, 2, 4), (0, 2, 4)]
# 0=A 1=B 2=C 3=D_A 4=D_C 5=D_B ; order chosen to match the six triangles above


def inter(L1, L2):
    M = np.array([[L1[0], L1[1]], [L2[0], L2[1]]])
    if abs(np.linalg.det(M)) < 1e-12:
        return None
    return np.linalg.solve(M, -np.array([L1[2], L2[2]]))


def cross_interior(L, V):
    s = [L[0] * v[0] + L[1] * v[1] + L[2] for v in V]
    return min(s) < -1e-9 and max(s) > 1e-9


def tri_empty(lines, tri):
    V = []
    for a, b in ((0, 1), (0, 2), (1, 2)):
        q = inter(lines[tri[a]], lines[tri[b]])
        if q is None:
            return False
        V.append(q)
    for idx, L in enumerate(lines):
        if idx in tri:
            continue
        if cross_interior(L, V):
            return False
    return True


rng = np.random.default_rng(7)
best = 0
bestp = None
N = 400000
for it in range(N):
    a = rng.uniform(0.2, 2.0); thA = rng.uniform(0, 2 * np.pi)
    b = rng.uniform(0.2, 2.0); thB = rng.uniform(0, 2 * np.pi)
    c = rng.uniform(0.2, 2.0); thC = rng.uniform(0, 2 * np.pi)
    pa = np.array([a, 0.0])
    pb = b * np.array([np.cos(4 * np.pi / 3), np.sin(4 * np.pi / 3)])   # B- at 240
    pc = c * np.array([np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)])   # C+ at 120
    DA = line_through(pa, thA); DB = line_through(pb, thB); DC = line_through(pc, thC)
    lines = [A, B, C, DA, DC, DB]
    if min(abs(DA[2]), abs(DB[2]), abs(DC[2])) < 1e-6:
        continue
    cnt = sum(tri_empty(lines, t) for t in TRI)
    if cnt > best:
        best = cnt
        bestp = (a, thA, b, thB, c, thC)
        print("best", best, bestp, flush=True)
        sys.stdout.flush()
    if best == 6:
        print("FOUND 6/6", bestp)
        break

print("final", best, bestp)
if best == 6:
    a, thA, b, thB, c, thC = bestp
    pa = np.array([a, 0.0])
    pb = b * np.array([np.cos(4 * np.pi / 3), np.sin(4 * np.pi / 3)])
    pc = c * np.array([np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)])
    for nm, L in (("DA", line_through(pa, thA)), ("DB", line_through(pb, thB)),
                  ("DC", line_through(pc, thC))):
        print(nm, repr(L.tolist()))
