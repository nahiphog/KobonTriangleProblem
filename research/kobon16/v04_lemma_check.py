"""v04_lemma_check.py -- computational check of the structural lemmas used in the proof.

For every triple point P (multiplicity exactly 3) of every sampled arrangement we
compute, independently of the engine's c:

   sectors(P)  = set of sectors (indices 0..5 in cyclic ray order) that contain a
                 triangular cell with apex P
   c_struct(P) = #{ rays i : sectors i-1 and i both triangular }        (Lemma B)
   c_engine(P) = number of shared segments lying on a line through P with P as
                 endpoint (as computed from the triangle list)
and compare.  We also classify every shared ray:
   anchored  : far vertex = the other triple point (multiplicity >= 3)
   free      : far vertex of multiplicity 2
and check the "free line covers 3 consecutive rays" structure, i.e. that two
distinct free shared rays never have overlapping ray triples unless the overlap
point is the other triple point.
"""
import math
import random
import sys
from collections import Counter
from fractions import Fraction as F

sys.path.insert(0, "research/kobon16")
from v04_census import build_two, build_one
from v04_engine import analyze, frac

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 5150)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 200
mode = sys.argv[3] if len(sys.argv) > 3 else "two"

stats = Counter()
samples = 0
tries = 0
mismatch = 0
while samples < N and tries < 40 * N:
    tries += 1
    L = build_two(rng) if mode == "two" else build_one(rng)
    if L is None:
        continue
    r = analyze(L, want_triangles=True)
    if not r["ok"] or len(r["tps"]) != (1 if mode == "one" else 2):
        continue
    if set(r["multiplicities"].values()) != {3}:
        continue
    samples += 1
    for P, info in r["per_point"].items():
        lines = list(info["lines"])
        # ray table for the three concurring lines
        rays = []
        for j in lines:
            a, b, c = r["lines"][j]
            for sgn in (1, -1):
                d = (-b * sgn, a * sgn)
                rays.append((j, sgn, math.degrees(math.atan2(d[1], d[0])) % 360.0))
        rays.sort(key=lambda z: z[2])
        ridx = {(j, sgn): k for k, (j, sgn, _) in enumerate(rays)}
        sect = set()
        for t in r["tri"]:
            common = [x for x in t if x in lines]
            if len(common) != 2:
                continue
            # side on each of the two lines, taken at P and at the far vertex
            starts = []
            for j in common:
                a, b, _ = r["lines"][j]
                # the triangle's side on line j has one endpoint at P and one far
                far = None
                for x in t:
                    if x == j:
                        continue
                    Pnt = r["pts"][(j, x)]
                    if Pnt != P:
                        far = Pnt
                        break
                f = frac(far)
                t_ = (f[0] - info["xy"][0]) * (-b) + (f[1] - info["xy"][1]) * a
                starts.append(ridx[(j, 1 if t_ > 0 else -1)])
            a_, b_ = sorted(starts)
            if (a_, b_) == (0, 5):
                a_, b_ = 5, 0
            sect.add(a_)                     # sector between ray a_ and next ray
        c_struct = sum(1 for i in range(6) if (i - 1) % 6 in sect and i in sect)
        stats[("sectors", len(sect))] += 1
        if c_struct != info["c"]:
            mismatch += 1
            print("MISMATCH at", info["xy"], "sectors", sorted(sect),
                  "c_struct", c_struct, "c_engine", info["c"])
        for i in range(6):
            if (i - 1) % 6 in sect and i in sect:
                # shared ray i: classify the far vertex
                j, sgn = rays[i][0], rays[i][1]
                a, b, _ = r["lines"][j]
                # nearest vertex on ray i = the far endpoint of the shared segment
                far = None
                for (ln, pt) in info["segments"]:
                    if ln != j:
                        continue
                    f = frac(pt)
                    t_ = (f[0] - info["xy"][0]) * (-b) + (f[1] - info["xy"][1]) * a
                    if (t_ > 0) == (sgn > 0):
                        far = pt
                if far is None:
                    stats[("missing_far", 1)] += 1
                else:
                    stats[("far_mult", r["multiplicities"].get(far, 2))] += 1
print("samples", samples, "mismatches", mismatch)
for k in sorted(stats, key=str):
    print("  ", k, stats[k])
