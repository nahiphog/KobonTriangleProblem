"""v04_r6_build.py -- explicit adversarial construction, take 2.

A triple point P whose six sectors are ALL triangular cells (r(P)=6) forces the
six segments [P,u_i] (u_i = nearest vertex on ray i) each to be a side of the two
sector triangles adjacent to ray i.  Hence r(P)=6  =>  sh >= 6.

Concrete rational construction (no parallels):
  P = origin
  lines through P : y = x/2,  y = 2x,  y = -x/2
      (1,-2,0), (2,-1,0), (1,2,0)      rays at ~26.6, 63.4, 153.4, 206.6, 243.4, 333.4 deg
  closing triangle (each side crosses three CONSECUTIVE rays):
      y = 1        (0,1,-1)   crosses the three upper rays
      x = -1       (1,0, 1)   crosses the three left rays
      y = x - 1    (1,-1,-1)  crosses the three remaining rays
  vertices of the closing triangle: (-1,1), (2,1), (-1,-2); the origin is inside.
Any further line that keeps this triangle strictly on one side never enters it,
so the six sector triangles survive.
"""
import random
import sys
from fractions import Fraction as F

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line

CONC = [(1, -2, 0), (2, -1, 0), (1, 2, 0)]
SIDES = [(0, 1, -1), (1, 0, 1), (1, -1, -1)]
TRI = [(-1, 1), (2, 1), (-1, -2)]
P0 = (F(0), F(0))


def report(L, title="", verbose=False):
    r = analyze(L)
    if not r["ok"]:
        print(title, "PARALLEL", r.get("parallels"))
        return None
    print("%-42s m=%2d T=%3d S=%3d used=%3d sh=%2d missing=%2d #tp=%d"
          % (title, len(L), r["T"], r["S"], r["used"], r["sh"], r["m_missing"], len(r["tps"])))
    for Q, i in r["per_point"].items():
        print("      tp at %s lines %s  r=%d c=%d" % (i["xy"], i["lines"], i["r"], i["c"]))
    if verbose:
        for s, v in sorted(r["shared"].items(), key=lambda kv: kv[0][0]):
            print("      shared: line %d  %s   used by %s"
                  % (s[0], [str(F(p[0], p[2])) + "," + str(F(p[1], p[2])) for p in s[1]], v))
    return r


print("=== 6 lines: 3 through P + closing triangle ===")
L6 = CONC + SIDES
r6 = report(L6, "6 lines", verbose=True)

print()
print("=== add lines that keep the closing triangle strictly on one side ===")
def maxdot(u, v):
    return max(u * x + v * y for (x, y) in TRI)


cand = []
for u in range(-4, 5):
    for v in range(-4, 5):
        if u == 0 and v == 0:
            continue
        for slack in (1, 2, 3, 5, 8, 13):
            cand.append(norm_line((u, v, -(maxdot(u, v) + slack))))
cand = sorted(set(cand))
print("candidate outside lines:", len(cand))

random.seed(20251206)
found1 = None
for trial in range(20000):
    pick = random.sample(cand, 10)
    L = L6 + pick
    r = analyze(L)
    if not r["ok"]:
        continue
    if len(r["tps"]) != 1:
        continue
    if r["sh"] < 6:
        continue
    found1 = (pick, r)
    break
if found1:
    pick, r = found1
    print("\nFOUND: 16 lines, ONE triple point, r=6 and sh>=6   (refutes claim 3 and sh<=4)")
    print("lines =", L6 + list(pick))
    r = report(L6 + list(pick), "16 lines / 1 triple point", verbose=True)
    print("\nS =", r["S"], " 3T =", 3 * r["T"], " used=", r["used"], " sh=", r["sh"])
else:
    print("no random pick worked")

print()
print("=== two triple points: 3 lines through P, closing triangle, 3 lines through")
print("    a far point Q (also outside the triangle), 7 more outside lines ===")
found2 = None
for Qxy in [(60, 60), (80, -40), (100, 30), (-90, 70), (70, 90)]:
    Q = (F(Qxy[0]), F(Qxy[1]))
    for trial in range(4000):
        # 3 lines through Q: pick two more rational points near Q
        pts = []
        for _ in range(2):
            pts.append((Q[0] + F(random.randint(-7, 7)), Q[1] + F(random.randint(-7, 7))))
        qlines = []
        ok = True
        for pt in pts:
            try:
                qlines.append(norm_line((Q[1] - pt[1], pt[0] - Q[0], Q[0] * pt[1] - pt[0] * Q[1])))
            except Exception:
                ok = False
        if not ok or len(set(qlines)) != 2:
            continue
        pick = random.sample(cand, 7)
        L = L6 + qlines + pick
        r = analyze(L)
        if not r["ok"]:
            continue
        # exactly two triple points: origin and Q
        if len(r["tps"]) != 2:
            continue
        keys = list(r["per_point"])
        if P0 not in keys or Q not in keys:
            continue
        if r["sh"] < 6:
            continue
        found2 = (Q, qlines, pick, r)
        break
    if found2:
        break
if found2:
    Q, qlines, pick, r = found2
    L = L6 + qlines + list(pick)
    print("\nFOUND: 16 lines, EXACTLY TWO triple points, sh >= 6   (refutes claim 1)")
    print("lines =", L)
    r = report(L, "16 lines / 2 triple points", verbose=True)
else:
    print("two-tp construction not found in this sweep")
