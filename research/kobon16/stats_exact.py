"""Exact segment statistics for small arrangements (Fractions)."""
from fractions import Fraction
from itertools import combinations
import sys


def inter(L1, L2):
    a1, b1, c1 = L1
    a2, b2, c2 = L2
    D = a1 * b2 - a2 * b1
    if D == 0:
        return None
    return (Fraction(b1 * c2 - b2 * c1, D), Fraction(c1 * a2 - c2 * a1, D))


def sign(v):
    return (v > 0) - (v < 0)


def crosses(L, A, B, C):
    s = (sign(L[0]*A[0]+L[1]*A[1]+L[2]), sign(L[0]*B[0]+L[1]*B[1]+L[2]), sign(L[0]*C[0]+L[1]*C[1]+L[2]))
    return max(s) > 0 and min(s) < 0


def stats_exact(lines):
    lines = [tuple(Fraction(x) for x in L) for L in lines]
    n = len(lines)
    # vertices by multiplicity
    pts = {}
    for i, j in combinations(range(n), 2):
        P = inter(lines[i], lines[j])
        if P is not None:
            pts.setdefault(P, set()).add((i, j))
    # multiplicity: number of lines through P
    mult = {}
    for P, pairs in pts.items():
        ls = set()
        for i, j in pairs:
            ls.add(i); ls.add(j)
        mult[P] = len(ls)
    # points per line
    line_pts = [[] for _ in range(n)]
    for P in pts:
        for i in range(n):
            if lines[i][0]*P[0] + lines[i][1]*P[1] + lines[i][2] == 0:
                d = (-lines[i][1], lines[i][0])
                t = P[0]*d[0] + P[1]*d[1]
                line_pts[i].append((t, P))
    for i in range(n):
        line_pts[i].sort()
    segs = {}
    for i in range(n):
        for s in range(len(line_pts[i]) - 1):
            segs[(i, s)] = 0
    tris = []
    for i, j, k in combinations(range(n), 3):
        A = inter(lines[i], lines[j]); B = inter(lines[i], lines[k]); C = inter(lines[j], lines[k])
        if A is None or B is None or C is None:
            continue
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if area == 0:
            continue
        if any(crosses(lines[l], A, B, C) for l in range(n) if l not in (i, j, k)):
            continue
        tris.append((i, j, k))
        for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
            Pa = inter(lines[a], lines[b]); Pb = inter(lines[a], lines[c])
            idx = []
            for P in (Pa, Pb):
                for q, (t, Q) in enumerate(line_pts[a]):
                    if Q == P:
                        idx.append(q); break
            if len(idx) != 2 or abs(idx[0]-idx[1]) != 1:
                continue
            segs[(a, min(idx))] += 1
    u = sum(1 for v in segs.values() if v == 0)
    d = sum(1 for v in segs.values() if v >= 2)
    t3 = sum(1 for m in mult.values() if m == 3)
    t4 = sum(1 for m in mult.values() if m == 4)
    E = len(segs)
    w = n*(n-2) - 3*len(tris)
    return {"n": n, "T": len(tris), "E": E, "u": u, "d": d, "t3": t3, "t4": t4, "w": w}


if __name__ == "__main__":
    import os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from kobon import parse_lean
    for path in sys.argv[1:]:
        lines, _ = parse_lean(path)
        print(path, stats_exact(lines))
