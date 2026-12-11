"""probe_alternating.py -- geometric probe of the sh = 3 alternating pattern.

The combinatorial check leaves only the alternating host pattern (A+, B-, C+)
and (B+, A-, C-).  This script builds that pattern with exact rationals and
searches for a realisation in which all six sector triangles are empty.

Configuration (P = origin, cyclic order A+, B+, C+, A-, B-, C-):
    A: y = 0,  B: y = x,  C: y = -x
Hosts A+, B-, C+ require the third lines
    D_A crosses A+, B+, C-
    D_B crosses A-, B-, C-
    D_C crosses A-, B+, C+
Six triangles:
    (A,C,D_A) in (C-,A+)   (A,B,D_A) in (A+,B+)
    (A,B,D_B) in (A-,B-)   (B,C,D_B) in (B-,C-)
    (B,C,D_C) in (B+,C+)   (A,C,D_C) in (C+,A-)

Empty-search: random + Nelder-Mead on a smooth score, then exact rational
reconstruction and exact emptiness count (Fractions).
"""
import math
import random
import sys
from fractions import Fraction as F

import numpy as np

A = (0, 1, 0)          # y = 0
B = (1, -1, 0)         # y = x
C = (1, 1, 0)          # y = -x
LINES = [A, B, C]
NAMES = ["A", "B", "C"]
TRIS = [(0, 2, 3), (0, 1, 3), (0, 1, 4), (1, 2, 4), (1, 2, 5), (0, 2, 5)]


def meet(a, b):
    d = a[0] * b[1] - a[1] * b[0]
    if d == 0:
        return None
    return (F(a[1] * b[2] - a[2] * b[1], d), F(a[2] * b[0] - a[0] * b[2], d))


def through(P, Q):
    (x1, y1), (x2, y2) = P, Q
    return (y1 - y2, x2 - x1, x1 * y2 - x2 * y1)


def build(par):
    """par = (u, v, w, sa, sb, sc): points on the positive rays + slopes offsets."""
    u, v, w = par[0], par[1], par[2]
    # points: on A+ (u,0), on B+ (v,v), on C+ (-w,w), on A- (-ua,0) etc.
    ua, vb, wc = par[3], par[4], par[5]
    PA = (F(u), F(0))
    PB = (F(v), F(v))
    PC = (F(-w), F(w))
    PA2 = (F(-ua), F(0))
    PB2 = (F(-vb), F(-vb))
    D_A = through(PA, PB)          # crosses A+ and B+
    D_B = through(PA2, PB2)        # crosses A- and B-
    # D_C through PC and a point on B+ further out
    D_C = through(PC, (F(v * 3), F(v * 3)))
    return [A, B, C, D_A, D_B, D_C]


def build_param(p):
    """Continuous parametrisation (floats) for the search.

    p = (log u, log v, log w, log ua, log vb, t) where t moves the B+ point
    used by D_C.  D_A, D_B, D_C are lines through the chosen points.
    """
    lu, lv, lw, lua, lvb, t = p
    u, v, w = math.exp(lu), math.exp(lv), math.exp(lw)
    ua, vb = math.exp(lua), math.exp(lvb)
    PA = (u, 0.0)
    PB = (v, v)
    PC = (-w, w)
    PA2 = (-ua, 0.0)
    PB2 = (-vb, -vb)
    PB3 = (v + t, v + t)
    return [A, B, C, line2(PA, PB), line2(PA2, PB2), line2(PC, PB3)]


def line2(P, Q):
    (x1, y1), (x2, y2) = P, Q
    a, b, c = y1 - y2, x2 - x1, x1 * y2 - x2 * y1
    n = math.hypot(a, b)
    return (a / n, b / n, c / n)


def inter_f(a, b):
    d = a[0] * b[1] - a[1] * b[0]
    if abs(d) < 1e-15:
        return None
    return np.array([(a[1] * b[2] - a[2] * b[1]) / d,
                     (a[2] * b[0] - a[0] * b[2]) / d])


def empties(L, exact=False):
    out = []
    for tri in TRIS:
        V = []
        ok = True
        for i, j in ((0, 1), (0, 2), (1, 2)):
            q = meet(L[tri[i]], L[tri[j]]) if exact else inter_f(L[tri[i]], L[tri[j]])
            if q is None:
                ok = False
                break
            V.append(q)
        if not ok:
            out.append(False)
            continue
        empty = True
        for li, l in enumerate(L):
            if li in tri:
                continue
            if exact:
                s = [l[0] * x + l[1] * y + l[2] for x, y in V]
                lo, hi = min(s), max(s)
                if lo < 0 < hi:
                    empty = False
                    break
            else:
                n = math.hypot(l[0], l[1])
                s = [(l[0] * x + l[1] * y + l[2]) / n for x, y in V]
                if min(s) < 0 < max(s):
                    empty = False
                    break
        out.append(empty)
    return out


