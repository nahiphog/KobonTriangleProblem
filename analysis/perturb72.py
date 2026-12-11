"""perturb72.py -- the high-T neighbourhood of the T = 72 certificate.

Take best72_tp1 (16 lines, one triple point, T = 72, sh = 2) and move one line
through an existing vertex, creating a second triple point.  Exact arithmetic
throughout; every arrangement is analysed with canon.stats.

Output: analysis/out/perturb72.jsonl  (one record per distinct arrangement)
"""
import json
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import canon

ROOT = os.path.dirname(HERE)
DIRS = [(1, 0), (0, 1), (1, 1), (1, -1), (1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2)]


def main():
    d = json.load(open(os.path.join(ROOT, "research", "kobon16", "best72_tp1.json")))
    L = [canon.norm(row) for row in d["lines"]]
    n = len(L)
    base = canon.stats(d["lines"])
    print("base:", {k: base[k] for k in ("T", "sh", "t3", "c", "m", "p")})
    rows = []
    seen = set()
    for i in range(n):
        for j in range(i + 1, n):
            P = canon.inter(L[i], L[j])
            if P is None:
                continue
            x, y = F(P[0], P[2]), F(P[1], P[2])
            for k in range(n):
                if k in (i, j):
                    continue
                for u, v in DIRS:
                    a, b = F(v), F(-u)
                    c = -(a * x + b * y)
                    new = canon.norm((a, b, c))
                    if new[0] * L[k][1] - new[1] * L[k][0] == 0 and new == L[k]:
                        continue
                    M = list(L)
                    M[k] = new
                    key = tuple(M)
                    if key in seen:
                        continue
                    seen.add(key)
                    try:
                        r = canon.stats(M)
                    except AssertionError:
                        continue
                    if not r.get("ok") or r["p"]:
                        continue
                    rows.append({"mode": "perturb72", "T": r["T"], "sh": r["sh"],
                                 "t3": r["t3"], "t4": r["t4"], "c": r["c"], "m": r["m"],
                                 "S": r["S"], "used": r["used"], "w": r["w"],
                                 "sh_multi": r["sh_multi"], "sh_maxline": r["sh_maxline"],
                                 "sh_lines": r["sh_lines"], "p": 0,
                                 "i": i, "j": j, "k": k, "dir": (u, v)})
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    out = os.path.join(HERE, "out", "perturb72.jsonl")
    with open(out, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    print("rows", len(rows), "->", out)
    from collections import Counter
    print("T histogram:", dict(sorted(Counter(r["T"] for r in rows).items())))
    print("t3:", dict(sorted(Counter(r["t3"] for r in rows).items())))
    hi = [r for r in rows if r["T"] >= 71]
    print("T>=71:", len(hi))
    for r in sorted(hi, key=lambda z: (-z["T"], -z["sh"]))[:12]:
        print("   T=%d sh=%d t3=%d c=%d m=%d" % (r["T"], r["sh"], r["t3"], r["c"], r["m"]))
    bad = [r for r in rows if r["sh"] > 2 * r["c"]]
    print("violations sh>2c:", len(bad))
    print("max sh/max c ratio:", max(rows, key=lambda r: r["sh"] / max(1, r["c"]))["sh"] if rows else None)


if __name__ == "__main__":
    main()
