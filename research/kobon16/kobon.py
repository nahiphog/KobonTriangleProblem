"""Exact Kobon triangle counter and subset sweeper.

Line representation: (a,b,c) integers for a*x + b*y + c = 0.
All geometry is exact (fractions.Fraction); no floating point.
"""
from fractions import Fraction
from itertools import combinations
import re


def parse_lean(path):
    text = open(path, encoding="utf-8").read()
    m = re.search(r"def lines : Array \(Line .\) := #\[(.*?)\n\]", text, re.S)
    if not m:
        raise ValueError("lines block not found in " + path)
    lines = [tuple(map(int, t)) for t in re.findall(r"⟨\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*⟩", m.group(1))]
    t = re.search(r"def triangles : List Triple := \[(.*?)\n\]", text, re.S)
    tris = []
    if t:
        tris = [tuple(map(int, x)) for x in re.findall(r"⟨\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*⟩", t.group(1))]
    return lines, tris


def intersect(L1, L2):
    a1, b1, c1 = L1
    a2, b2, c2 = L2
    D = a1 * b2 - a2 * b1
    if D == 0:
        return None
    x = Fraction(b1 * c2 - b2 * c1, D)
    y = Fraction(c1 * a2 - c2 * a1, D)
    return (x, y)


def side(L, P):
    a, b, c = L
    v = a * P[0] + b * P[1] + c
    return (v > 0) - (v < 0)


def crosses_interior(L, A, B, C):
    """True iff line L meets the open triangle ABC."""
    s = [side(L, A), side(L, B), side(L, C)]
    pos = any(x > 0 for x in s)
    neg = any(x < 0 for x in s)
    if pos and neg:
        return True
    # all weakly on one side: only a line through a vertex and the opposite
    # edge can still enter the interior, which the pos/neg test already caught;
    # a supporting line through one vertex does not enter.
    return False


def tri_geometry(lines, i, j, k):
    A = intersect(lines[i], lines[j])
    B = intersect(lines[i], lines[k])
    C = intersect(lines[j], lines[k])
    if A is None or B is None or C is None:
        return None
    if A == B or B == C or A == C:
        return None
    # non-collinear check (area != 0)
    area2 = (B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0])
    if area2 == 0:
        return None
    return A, B, C


def all_triangles(lines, verbose=False):
    """Return list of triples (i,j,k) that bound an empty triangle."""
    n = len(lines)
    out = []
    for i, j, k in combinations(range(n), 3):
        g = tri_geometry(lines, i, j, k)
        if g is None:
            continue
        A, B, C = g
        ok = True
        for l in range(n):
            if l in (i, j, k):
                continue
            if crosses_interior(lines[l], A, B, C):
                ok = False
                break
        if ok:
            out.append((i, j, k))
    if verbose:
        print(f"n={n}: found {len(out)} triangles")
    return out


def precompute_blockers(lines):
    """For every triple, return (triple_mask, blocker_mask) if it has positive
    area; blockers are lines crossing the open triangle."""
    n = len(lines)
    recs = []
    for i, j, k in combinations(range(n), 3):
        g = tri_geometry(lines, i, j, k)
        if g is None:
            continue
        A, B, C = g
        bm = 0
        for l in range(n):
            if l in (i, j, k):
                continue
            if crosses_interior(lines[l], A, B, C):
                bm |= (1 << l)
        recs.append(((1 << i) | (1 << j) | (1 << k), bm, (i, j, k)))
    return recs


def count_subset(recs, S):
    c = 0
    for tm, bm, _ in recs:
        if (tm & S) == tm and (bm & S) == 0:
            c += 1
    return c


def sweep(lines, k=16, top=10):
    n = len(lines)
    recs = precompute_blockers(lines)
    best = []
    total = 0
    from math import comb
    for S in range(1 << n):
        if bin(S).count("1") != k:
            continue
        total += 1
        c = count_subset(recs, S)
        best.append((c, S))
    best.sort(reverse=True)
    # dedupe by count, keep examples
    out = []
    seen = set()
    for c, S in best:
        if c in seen:
            continue
        seen.add(c)
        out.append((c, [i for i in range(n) if S >> i & 1]))
        if len(out) >= top:
            break
    return total, out, best[0][0]
