"""v04_shmax.py -- adversarial greedy search for sh >= 5 with exactly two triple points.

Seed: the 5-line core of v04_pq_shared (P = (0,0), Q = (2,0) on the common line y=0,
three lines through P, two lines through Q) which already has
    r(P)=4, c(P)=3, r(Q)=2, c(Q)=1, sh=3.
Then 11 further lines are added greedily so as to maximise sh while
  * keeping exactly two points of multiplicity >= 3, both of multiplicity exactly 3,
  * keeping every core triangle of the seed (so the sharing pattern survives).
The search is exact (Fraction arithmetic) and tries many random restarts.
"""
import random
import sys
from collections import Counter
from fractions import Fraction as F

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line, through, frac

A, B, C = (0, 1, 0), (1, -1, 0), (1, 1, 0)
P = (F(0), F(0))
Q = (F(2), F(0))


def core(s, t):
    u2 = (F(s), F(s))
    u6 = (F(t), -F(t))
    return [A, B, C, through(Q, u2), through(Q, u6)], u2, u6


def valid(r, core_tri):
    if not r["ok"]:
        return False
    if len(r["tps"]) != 2:
        return False
    if set(r["multiplicities"].values()) != {3}:
        return False
    if core_tri - set(r["tri"]):
        return False
    return True


def pool_make(rng, n=4000):
    out = set()
    while len(out) < n:
        a = rng.randint(-7, 7)
        b = rng.randint(-7, 7)
        if a == 0 and b == 0:
            continue
        c = rng.choice([-1, 1]) * rng.randint(25, 200)
        out.add(norm_line((a, b, c)))
    return sorted(out)


def run(seed, restarts=6, pool_size=1500, cand=150):
    rng = random.Random(seed)
    pool = pool_make(rng, pool_size)
    best_overall = None
    for rs in range(restarts):
        s = rng.choice([F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5), F(3, 5)])
        t = rng.choice([F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5), F(3, 5)])
        L0, u2, u6 = core(s, t)
        r0 = analyze(L0, want_triangles=True)
        if not r0["ok"]:
            continue
        core_tri = set(r0["tri"])
        cur = list(L0)
        rcur = r0
        for step in range(11):
            bestc = None
            for cand_line in rng.sample(pool, min(cand, len(pool))):
                L = cur + [cand_line]
                r = analyze(L, want_triangles=True)
                if not valid(r, core_tri):
                    continue
                key = (r["sh"], r["T"])
                if bestc is None or key > bestc[0]:
                    bestc = (key, cand_line, r)
            if bestc is None:
                break
            cur = cur + [bestc[1]]
            rcur = bestc[2]
        if rcur is None:
            continue
        got = rcur["sh"]
        if best_overall is None or got > best_overall[0]:
            best_overall = (got, list(cur), rcur)
            print("  restart %d: s=%s t=%s -> sh=%d T=%d (lines so far %d)"
                  % (rs, s, t, got, rcur["T"], len(cur)), flush=True)
    return best_overall


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 99
    best = run(seed)
    if best:
        sh, L, r = best
        print("\nBEST sh =", sh, " with", len(L), "lines, T =", r["T"])
        print("lines =", [norm_line(t) for t in L])
        for Pp, info in r["per_point"].items():
            print("  tp", info["xy"], info["lines"], "r", info["r"], "c", info["c"])
        print("shared segments:")
        for s_, v in r["shared"].items():
            print("   line", s_[0], [str(frac(x)) for x in sorted(s_[1])], v)
