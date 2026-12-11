"""Local search for three shared segments at one triple point.

Three lines A,B,C through P. Host rays A+,B+,C+ (one per line). For each host ray
there are two triangles, one on each side of the host line, sharing the segment
[P,Q]. If all six are empty among the six lines, the sector pairs of the three
shared segments partition the six sectors -- the only way to get sh = 3.

We sample D_A, D_B, D_C (lines through points on the host rays) and count how
many of the six triangles are empty with respect to the six lines.
"""
import numpy as np

P = np.array([0.0, 0.0])
A = np.array([0.0, 1.0, 0.0])      # y = 0
B = np.array([np.sqrt(3)/2, -0.5, 0.0])  # line at 60 deg: y = sqrt(3) x  ->  sqrt3 x - y = 0
C = np.array([np.sqrt(3)/2, 0.5, 0.0])   # line at -60 deg: y = -sqrt3 x -> sqrt3 x + y = 0

def line_through(pt, ang):
    d = np.array([np.cos(ang), np.sin(ang)])
    n = np.array([-d[1], d[0]])
    return np.array([n[0], n[1], -n @ pt])

def inter(L1, L2):
    M = np.array([[L1[0], L1[1]], [L2[0], L2[1]]])
    if abs(np.linalg.det(M)) < 1e-12:
        return None
    return np.linalg.solve(M, -np.array([L1[2], L2[2]]))

def cross_interior(L, V):
    s = [L[0]*v[0] + L[1]*v[1] + L[2] for v in V]
    return min(s) < -1e-9 and max(s) > 1e-9

def tri_empty(lines, tri):
    V = []
    for a, b in ((0,1),(0,2),(1,2)):
        q = inter(lines[tri[a]], lines[tri[b]])
        if q is None: return False
        V.append(q)
    for idx, L in enumerate(lines):
        if idx in tri: continue
        if cross_interior(L, V): return False
    return True

rng = np.random.default_rng(1)
best = 0
best_params = None
for it in range(200000):
    a = rng.uniform(0.2, 2.0); thA = rng.uniform(0, 2*np.pi)
    b = rng.uniform(0.2, 2.0); thB = rng.uniform(0, 2*np.pi)
    c = rng.uniform(0.2, 2.0); thC = rng.uniform(0, 2*np.pi)
    # points on the host rays
    pa = np.array([a, 0.0])
    pb = b*np.array([np.cos(np.pi/3), np.sin(np.pi/3)])
    pc = c*np.array([np.cos(-np.pi/3), np.sin(-np.pi/3)])
    DA = line_through(pa, thA); DB = line_through(pb, thB); DC = line_through(pc, thC)
    lines = [A, B, C, DA, DB, DC]
    tris = [(0,1,3),(0,2,3),(1,0,4),(1,2,4),(2,0,5),(2,1,5)]
    # require each D to intersect its host line at the sampled point and not pass near P
    if min(abs(np.array([L[2] for L in [DA,DB,DC]]))) < 1e-6:
        continue
    cnt = sum(tri_empty(lines, t) for t in tris)
    if cnt > best:
        best = cnt
        best_params = (a, thA, b, thB, c, thC)
        print("best", best, best_params, flush=True)
    if best == 6:
        print("FOUND sh=3 candidate", best_params)
        break
print("final best", best, best_params)
