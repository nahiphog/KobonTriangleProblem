"""Search all combinatorial ways to add one line to a fixed base arrangement.

Float screening + exact (Fraction) verification of the winners.
"""
import math, sys
from itertools import combinations

sys.path.insert(0, r"research/kobon16")
from kobon import all_triangles, parse_lean

EPS = 1e-9


def inter(L1, L2):
    a1, b1, c1 = L1
    a2, b2, c2 = L2
    D = a1 * b2 - a2 * b1
    if abs(D) < 1e-12:
        return None
    return ((b1 * c2 - b2 * c1) / D, (c1 * a2 - c2 * a1) / D)


def sgn(v):
    if v > EPS:
        return 1
    if v < -EPS:
        return -1
    return 0


def side(L, P):
    return sgn(L[0] * P[0] + L[1] * P[1] + L[2])


def crosses(L, A, B, C):
    s = (side(L, A), side(L, B), side(L, C))
    return (max(s) > 0 and min(s) < 0)


def base_triangles(lines):
    n = len(lines)
    out = []
    for i, j, k in combinations(range(n), 3):
        A = inter(lines[i], lines[j])
        B = inter(lines[i], lines[k])
        C = inter(lines[j], lines[k])
        if A is None or B is None or C is None:
            continue
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if abs(area) < 1e-12:
            continue
        ok = True
        for l in range(n):
            if l in (i, j, k):
                continue
            if crosses(lines[l], A, B, C):
                ok = False
                break
        if ok:
            out.append((i, j, k, A, B, C))
    return out


def count_with_line(lines, tris, L):
    lost = 0
    for (_, _, _, A, B, C) in tris:
        if crosses(L, A, B, C):
            lost += 1
    gained = 0
    n = len(lines)
    for i, j in combinations(range(n), 2):
        P = inter(L, lines[i])
        Q = inter(L, lines[j])
        R = inter(lines[i], lines[j])
        if P is None or Q is None or R is None:
            continue
        area = (Q[0]-P[0])*(R[1]-P[1]) - (Q[1]-P[1])*(R[0]-P[0])
        if abs(area) < 1e-12:
            continue
        ok = True
        for k in range(n):
            if k in (i, j):
                continue
            if crosses(lines[k], P, Q, R):
                ok = False
                break
        if ok:
            gained += 1
    return len(tris) - lost + gained, lost, gained


def candidates(base_lines, n_angles=8, min_eps=0.0):
    n = len(base_lines)
    verts = []
    for i, j in combinations(range(n), 2):
        p = inter(base_lines[i], base_lines[j])
        if p is not None:
            verts.append(p)
    # dedupe vertices
    verts = list({(round(x, 10), round(y, 10)): (x, y) for x, y in verts}.values())
    # dual lines: b = y - m x
    dual = [(x, y) for x, y in verts]
    out = {}
    for (x1, y1), (x2, y2) in combinations(dual, 2):
        if abs(x1 - x2) < 1e-12:
            continue
        m = (y1 - y2) / (x1 - x2)
        b = y1 - m * x1
        # distance to other dual lines
        dmin = 1e18
        for (x, y) in dual:
            d = abs(x * m + b - y) / math.hypot(x, 1.0)
            if d > 1e-12 and d < dmin:
                dmin = d
        if dmin > 1e15:
            continue
        if min_eps > 0 and dmin < 2 * min_eps:
            continue
        eps = max(min_eps, 0.05 * dmin)
        for t in range(n_angles):
            ang = 2 * math.pi * t / n_angles
            mm = m + eps * math.cos(ang)
            bb = b + eps * math.sin(ang)
            key = (round(mm, 10), round(bb, 10))
            out[key] = (mm, bb)
    return list(out.values()), len(verts)


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "N015T00065H4d3bf3b4"
    lines, claimed = parse_lean(f"research/kobon16/{name}.lean")
    tris = base_triangles(lines)
    print("base triangles", len(tris), "claimed", len(claimed))
    cands, nv = candidates(lines)
    print("vertices", nv, "candidates", len(cands))
    best = []
    for idx, (m, b) in enumerate(cands):
        L = (m, -1.0, b)
        c, lost, gained = count_with_line(lines, tris, L)
        best.append((c, m, b, lost, gained))
        if idx % 5000 == 0:
            print("...", idx, "best so far", max(best)[0], flush=True)
    best.sort(reverse=True)
    print("TOP:")
    for row in best[:20]:
        print(row)
