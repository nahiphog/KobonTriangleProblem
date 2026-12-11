"""v04_pq_shared.py -- targeted construction with the two triple points on a COMMON line.

Design (P = (0,0), Q = (2,0), common line A: y = 0)
  A : y = 0            (0,1,0)
  B : y = x            (1,-1,0)      ray R2 (45 deg)
  C : y = -x           (1, 1,0)      ray R3 (135), R6 (315)
  m2 = line through Q and u2 in B+  -> crosses ray R3 at u3
  m1 = line through Q and u6 in C-  -> crosses ray R5 at u5
Sectors at P that become triangles:
  (R1,R2) = P,Q,u2 ; (R2,R3) = P,u2,u3 ; (R5,R6) = P,u5,u6 ; (R6,R1) = P,Q,u6
so P has r=4 and the three shared segments [P,Q], [P,u2], [P,u6];
Q has (at least) the shared segment [P,Q] on the ray towards P.
Question: with 11 further lines that avoid the central region, does sh reach 5?
"""
import sys
from fractions import Fraction as F
from itertools import combinations

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line, through, inter, frac

A = (0, 1, 0)
B = (1, -1, 0)
C = (1, 1, 0)
P = (F(0), F(0))
Q = (F(2), F(0))


def build(s, t):
    """s,t > 0 : u2 = s*(1,1) on ray R2, u6 = t*(1,-1) on ray R6"""
    u2 = (F(s), F(s))
    u6 = (F(t), -F(t))
    m2 = through(Q, u2)
    m1 = through(Q, u6)
    return [A, B, C, m2, m1], m1, m2, u2, u6


def show(L, title):
    r = analyze(L)
    if not r["ok"]:
        print(title, "PARALLEL", r.get("parallels"))
        return None
    print("%-46s T=%3d S=%3d used=%3d sh=%2d #tp=%d" %
          (title, r["T"], r["S"], r["used"], r["sh"], len(r["tps"])))
    for Qq, i in r["per_point"].items():
        print("      tp %s lines %s r=%d c=%d segs=%s"
              % (i["xy"], i["lines"], i["r"], i["c"],
                 [(ln, str(frac(pt))) for (ln, pt) in i["segments"]]))
    return r


print("=== 5-line core ===")
for (s, t) in [(1, 1), (F(1, 2), F(1, 2)), (2, 3), (F(3, 2), 2), (F(1, 3), F(2, 3))]:
    L, m1, m2, u2, u6 = build(s, t)
    r = show(L, "core s=%s t=%s" % (s, t))
    if r is None:
        continue
    print("      m1 =", m1, " m2 =", m2)

print()
print("=== 16 lines: 5-line core + 11 lines keeping the core region on one side ===")
# The four core triangles are inside the quadrilateral P,u2,u3,...,u5,u6 -- approximate
# by requiring the extra lines to keep a small disc around the origin away; instead we
# simply test many random lines and keep the ones that do not change the core.
import random
random.seed(7)

best = None
for (s, t) in [(1, 1), (2, 2), (F(1, 2), F(1, 2)), (3, 3), (2, 3), (3, 2)]:
    L0, m1, m2, u2, u6 = build(s, t)
    r0 = analyze(L0)
    if not r0["ok"]:
        continue
    core_tri = set(r0["tri"])
    for trial in range(300):
        extra = []
        for _ in range(11):
            # lines far from the origin and from Q
            while True:
                a = random.randint(-9, 9)
                b = random.randint(-9, 9)
                c = random.choice([-1, 1]) * random.randint(30, 90)
                if a == 0 and b == 0:
                    continue
                ln = norm_line((a, b, c))
                # keep the 4 core triangles: the line must not cross them
                ok = True
                for f in (0.1, 0.25, 0.4, 0.55, 0.7, 0.85):
                    for (x, y, xx, yy) in [(0, 0, float(u2[0]), float(u2[1])),
                                           (0, 0, float(u6[0]), float(u6[1]))]:
                        px = x + f * (xx - x)
                        py = y + f * (yy - y)
                        if a * px + b * py + c == 0:
                            ok = False
                if not ok:
                    continue
                extra.append(ln)
                break
        L = L0 + extra
        r = analyze(L)
        if not r["ok"] or len(r["tps"]) != 2:
            continue
        if set(r0["tri"]) - set(r["tri"]):
            continue
        if best is None or r["sh"] > best[0]:
            best = (r["sh"], s, t, L, r)
if best:
    sh, s, t, L, r = best
    print("\nbest sh =", sh, " for core s,t =", s, t)
    print("lines", L)
    show(L, "16 lines, 2 triple points (P,Q share a line)")
else:
    print("nothing found")
