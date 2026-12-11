"""Simultaneous-emptiness test for the two triangles sharing ray B+ in the
alternating sh = 3 pattern (hosts A+, B-, C+).

T2 = (A,B,D_A) in sector (A+,B+); T5 = (B,C,D_C) in sector (B+,C+).
The ordering argument in proof_sh2.md predicts they are never both empty.
"""
import numpy as np

A = np.array([0.0, 1.0, 0.0])
B = np.array([np.sqrt(3) / 2, -0.5, 0.0])
C = np.array([np.sqrt(3) / 2, 0.5, 0.0])


def lt(pt, ang):
    d = np.array([np.cos(ang), np.sin(ang)])
    n = np.array([-d[1], d[0]])
    return np.array([n[0], n[1], -n @ pt])


def inter(L1, L2):
    M = np.array([[L1[0], L1[1]], [L2[0], L2[1]]])
    if abs(np.linalg.det(M)) < 1e-12:
        return None
    return np.linalg.solve(M, -np.array([L1[2], L2[2]]))


def cross(L, V):
    s = [L[0] * v[0] + L[1] * v[1] + L[2] for v in V]
    return min(s) < -1e-9 and max(s) > 1e-9


def empty(lines, tri):
    V = []
    for a, b in ((0, 1), (0, 2), (1, 2)):
        q = inter(lines[tri[a]], lines[tri[b]])
        if q is None:
            return False
        V.append(q)
    for i, L in enumerate(lines):
        if i in tri:
            continue
        if cross(L, V):
            return False
    return True


rng = np.random.default_rng(3)
T2 = (0, 1, 3)   # (A,B,D_A)
T5 = (1, 2, 4)   # (B,C,D_C); line order A,B,C,DA,DC,DB
both = 0
n = 30000
for _ in range(n):
    a = rng.uniform(0.2, 2.0); thA = rng.uniform(0, 2 * np.pi)
    b = rng.uniform(0.2, 2.0); thB = rng.uniform(0, 2 * np.pi)
    c = rng.uniform(0.2, 2.0); thC = rng.uniform(0, 2 * np.pi)
    pb = b * np.array([np.cos(4 * np.pi / 3), np.sin(4 * np.pi / 3)])
    pc = c * np.array([np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)])
    DA = lt(np.array([a, 0.0]), thA); DB = lt(pb, thB); DC = lt(pc, thC)
    lines = [A, B, C, DA, DC, DB]
    if empty(lines, T2) and empty(lines, T5):
        both += 1
print("samples", n, "both T2,T5 empty:", both)