def score(p):
    L = build_param(p)
    cnt = 0.0
    for tri in TRIS:
        V = []
        bad = False
        for i, j in ((0, 1), (0, 2), (1, 2)):
            q = inter_f(L[tri[i]], L[tri[j]])
            if q is None:
                bad = True
                break
            V.append(q)
        if bad:
            continue
        m = 1.0
        for li, l in enumerate(L):
            if li in tri:
                continue
            n = math.hypot(l[0], l[1])
            s = [(l[0] * x + l[1] * y + l[2]) / n for x, y in V]
            lo, hi = min(s), max(s)
            if lo < 0 < hi:
                m = min(m, -min(hi, -lo))
        cnt += 0.5 * (1 + math.tanh(m / 0.05))
    return cnt


def nelder_mead(f, x0, steps, iters=800):
    n = len(x0)
    pts = [np.array(x0, float)]
    for i in range(n):
        q = pts[0].copy()
        q[i] += steps[i]
        pts.append(q)
    vals = [f(tuple(q)) for q in pts]
    for _ in range(iters):
        order = sorted(range(n + 1), key=lambda i: -vals[i])
        pts = [pts[i] for i in order]
        vals = [vals[i] for i in order]
        if abs(vals[-1] - vals[0]) < 1e-12:
            break
        c = np.mean(pts[:-1], axis=0)
        xr = c + (c - pts[-1])
        fr = f(tuple(xr))
        if fr > vals[0]:
            xe = c + 2 * (c - pts[-1])
            fe = f(tuple(xe))
            pts[-1], vals[-1] = (xe, fe) if fe > fr else (xr, fr)
        elif fr > vals[-2]:
            pts[-1], vals[-1] = xr, fr
        else:
            xc = c + 0.5 * (pts[-1] - c)
            fc = f(tuple(xc))
            if fc > vals[-1]:
                pts[-1], vals[-1] = xc, fc
            else:
                for i in range(1, n + 1):
                    pts[i] = pts[0] + 0.5 * (pts[i] - pts[0])
                    vals[i] = f(tuple(pts[i]))
    i = max(range(n + 1), key=lambda k: vals[k])
    return pts[i], vals[i]


def exact_from(p):
    lu, lv, lw, lua, lvb, t = p
    def q(x):
        return F(x).limit_denominator(10 ** 9)
    u, v, w = q(math.exp(lu)), q(math.exp(lv)), q(math.exp(lw))
    ua, vb = q(math.exp(lua)), q(math.exp(lvb))
    tt = q(t)
    PA, PB, PC = (u, F(0)), (v, v), (-w, w)
    PA2, PB2 = (-ua, F(0)), (-vb, -vb)
    PB3 = (v + tt, v + tt)
    return [A, B, C, through(PA, PB), through(PA2, PB2), through(PC, PB3)]


def main():
    random.seed(20261209)
    np.random.seed(20261209)
    hist = [0] * 7
    pool = []
    for _ in range(4000):
        p = (random.uniform(-1.5, 1.5), random.uniform(-1.5, 1.5), random.uniform(-1.5, 1.5),
             random.uniform(-1.5, 1.5), random.uniform(-1.5, 1.5), random.uniform(-1, 1))
        e = sum(empties(build_param(p)))
        hist[e] += 1
        pool.append((e, score(p), p))
    print("random screen: histogram of empty count (0..6):", hist)
    pool.sort(key=lambda z: (-z[0], -z[1]))
    starts = [p for _, _, p in pool[:8]]
    starts += [(random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1),
                random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1))
               for _ in range(32)]
    top, best_p = 0, None
    for p0 in starts:
        x, val = nelder_mead(score, p0, (0.4,) * 6)
        p = tuple(float(z) for z in x)
        e = sum(empties(build_param(p)))
        if e > top:
            top, best_p = e, p
        if e >= 6:
            print("FOUND 6/6:", p)
    print("best after local search:", top, "of 6")
    L = exact_from(best_p)
    ex = empties(L, exact=True)
    print("exact count at the best point:", sum(ex), ex)
    print("exact line coefficients:")
    for name, l in zip(NAMES + ["D_A", "D_B", "D_C"], L):
        print("   %-3s %s" % (name, l))
    print("6/6 attained:", sum(ex) == 6)


if __name__ == "__main__":
    main()
