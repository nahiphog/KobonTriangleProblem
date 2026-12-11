"""v04_tmax2.py -- exact neighbourhood search for T >= 72 among two-triple-point
arrangements, starting from the best known T=71 configuration.

Same move set as v04_tmax.py: move one line through an existing vertex with a
rational direction; count exactly; keep only configurations whose high-multiplicity
points are exactly two points of multiplicity 3.
"""
import json
import random
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line, through_dir, inter, frac

DIRS = [(u, v) for u in range(-4, 5) for v in range(-4, 5) if (u, v) != (0, 0)]


def search(base, label):
    r0 = analyze(base)
    print("%s: T=%d sh=%d tps=%d mult=%s" %
          (label, r0["T"], r0["sh"], len(r0["tps"]), sorted(r0["multiplicities"].values())))
    hist = Counter()
    high = defaultdict(Counter)
    examples = {}
    n = 0
    nvalid = 0
    for (i, j) in combinations(range(16), 2):
        Pt = inter(base[i], base[j])
        if Pt is None:
            continue
        for k in range(16):
            if k in (i, j):
                continue
            for (u, v) in DIRS:
                L = list(base)
                L[k] = through_dir(frac(Pt), u, v)
                r = analyze(L)
                n += 1
                if not r["ok"] or len(r["tps"]) != 2:
                    continue
                if set(r["multiplicities"].values()) != {3}:
                    continue
                nvalid += 1
                hist[(r["T"], r["sh"])] += 1
                if r["T"] >= 70:
                    rc = tuple(sorted((info["r"], info["c"])
                                      for info in r["per_point"].values()))
                    high[r["T"]][rc] += 1
                    if r["T"] not in examples:
                        examples[r["T"]] = L
    print("  evaluated %d, valid %d ; top (T,sh):" % (n, nvalid))
    for k in sorted(hist, reverse=True)[:8]:
        print("    ", k, hist[k])
    for T in sorted(high, reverse=True):
        print("   T =", T, "->", high[T].most_common(5))
    if examples:
        Tmax = max(examples)
        print("  best T =", Tmax, "lines", norm_line_list(examples[Tmax]))
    return hist, high, examples


def norm_line_list(L):
    return [tuple(int(x) for x in row) for row in L]


if __name__ == "__main__":
    base_file = sys.argv[1] if len(sys.argv) > 1 else "research/kobon16/v04_best_two_tp.json"
    d = json.load(open(base_file))
    base = [tuple(int(x) for x in row) for row in d["lines"]]
    search(base, base_file)
