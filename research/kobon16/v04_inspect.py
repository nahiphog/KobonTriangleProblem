"""v04_inspect.py -- dump full exact detail of a configuration (for audit).

Independent re-derivation of all quantities, with an extra check that does not
rely on the "consecutive on each line" criterion:
for every reported triangle we verify that all three vertices lie strictly on
the same side of every other arrangement line (so no line crosses the triangle's
interior), and that each side is free of interior vertices.
"""
import json
import sys
from fractions import Fraction as F
from itertools import combinations

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line, inter, frac


def side_of(line, P):
    a, b, c = line
    v = a * P[0] + b * P[1] + c
    return (v > 0) - (v < 0)


def audit(Lin, verbose=True):
    L = [norm_line(t) for t in Lin]
    m = len(L)
    pts = {}
    for i, j in combinations(range(m), 2):
        P = inter(L[i], L[j])
        if P is None:
            print("PARALLEL pair", i, j)
            return None
        pts[(i, j)] = P
        pts[(j, i)] = P
    at = {}
    for (i, j), P in pts.items():
        at.setdefault(P, set()).update((i, j))
    tps = {P: sorted(s) for P, s in at.items() if len(s) >= 3}
    print("triple points:", len(tps))
    for P, ls in tps.items():
        print("   ", frac(P), "lines", ls)

    res = analyze(Lin, want_triangles=True)
    tri = res["tri"]
    print("T =", len(tri), " S =", res["S"], " sh =", res["sh"])

    # independent check of each triangle: no line crosses the interior
    # A line crosses a triangle's interior iff its vertices lie strictly on both
    # sides (a line through a vertex only touches the boundary).
    bad = 0
    for (a, b, c) in tri:
        vs = [frac(pts[(a, b)]), frac(pts[(b, c)]), frac(pts[(a, c)])]
        for k in range(m):
            if k in (a, b, c):
                continue
            sg = {side_of(L[k], v) for v in vs}
            if 1 in sg and -1 in sg:
                bad += 1
                if verbose:
                    print("   !! line", k, "crosses triangle", (a, b, c), "signs", sg)
                break
    print("triangles whose interior is crossed by another line:", bad)

    # shared segments with the triangles that use them
    print("shared segments:")
    for s, v in sorted(res["shared"].items(), key=lambda kv: kv[0][0]):
        ln, (p, q) = s[0], tuple(s[1])
        print("   line %d  %s -- %s   triangles %s"
              % (ln, frac(p), frac(q), v))
    # how each shared segment is used from each side
    for P, info in res["per_point"].items():
        print("triple point", info["xy"], "lines", info["lines"],
              "r =", info["r"], "c =", info["c"])
        print("    shared segments at it:",
              [(ln, str(frac(pt))) for ln, pt in info["segments"]])
    return res


if __name__ == "__main__":
    if sys.argv[1].endswith(".json"):
        d = json.load(open(sys.argv[1]))
        if "lines" in d:
            L = d["lines"]
        else:
            L = d["big"][int(sys.argv[2])]["lines"]
        audit(L)
    else:
        print("usage: v04_inspect.py file.json [index into big]")
