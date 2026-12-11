"""Which lines have no unused segment, and how many such lines can meet at a
triple point?  Exact rational arithmetic."""
import sys
from fractions import Fraction
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from stats_exact import inter, crosses


def segment_usage(lines):
    lines = [tuple(Fraction(x) for x in L) for L in lines]
    n = len(lines)
    pts = {}
    for i, j in combinations(range(n), 2):
        P = inter(lines[i], lines[j])
        if P is not None:
            pts.setdefault(P, set()).update((i, j))
    line_pts = [[] for _ in range(n)]
    for P in pts:
        for i in range(n):
            if lines[i][0]*P[0] + lines[i][1]*P[1] + lines[i][2] == 0:
                d = (-lines[i][1], lines[i][0])
                line_pts[i].append((P[0]*d[0] + P[1]*d[1], P))
    for i in range(n):
        line_pts[i].sort()
    usage = {}
    nseg = {}
    for i in range(n):
        nseg[i] = max(0, len(line_pts[i]) - 1)
        for s in range(nseg[i]):
            usage[(i, s)] = 0
    tris = 0
    for i, j, k in combinations(range(n), 3):
        A = inter(lines[i], lines[j]); B = inter(lines[i], lines[k]); C = inter(lines[j], lines[k])
        if A is None or B is None or C is None:
            continue
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if area == 0:
            continue
        if any(crosses(lines[l], A, B, C) for l in range(n) if l not in (i, j, k)):
            continue
        tris += 1
        for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
            Pa = inter(lines[a], lines[b]); Pb = inter(lines[a], lines[c])
            idx = []
            for P in (Pa, Pb):
                for q, (t, Q) in enumerate(line_pts[a]):
                    if Q == P:
                        idx.append(q); break
            if len(idx) == 2 and abs(idx[0]-idx[1]) == 1:
                usage[(a, min(idx))] += 1
    has_unused = []
    for i in range(n):
        has_unused.append(any(usage[(i, s)] == 0 for s in range(nseg[i])))
    return tris, has_unused, pts, lines


def triple_points(pts, lines):
    out = []
    for P, ls in pts.items():
        if len(ls) >= 3:
            out.append((P, sorted(ls)))
    return out


if __name__ == "__main__":
    for path in sys.argv[1:]:
        lines, _ = parse_lean(path)
        T, hu, pts, L = segment_usage(lines)
        tps = triple_points(pts, L)
        worst = 0
        detail = []
        for P, ls in tps:
            missing = sum(1 for i in ls if not hu[i])
            worst = max(worst, missing)
            detail.append((len(ls), missing, sum(1 for i in ls if hu[i])))
        print(path.split("\\")[-1], "T", T, "triple points", len(tps),
              "lines without unused", sum(1 for x in hu if not x), "/", len(hu),
              "max missing at a multiple point", worst)
