"""v04_sh5.py -- hand-built attempt at sh = 5 with exactly two triple points.

Target structure (P and Q on the common line C):
  P = (0,0)      A: y=0        B: y=x        C: x=0
  Q = (0,2) on C (ray R3 of P)
  u1=(2,0) on A, u2=(1,1) on B, u1,u2,Q collinear  ->  l1: x+y=2
  u4=(-1,0) on A (the opposite ray), l3 = Q u4 : y=2x+2
  u5=(-1/2,-1/2) on B, l4 = u4 u5 : y=-x-1
At P the four sectors (R1,R2),(R2,R3),(R3,R4),(R4,R5) are triangles
  (P,u1,u2) (P,u2,Q) (P,Q,u4) (P,u4,u5)
so r(P)=4 and the three rays R2,R3,R4 are shared  -> c(P)=3.
The corner u3 = Q makes Q a triple point, and at Q the two triangles
(P,Q,u2),(P,Q,u4) share [P,Q].
Question: can further lines make two more rays at Q shared (c(Q)=3), giving
sh = 3 + 3 - 1 = 5 ?
"""
import sys
from fractions import Fraction as F

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line, through, frac

A = (0, 1, 0)
B = (1, -1, 0)
C = (1, 0, 0)
l1 = (1, 1, -2)
l3 = (2, -1, 2)
l4 = (1, 1, 1)
P = (F(0), F(0))
Q = (F(0), F(2))

CORE = [A, B, C, l1, l3, l4]


def show(L, title):
    r = analyze(L)
    if not r["ok"]:
        print(title, "PARALLEL", r.get("parallels"))
        return None
    mult = sorted(r["multiplicities"].values())
    print("%-40s T=%2d sh=%d S=%3d used=%3d #tp=%d mult=%s"
          % (title, r["T"], r["sh"], r["S"], r["used"], len(r["tps"]), mult))
    for Pp, i in r["per_point"].items():
        print("     tp %s lines %s r=%d c=%d segs=%s"
              % (i["xy"], i["lines"], i["r"], i["c"],
                 [(ln, str(frac(pt))) for ln, pt in i["segments"]]))
    return r


r = show(CORE, "6-line core")
print()
print("sector occupancy at P: triangles", r["tri"])

# ---- try to close two more sectors at Q with B and A themselves
cand = []
# lines through a point of A or B and crossing the relevant ray of Q -- brute force small lines
for a in range(-6, 7):
    for b in range(-6, 7):
        if a == 0 and b == 0:
            continue
        for c in range(-12, 13):
            if c == 0:
                continue
            cand.append(norm_line((a, b, c)))
cand = sorted(set(cand))
print("candidates:", len(cand))

best = None
import random
random.seed(5)
for trial in range(60000):
    pick = random.sample(cand, 10)
    L = CORE + pick
    rr = analyze(L)
    if not rr["ok"]:
        continue
    if len(rr["tps"]) != 2:
        continue
    if set(rr["multiplicities"].values()) != {3}:
        continue
    if set(r["tri"]) - set(rr["tri"]):
        continue
    if best is None or rr["sh"] > best[0]:
        best = (rr["sh"], L, rr)
        print("  new best sh=%d T=%d" % (rr["sh"], rr["T"]), flush=True)
        if rr["sh"] >= 5:
            break
if best:
    sh, L, rr = best
    print("\nBEST sh =", sh)
    for Pp, i in rr["per_point"].items():
        print("   tp", i["xy"], i["lines"], "r", i["r"], "c", i["c"])
    print("   lines", rr["lines"])
    print("   shared", [(s[0], [str(frac(x)) for x in sorted(s[1])]) for s in rr["shared"]])
