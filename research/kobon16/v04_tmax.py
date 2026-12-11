"""v04_tmax.py -- exact search for high triangle counts with exactly two triple points.

Base: the verified T=72, one-triple-point 16-line arrangement
      best72_tp1.json with its last line replaced by the exact rational (15,-15,-361)
      (the stored float -24.066666666666666 is not exactly concurrent, see report).

Search: for every pair (i,j) and every line k not in {i,j}, move line k to pass
through the vertex i^j with a rational direction (u,v); then count exactly.
This is the same idea as two_tp_from72.py / two_tp_rc.py, but with exact rational
arithmetic and with a multiplicity filter (points of multiplicity exactly 3).
"""
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line, through_dir, inter, frac

BASE = [(1, 6, 24), (2, 5, -7), (6, 10, -5), (3, 3, -31), (3, 2, -13), (14, 6, -83),
        (33, 6, 23), (145, -6, -541), (88, -20, -185), (6, -3, -56), (15, -12, -62),
        (25, -30, -168), (3, -6, 20), (1, -4, -3), (5, -30, 48), (15, -15, -361)]

DIRS = [(1, 0), (0, 1), (1, 1), (1, -1), (1, 2), (2, 1), (1, 3), (3, 1),
        (2, 3), (3, 2), (1, 4), (4, 1), (3, -1), (-3, 1), (2, -1), (-2, 1)]


def main():
    r0 = analyze(BASE)
    print("base: T=%d sh=%d tps=%d mult=%s" %
          (r0["T"], r0["sh"], len(r0["tps"]), sorted(r0["multiplicities"].values())))
    P0 = None
    for P, info in r0["per_point"].items():
        print("   base triple point", info["xy"], info["lines"], "r", info["r"], "c", info["c"])
        P0 = P
    best = Counter()
    best_examples = {}
    n_eval = 0
    n_two = 0
    rc_at_high = defaultdict(Counter)
    for (i, j) in combinations(range(16), 2):
        Pt = inter(BASE[i], BASE[j])
        if Pt is None:
            continue
        # skip the existing triple point (would leave only one)
        if analyze_skip(P0, Pt):
            continue
        for k in range(16):
            if k in (i, j):
                continue
            for (u, v) in DIRS:
                L = list(BASE)
                L[k] = through_dir(frac(Pt), u, v)
                r = analyze(L)
                n_eval += 1
                if not r["ok"]:
                    continue
                if len(r["tps"]) != 2:
                    continue
                if set(r["multiplicities"].values()) != {3}:
                    continue
                n_two += 1
                T = r["T"]
                rc = tuple(sorted((info["r"], info["c"]) for info in r["per_point"].values()))
                best[(T, r["sh"])] += 1
                if T >= 66:
                    rc_at_high[T][rc] += 1
                    if T not in best_examples:
                        best_examples[T] = (L, r)
    print("evaluated", n_eval, " valid two-triple-point", n_two)
    print("top (T,sh) counts:")
    for k in sorted(best, reverse=True)[:15]:
        print("   ", k, best[k])
    print("(r,c) patterns for T >= 66:")
    for T in sorted(rc_at_high, reverse=True):
        print("  T =", T)
        for rc, cnt in rc_at_high[T].most_common(8):
            print("      ", rc, cnt)
    if best_examples:
        Tmax = max(best_examples)
        L, r = best_examples[Tmax]
        print("\nbest T =", Tmax, "lines =", r["lines"])
        print("  sh", r["sh"], "T", r["T"], "S", r["S"], "used", r["used"], "m", r["m_missing"])
        for P, info in r["per_point"].items():
            print("  tp", info["xy"], info["lines"], "r", info["r"], "c", info["c"])
        json.dump({"T": Tmax, "lines": [[int(x) for x in row] for row in r["lines"]]},
                  open("research/kobon16/v04_best_two_tp.json", "w"))
    json.dump({str(k): v for k, v in best.items()},
              open("research/kobon16/v04_tmax_hist.json", "w"), indent=1)


def analyze_skip(P0, Pt):
    return P0 == Pt


if __name__ == "__main__":
    main()
