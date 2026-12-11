"""v04_c3_pair.py -- search for c(P)=3 AND c(Q)=3 (which would give sh = 5).

Family: 3 lines through P, Q on one of them (so P,Q share a line), two random lines
through Q, plus a few extra random lines.  Small line counts keep the search fast; if
(3,3) occurs at all it will occur here first.
"""
import random
import sys
from collections import Counter
from fractions import Fraction as F

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line, through, frac

A, B, C = (0, 1, 0), (1, -1, 0), (1, 1, 0)
P = (F(0), F(0))

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 31337)
best = Counter()
examples = {}
for trial in range(40000):
    # Q on the x-axis at a rational abscissa
    qx = F(rng.randint(-12, 12), rng.randint(1, 6))
    if qx == 0:
        continue
    Q = (qx, F(0))
    # two lines through Q
    l1 = through(Q, (Q[0] + F(rng.randint(-9, 9)), Q[1] + F(rng.randint(-9, 9))))
    l2 = through(Q, (Q[0] + F(rng.randint(-9, 9)), Q[1] + F(rng.randint(-9, 9))))
    if l1 == l2:
        continue
    extra = []
    for _ in range(rng.randint(0, 4)):
        while True:
            a = rng.randint(-7, 7)
            b = rng.randint(-7, 7)
            c = rng.choice([-1, 1]) * rng.randint(5, 60)
            if a == 0 and b == 0:
                continue
            extra.append(norm_line((a, b, c)))
            break
    L = [A, B, C, l1, l2] + extra
    r = analyze(L)
    if not r["ok"]:
        continue
    if len(r["tps"]) != 2 or set(r["multiplicities"].values()) != {3}:
        continue
    cs = sorted(i["c"] for i in r["per_point"].values())
    best[tuple(cs)] += 1
    key = tuple(cs)
    if key not in examples:
        examples[key] = (L, r)
    if min(cs) >= 3:
        print("FOUND (3,3) with sh =", r["sh"], "lines", [norm_line(t) for t in L])
        for Pp, info in r["per_point"].items():
            print("   tp", info["xy"], info["lines"], "r", info["r"], "c", info["c"])
        break
print("distribution of sorted (c1,c2):")
for k, v in sorted(best.items(), key=lambda kv: -kv[1]):
    print("   ", k, v)
print("max c1+c2 =", max(sum(k) for k in best) if best else None)
for k in sorted(best, key=lambda z: -sum(z))[:3]:
    L, r = examples[k]
    print("\nexample", k, "sh =", r["sh"], "T =", r["T"])
    for Pp, info in r["per_point"].items():
        print("   tp", info["xy"], info["lines"], "r", info["r"], "c", info["c"],
              "far_mult", [r["multiplicities"].get(pt, 2) for ln, pt in info["segments"]])
