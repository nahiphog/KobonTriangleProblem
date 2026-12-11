"""v04_c3_sweep.py -- can BOTH triple points reach c = 3 ?

In the shared-line design (P=(0,0), Q=(2,0) on line A, three lines through P, two lines
through Q) we sweep the two shape parameters and evaluate exactly.  If some (s,t) gives
c(P)=3 and c(Q)=3 with only two triple points, then sh = 3+3-1 = 5 and claim 1 is FALSE.
"""
import sys
from fractions import Fraction as F

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line, through, frac

A, B, C = (0, 1, 0), (1, -1, 0), (1, 1, 0)
P = (F(0), F(0))
Q = (F(2), F(0))

best = []
vals = [F(1, 6) + F(k, 12) for k in range(0, 13)]        # 1/6 ... 7/6
for s in vals:
    for t in vals:
        u2 = (s, s)
        u6 = (t, -t)
        L = [A, B, C, through(Q, u2), through(Q, u6)]
        r = analyze(L)
        if not r["ok"]:
            continue
        if len(r["tps"]) != 2 or set(r["multiplicities"].values()) != {3}:
            continue
        cs = [(i["r"], i["c"]) for i in r["per_point"].values()]
        rs = [i["r"] for i in r["per_point"].values()]
        tot = sum(i["c"] for i in r["per_point"].values())
        best.append((tot, r["sh"], cs, s, t))
best.sort(reverse=True)
print("s,t grid:", len(vals), "x", len(vals), " -> ", len(best), "valid cores")
print("top by c1+c2 (sum, sh, [(r,c)...], s, t):")
for b in best[:12]:
    print("   ", b)
print()
print("cores with BOTH c values >= 2:")
for b in best:
    if len(b[2]) == 2 and all(c[1] >= 2 for c in b[2]):
        print("   ", b)
