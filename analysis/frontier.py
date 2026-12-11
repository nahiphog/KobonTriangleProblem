"""frontier.py -- what the exact census says about the T = 73 window.

Loads analysis/out/census.jsonl and analysis/out/perturb72.jsonl, then reports
per t3: sample count, the maximum T and sh, the observed maximum sh at high T,
and the two bounds used by the case table:
    m >= ceil((16 - c)/3)          (endpoint counting with c lines through
                                    multiple points)
    sh >= 3*t3 - 5 + m             (the T = 73 identity m = sh + 5 - 3t3)
"""
import json
import math
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")


def load(name):
    p = os.path.join(OUT, name)
    if not os.path.exists(p):
        return []
    return [json.loads(l) for l in open(p)]


def main():
    rows = load("census.jsonl") + load("perturb72.jsonl")
    print("total samples:", len(rows))
    by = defaultdict(list)
    for r in rows:
        by[r["t3"]].append(r)
    print("\n%-3s %6s %5s %5s %6s %6s %6s %7s" %
          ("t3", "n", "Tmax", "shmx", "sh@68", "sh@70", "2t3", "need73"))
    for t3 in sorted(by):
        v = by[t3]
        hi = [r for r in v if r["T"] >= 68]
        hi70 = [r for r in v if r["T"] >= 70]
        need = 3 * t3 - 5
        print("%-3d %6d %5d %5d %6s %6s %6d %7d" %
              (t3, len(v),
               max(r["T"] for r in v), max(r["sh"] for r in v),
               max([r["sh"] for r in hi], default="-"),
               max([r["sh"] for r in hi70], default="-"),
               2 * t3, need))
    print("\nviolations:")
    print("  sh > 2c      :", sum(1 for r in rows if r["sh"] > 2 * r["c"]))
    print("  sh > 2t3     :", sum(1 for r in rows if r["sh"] > 2 * r["t3"]))
    print("  m < (16-c)/3 :", sum(1 for r in rows if r["m"] < (r["c"] and math.ceil((16 - r["c"]) / 3) or 0)))
    print("  max sh/c     :", max((r["sh"] / r["c"] for r in rows if r["c"]), default=0))
    print("\nT=73 feasibility by t3 (needs sh >= 3t3 - 5 + ceil((16-c)/3)):")
    for t3 in sorted(by):
        v = by[t3]
        cmin = min(r["c"] for r in v)
        need = 3 * t3 - 5 + math.ceil((16 - cmin) / 3)
        obs = max(r["sh"] for r in v)
        print("  t3=%d  c_min=%2d  need sh>=%3d  observed max sh=%2d  %s"
              % (t3, cmin, need, obs, "EXCLUDED by count" if obs < need else "open"))
    print("\nhigh-T rows (T>=70):")
    hi = sorted([r for r in rows if r["T"] >= 70], key=lambda r: (-r["T"], -r["sh"]))
    for r in hi[:15]:
        print("   T=%d t3=%d c=%2d sh=%d m=%d mode=%s" %
              (r["T"], r["t3"], r["c"], r["sh"], r["m"], r["mode"]))


if __name__ == "__main__":
    main()
