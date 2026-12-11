"""v04_claim3_struct.py -- check the STRUCTURE of the sh=2 case with one triple point.

Claim 3 (second half): with exactly one triple point, sh = 2 occurs only as the two
opposite rays of a single line.

For every sample with exactly one triple point (multiplicity exactly 3) and c = 2 we
record, for each of the two shared segments [P,x] on a line L through P, the line L
and the sign of x-P along L's direction, and test:
   same line?   opposite signs?
"""
import random
import sys
from collections import Counter
from fractions import Fraction as F

sys.path.insert(0, "research/kobon16")
from v04_census import build_one
from v04_engine import analyze, frac

rng = random.Random(424242)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 800
stats = Counter()
samples = 0
tries = 0
bad = []
while samples < N and tries < 40 * N:
    tries += 1
    L = build_one(rng)
    if L is None:
        continue
    r = analyze(L)
    if not r["ok"] or len(r["tps"]) != 1:
        continue
    if set(r["multiplicities"].values()) != {3}:
        continue
    samples += 1
    P, info = list(r["per_point"].items())[0]
    c = info["c"]
    stats[("c", c)] += 1
    if c != 2:
        continue
    Pxy = info["xy"]
    dat = []
    for (ln, far) in info["segments"]:
        a, b, _ = r["lines"][ln]
        f = frac(far)
        dx, dy = f[0] - Pxy[0], f[1] - Pxy[1]
        t = dx * (-b) + dy * a          # parameter along direction (-b,a)
        dat.append((ln, (t > 0) - (t < 0)))
    same_line = dat[0][0] == dat[1][0]
    opposite = same_line and dat[0][1] != dat[1][1]
    stats[("same_line", same_line)] += 1
    stats[("opposite_rays", opposite)] += 1
    if not opposite:
        bad.append({"lines": r["lines"], "dat": dat, "r": info["r"]})
print("samples", samples, "tries", tries)
for k in sorted(stats):
    print("  ", k, stats[k])
for b in bad[:3]:
    print("VIOLATION", b["dat"], "r =", b["r"])
    print("   lines", b["lines"])
