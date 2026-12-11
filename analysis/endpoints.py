"""endpoints.py -- the missing-segment / hull inequality.

For an arrangement of n lines let

    m  = number of missing segments (bounded segments in no triangle),
    h  = number of vertices that are extreme on BOTH of their two lines
         (= number of edges of the convex hull of the dual point set),

and let SE be the number of single-extreme incidences (v extreme on exactly
one of its two lines) that lie on a perfect line (a line with no missing
segment).

Claim 1 (endpoint lemma, per vertex).  If v is a single-extreme vertex of a
perfect line l, then at least one of the two segments of the crossing line l'
at v is missing, so m >= SE/2.

Claim 2 (hull form).  2*h + SE = 2n, q <= m imperfect lines, hence
    m >= (n - h)/2 .
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import canon


def census(lines):
    res = canon.stats(lines, want_detail=True)
    if not res.get("ok"):
        return None
    blocks = res["_blocks"]
    owner = res["_owner"]
    segs = res["_segs"]
    n = res["n"]
    missing = segs - set(owner)
    imperfect = {i for (i, s) in missing}

    # vertices: canonical point -> set of lines
    verts = {}
    for i in range(n):
        for v in blocks[i]:
            verts.setdefault(v, set()).add(i)

    # extreme incidences
    ext = {}          # (v, line) -> True
    for i in range(n):
        if not blocks[i]:
            continue
        for v in (blocks[i][0], blocks[i][-1]):
            ext[(v, i)] = True

    h = 0            # vertices extreme on both lines
    single = 0       # vertices extreme on exactly one line
    single_perfect = 0
    for v, ls in verts.items():
        k = sum(1 for i in ls if (v, i) in ext)
        if k >= 2:
            h += 1
        elif k == 1:
            single += 1
            i = next(i for i in ls if (v, i) in ext)
            if i not in imperfect:
                single_perfect += 1
    return {"n": n, "m": len(missing), "h": h, "single": single,
            "single_perfect": single_perfect, "sh": res["sh"], "T": res["T"],
            "t3": res["t3"], "c": res["c"], "imperfect": len(imperfect)}


def check(lines):
    r = census(lines)
    if r is None:
        return None
    r["ok1"] = 2 * r["m"] >= r["single_perfect"]
    r["ok2"] = 2 * r["m"] >= r["n"] - r["h"]
    return r


if __name__ == "__main__":
    import random
    import census as C
    rng = random.Random(4242)
    bad = 0
    worst = None
    rows = []
    for k in (1, 2, 3):
        for _ in range(150):
            L = C.build_two(rng) if k == 2 else (
                C.build_disjoint(rng, k) if k == 3 else C.build_one(rng))
            if not L:
                continue
            r = check(L)
            if r is None:
                continue
            rows.append(r)
            if not (r["ok1"] and r["ok2"]):
                bad += 1
                worst = r
    print("samples", len(rows), "violations", bad)
    if worst:
        print("worst", worst)
    print("max (2m - (n-h)) :", max(2 * r["m"] - (r["n"] - r["h"]) for r in rows))
    print("min m for h=0    :", min([r["m"] for r in rows if r["h"] == 0], default=None))
    print("sample rows:", rows[:5])
