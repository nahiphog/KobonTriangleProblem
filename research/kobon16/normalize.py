from fractions import Fraction
from itertools import combinations
import math


def exact_inter(L1, L2):
    a1, b1, c1 = L1
    a2, b2, c2 = L2
    D = a1 * b2 - a2 * b1
    if D == 0:
        return None
    return (Fraction(b1 * c2 - b2 * c1, D), Fraction(c1 * a2 - c2 * a1, D))


def normalize_lines(lines):
    """Translate to the centre of the vertex bounding box and scale to O(1)."""
    lines = [tuple(Fraction(x) for x in L) for L in lines]
    pts = []
    for i, j in combinations(range(len(lines)), 2):
        p = exact_inter(lines[i], lines[j])
        if p is not None:
            pts.append(p)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    minx, maxx = min(xs), max(xs); miny, maxy = min(ys), max(ys)
    cx = (minx + maxx) / 2; cy = (miny + maxy) / 2
    D = max(maxx - minx, maxy - miny)
    if D == 0:
        D = 1
    out = []
    for a, b, c in lines:
        A = float(Fraction(a) * D)
        B = float(Fraction(b) * D)
        C = float(Fraction(c) + Fraction(a) * cx + Fraction(b) * cy)
        n = math.hypot(A, B)
        if n == 0:
            out.append((A, B, C))
        else:
            out.append((A / n, B / n, C / n))
    return out, (float(cx), float(cy), float(D))
