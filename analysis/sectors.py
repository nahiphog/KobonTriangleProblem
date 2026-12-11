"""sectors.py -- test the ray lemma.

Lemma.  At a multiple point P and a ray r from P, the segment [P, v_r]
(v_r = first vertex on r) is a side of two triangular faces iff both sectors
adjacent to r are triangular faces.

This module counts "double-triangular rays" and compares them with sh, and
checks that each such ray really carries a shared segment ending at v_r.
"""
import math
import canon


def ray_data(res):
    """For every multiple point, list its 6 rays with angle and first vertex."""
    pos = res["_pos"]
    blocks = res["_blocks"]
    L = res["_L"]
    mult = res["_mult"]
    at = res["_at"]
    out = []
    for P, lines_here in at.items():
        if len(lines_here) < 3:
            continue
        rays = []
        for li in sorted(lines_here):
            a, b, c = L[li]
            # pos[line][other_line] is the block index of their common vertex
            others = [j for j in lines_here if j != li]
            k = pos[li][others[0]]
            d = (-b, a)
            for side, sign in (("+", 1), ("-", -1)):
                # increasing block index runs along d
                j = k + sign
                if 0 <= j < len(blocks[li]):
                    v = blocks[li][j]
                else:
                    v = None                      # unbounded ray
                ang = math.atan2(sign * d[1], sign * d[0]) % (2 * math.pi)
                rays.append({"line": li, "side": side, "k": k, "v": v, "ang": ang})
        rays.sort(key=lambda z: z["ang"])
        out.append({"P": P, "lines": sorted(lines_here), "rays": rays})
    return out


def sector_is_triangle(res, P, r1, r2):
    """Is the sector between adjacent rays r1, r2 at P a triangular face?"""
    if r1["v"] is None or r2["v"] is None:
        return None                     # unbounded sector: not a triangle
    q1, q2 = r1["v"], r2["v"]
    if q1 == q2:
        return None
    L = res["_L"]
    pos = res["_pos"]
    # the third line is the unique arrangement line through q1 and q2
    D = None
    for i, (a, b, c) in enumerate(L):
        if a * q1[0] + b * q1[1] + c * q1[2] == 0 and a * q2[0] + b * q2[1] + c * q2[2] == 0:
            D = i
            break
    if D is None:
        return False
    i, j = r1["line"], r2["line"]
    if D in (i, j):
        return False
    return abs(pos[D][i] - pos[D][j]) == 1


def ray_census(lines, den_cap=None):
    res = canon.stats(lines, want_detail=True, den_cap=den_cap)
    if not res.get("ok"):
        return None
    data = ray_data(res)
    shared = {(s[0], frozenset(s[1])): v for s, v in res["shared"].items()}
    hits = []
    misses = []
    for pt in data:
        rays = pt["rays"]
        n = len(rays)
        for t in range(n):
            r = rays[t]
            prev = rays[(t - 1) % n]
            nxt = rays[(t + 1) % n]
            a = sector_is_triangle(res, pt["P"], r, prev)
            b = sector_is_triangle(res, pt["P"], r, nxt)
            if a and b:
                key = (r["line"], frozenset((pt["P"], r["v"])))
                if key in shared:
                    hits.append((pt["P"], r["line"], r["v"]))
                else:
                    misses.append((pt["P"], r["line"], r["v"]))
    return {"sh": res["sh"], "double_rays": len(hits) + len(misses),
            "hits": len(hits), "misses": len(misses),
            "miss_list": misses, "res": res}


if __name__ == "__main__":
    import json
    import sys
    for path in sys.argv[1:]:
        d = json.load(open(path))
        lines = d["lines"] if isinstance(d, dict) else d
        r = ray_census(lines)
        print(path, "sh", r["sh"], "double_rays", r["double_rays"],
              "hits", r["hits"], "misses", r["misses"])
        if r["misses"]:
            print("  MISSES:", r["miss_list"][:5])
