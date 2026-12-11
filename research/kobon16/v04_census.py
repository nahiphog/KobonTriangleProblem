"""v04_census.py -- EXACT censuses of sharing at triple points.

Usage:
   python v04_census.py two       N seed   # exactly two triple points, generic
   python v04_census.py twoshared N seed   # exactly two triple points sharing a line
   python v04_census.py one       N seed   # exactly one triple point

Everything is exact integer/rational arithmetic (no epsilons, no rounding).
For every sample we record
   T          triangle count
   sh         number of segments that are a side of two triangles (global)
   c1+c2      sharing counted at the two triple points (the quantity used by
              incidence_census.py)
   (r,c)      per triple point: r = #triangular sectors, c = #shared segments
              lying on a line through the point and having it as an endpoint
   s          = r (a sector holds at most one triangle with apex P)
   ray signs  for each shared segment at P: which of the 6 rays (sign on the
              first of the three concurring lines)
"""
import json
import random
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line, through, inter, frac

M = 40


def rand_line(rng):
    while True:
        a = rng.randint(-M, M)
        b = rng.randint(-M, M)
        c = rng.randint(-2 * M, 2 * M)
        if a == 0 and b == 0:
            continue
        return norm_line((a, b, c))


def rand_point(rng, R=25):
    return (F(rng.randint(-R, R)), F(rng.randint(-R, R)))


def build_two(rng, shared_line=False):
    """16 lines, two triple points; optionally P and Q on a common line."""
    if shared_line:
        # lines 0,1 through P; lines 2,3 through Q; line 8 is the common line P-Q
        L = [rand_line(rng) for _ in range(8)]
        P = inter(L[0], L[1])
        Q = inter(L[2], L[3])
        if P is None or Q is None or P == Q:
            return None
        L.append(through(frac(P), frac(Q)))       # line 8 through P and Q
        rest = [rand_line(rng) for _ in range(7)]
        L += rest
        return L[:16]
    L = [rand_line(rng) for _ in range(8)]
    P = inter(L[0], L[1])
    Q = inter(L[2], L[3])
    if P is None or Q is None:
        return None
    Pf, Qf = frac(P), frac(Q)
    R1 = rand_point(rng)
    if R1 == Pf:
        return None
    L.append(through(Pf, R1))                      # line 8 through P
    R2 = rand_point(rng)
    if R2 == Qf:
        return None
    L.append(through(Qf, R2))                      # line 9 through Q
    rest = [rand_line(rng) for _ in range(6)]
    L += rest
    return L[:16]


def build_one(rng):
    L = [rand_line(rng) for _ in range(8)]
    P = inter(L[0], L[1])
    if P is None:
        return None
    Pf = frac(P)
    R1 = rand_point(rng)
    if R1 == Pf:
        return None
    L.append(through(Pf, R1))
    L += [rand_line(rng) for _ in range(7)]
    return L[:16]


def describe(res):
    """per triple point: r, c, and the far endpoints' multiplicities"""
    out = []
    mult = res["multiplicities"]
    for P, info in res["per_point"].items():
        far = []
        for (line, other) in info["segments"]:
            far.append(mult.get(other, 2))     # multiplicity of the far endpoint
        out.append({"xy": (str(info["xy"][0]), str(info["xy"][1])),
                    "lines": info["lines"], "r": info["r"], "c": info["c"],
                    "far_mult": sorted(far)})
    return out


def run(mode, N, seed):
    rng = random.Random(seed)
    stats = Counter()
    sh_hist = Counter()
    local_hist = Counter()
    rc_hist = Counter()
    samples = 0
    tries = 0
    big = []
    while samples < N and tries < 40 * N:
        tries += 1
        if mode == "two":
            L = build_two(rng, False)
        elif mode == "twoshared":
            L = build_two(rng, True)
        else:
            L = build_one(rng)
        if L is None or len(L) != 16:
            continue
        r = analyze(L)
        if not r["ok"]:
            continue
        want = 1 if mode == "one" else 2
        if len(r["tps"]) != want:
            continue
        # a "triple point" must have multiplicity exactly 3 (the source scripts
        # count TRIPLES, so a 4-fold point contributes 4 and is rejected there)
        if set(r["multiplicities"].values()) != {3}:
            continue
        samples += 1
        local = sum(i["c"] for i in r["per_point"].values())
        sh_hist[r["sh"]] += 1
        local_hist[local] += 1
        rc = tuple(sorted((i["r"], i["c"]) for i in r["per_point"].values()))
        rc_hist[rc] += 1
        stats[(r["T"], r["sh"])] += 1
        if r["sh"] >= 3 or local >= 3:
            big.append({"T": r["T"], "sh": r["sh"], "local": local,
                        "info": describe(r), "lines": r["lines"]})
    print("mode=%s seed=%d wanted=%d samples=%d tries=%d" % (mode, seed, N, samples, tries))
    print("global sh histogram :", dict(sorted(sh_hist.items())))
    print("max global sh       :", max(sh_hist) if sh_hist else None)
    print("c1+c2 histogram     :", dict(sorted(local_hist.items())))
    print("max c1+c2          :", max(local_hist) if local_hist else None)
    print("(r,c) patterns (top 12, sorted by count):")
    for k, v in sorted(rc_hist.items(), key=lambda kv: -kv[1])[:12]:
        print("   ", k, v)
    print("T range:", min(k[0] for k in stats), "-", max(k[0] for k in stats))
    print("high-sharing samples (sh>=3 or c1+c2>=3):", len(big))
    json.dump({"mode": mode, "seed": seed, "N": N,
               "sh_hist": dict(sh_hist), "local_hist": dict(local_hist),
               "rc_hist": {str(k): v for k, v in rc_hist.items()},
               "samples": samples, "big": big},
              open("research/kobon16/v04_census_%s_%d.json" % (mode, seed), "w"), indent=1)
    for b in sorted(big, key=lambda z: -z["sh"])[:5]:
        print("  T=%d sh=%d local=%d  %s" % (b["T"], b["sh"], b["local"],
                                             [(i["r"], i["c"], i["far_mult"]) for i in b["info"]]))
    return sh_hist, local_hist, rc_hist, big


if __name__ == "__main__":
    mode = sys.argv[1]
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    run(mode, N, seed)
