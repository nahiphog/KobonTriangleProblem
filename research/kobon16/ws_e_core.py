"""WS-E adversarial search: fast T/tp/sh evaluator for m-line arrangements.

Definitions (matching r_sh_census.py / hight_small.py):
  T  = number of triangular cells (3 lines pairwise adjacent along the cell)
  tp = number of triple points (3 lines concurrent)
  sh = number of segments used as a side by >= 2 triangles ("shared segments")
"""
import math
from itertools import combinations
from collections import defaultdict

RD = 7  # rounding digits for coincident-point identification


def normalize(L):
    out = []
    for l in L:
        a, b, c = float(l[0]), float(l[1]), float(l[2])
        n = math.hypot(a, b)
        if n < 1e-12:
            return None
        out.append([a / n, b / n, c / n])
    return out


def analyze(L, want_sh=True):
    """Return (T, tp, sh) or None if degenerate/parallel pair."""
    m = len(L)
    A = [l[0] for l in L]
    B = [l[1] for l in L]
    C = [l[2] for l in L]
    X = [[0.0] * m for _ in range(m)]
    Y = [[0.0] * m for _ in range(m)]
    for i in range(m):
        ai, bi, ci = A[i], B[i], C[i]
        Xi, Yi = X[i], Y[i]
        for j in range(i + 1, m):
            d = ai * B[j] - bi * A[j]
            if abs(d) < 1e-11:
                return None
            x = (bi * C[j] - ci * B[j]) / d
            y = (ci * A[j] - ai * C[j]) / d
            if not (abs(x) < 1e7 and abs(y) < 1e7):
                return None
            Xi[j] = x; Yi[j] = y
            X[j][i] = x; Y[j][i] = y

    # ---- per-line order blocks (coincident points share a block) ----
    pos = [[0] * m for _ in range(m)]
    for i in range(m):
        Xi, Yi = X[i], Y[i]
        order = sorted((j for j in range(m) if j != i),
                       key=lambda j: (round(Xi[j], RD), round(Yi[j], RD)))
        blk = -1
        last = None
        pi = pos[i]
        for j in order:
            k = (round(Xi[j], RD), round(Yi[j], RD))
            if k != last:
                blk += 1
                last = k
            pi[j] = blk

    # ---- T ----
    T = 0
    tri = []
    for a in range(m):
        pa = pos[a]
        for b in range(a + 1, m):
            pab = pa[b]
            pb = pos[b]
            for c in range(b + 1, m):
                if pa[c] - pab not in (1, -1):
                    continue
                if pb[a] - pb[c] not in (1, -1):
                    continue
                pc = pos[c]
                if pc[a] - pc[b] not in (1, -1):
                    continue
                T += 1
                tri.append((a, b, c))

    # ---- triple points: cluster pair-points per line ----
    tpset = set()
    if m <= 40:
        for i in range(m):
            Xi, Yi = X[i], Y[i]
            groups = defaultdict(list)
            for j in range(m):
                if j == i:
                    continue
                groups[(round(Xi[j], RD), round(Yi[j], RD))].append(j)
            for key, js in groups.items():
                if len(js) >= 2:
                    for pair in combinations(sorted(js), 2):
                        tpset.add(tuple(sorted((i,) + pair)))
    tp = len(tpset)

    sh = 0
    if want_sh:
        owner = defaultdict(int)
        for (a, b, c) in tri:
            for p, q, r in ((a, b, c), (b, a, c), (c, a, b)):
                s1 = (round(X[p][q], RD), round(Y[p][q], RD))
                s2 = (round(X[p][r], RD), round(Y[p][r], RD))
                if s1 == s2:
                    continue
                owner[(p, s1, s2) if s1 < s2 else (p, s2, s1)] += 1
        sh = sum(1 for v in owner.values() if v > 1)
    return T, tp, sh, tpset


def residual(L, tps):
    """max |distance| of each line from the candidate triple point (normalized lines)."""
    worst = 0.0
    for (i, j, k) in tps:
        a, b = L[i], L[j]
        d = a[0] * b[1] - a[1] * b[0]
        x = (a[1] * b[2] - a[2] * b[1]) / d
        y = (a[2] * b[0] - a[0] * b[2]) / d
        for t in (i, j, k):
            r = abs(L[t][0] * x + L[t][1] * y + L[t][2])
            worst = max(worst, r)
    return worst


def through(P, ang):
    u, v = math.cos(ang), math.sin(ang)
    return [u, v, -(u * P[0] + v * P[1])]
