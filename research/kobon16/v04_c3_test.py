"""v04_c3_test.py -- push the shared-line core to c(P)=3 AND c(Q)=3.

v04_c3_sweep.py found 5-line cores with (r,c) = (3,2) at BOTH triple points, i.e. at each
point two shared rays: the "back" ray towards the other triple point, plus one more ray
closed by one of the three lines through the other point.  Each such point has three rays
left; if a single further line can be the nearest-crosser of those three rays at Q (and
(separately) at P), then c(Q) = 3 and sh = 3 + 3 - 1 = 5, refuting claim 1.

This script searches exactly for that.
"""
import sys
from fractions import Fraction as F

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line, through, frac

A, B, C = (0, 1, 0), (1, -1, 0), (1, 1, 0)
P = (F(0), F(0))
Q = (F(2), F(0))

CORES = [(F(7, 6), F(11, 12)), (F(7, 6), F(1, 2)), (F(13, 12), F(1, 2)),
         (F(11, 12), F(7, 6)), (F(1, 2), F(7, 6)), (F(7, 6), F(2, 3))]

pool = []
for a in range(-8, 9):
    for b in range(-8, 9):
        if a == 0 and b == 0:
            continue
        for c in range(-40, 41):
            if c == 0:
                continue
            pool.append(norm_line((a, b, c)))
pool = sorted(set(pool))
print("pool", len(pool))

for (s, t) in CORES:
    u2 = (s, s)
    u6 = (t, -t)
    L0 = [A, B, C, through(Q, u2), through(Q, u6)]
    r0 = analyze(L0)
    if not r0["ok"] or len(r0["tps"]) != 2:
        continue
    cs0 = [(i["r"], i["c"]) for i in r0["per_point"].values()]
    print("\ncore s=%s t=%s : sh=%d  (r,c) %s" % (s, t, r0["sh"], cs0))
    best = None
    nfound = 0
    for cand in pool:
        L = L0 + [cand]
        r = analyze(L)
        if not r["ok"]:
            continue
        if len(r["tps"]) != 2 or set(r["multiplicities"].values()) != {3}:
            continue
        cs = sorted((i["r"], i["c"]) for i in r["per_point"].values())
        if best is None or r["sh"] > best[0]:
            best = (r["sh"], cs, cand, L)
            print("   best sh=%d (r,c)=%s  with line %s   T=%d"
                  % (r["sh"], cs, cand, r["T"]), flush=True)
            if r["sh"] >= 5:
                nfound += 1
    if best:
        print("   -> max sh for this core with one extra line:", best[0], best[1])
