"""Fast variant: only consecutive intersections along the new line can form
triangles with it, so gain <= n-2 and the per-candidate cost drops ~6x."""
import math, sys
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import inter, crosses, base_triangles


def count_fast(lines, tri_pts, m, b, need=None):
    n = len(lines)
    L = (m, -1.0, b)
    xs = []
    for idx, (a, bb, c) in enumerate(lines):
        den = a + bb * m
        if abs(den) < 1e-12:
            return None
        x = -(bb * b + c) / den
        xs.append((x, idx, m * x + b))
    xs.sort()
    lost = 0
    for (A, B, C) in tri_pts:
        if crosses(L, A, B, C):
            lost += 1
    gained = 0
    for t in range(n - 1):
        x1, i, y1 = xs[t]
        x2, j, y2 = xs[t + 1]
        R = inter(lines[i], lines[j])
        if R is None:
            continue
        ok = True
        for k in range(n):
            if k == i or k == j:
                continue
            if crosses(lines[k], (x1, y1), (x2, y2), R):
                ok = False
                break
        if ok:
            gained += 1
            if need is not None and len(tri_pts) - lost + gained >= need:
                return len(tri_pts) - lost + gained
    return len(tri_pts) - lost + gained
