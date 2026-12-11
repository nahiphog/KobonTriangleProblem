"""v04_engine.py -- Independent EXACT (integer/rational) engine for Kobon arrangements.

Written from scratch for subagent_04 verification.  No floating point is used
anywhere in the combinatorial decisions: lines are primitive integer triples
(a,b,c) meaning a*x + b*y + c = 0; intersection points are stored as
(xn, yn, d) with d > 0, gcd(xn,yn,d) = 1, i.e. the point (xn/d, yn/d).
Ordering of points along a line uses exact rational parameters
t = (-b*xn + a*yn)/d  (direction vector of a*x+b*y+c=0 is (-b, a)).

Objects computed
  T     : number of triangular cells (3-gons)  -- the Kobon triangle count
  S     : number of bounded segments (consecutive vertex pairs on a line)
  used  : segments that are a side of >= 1 triangle
  sh    : segments that are a side of >= 2 triangles ("shared segments")
  m     : missing segments = S - used
  tps   : list of k-fold points with k >= 3
  per triple point P:  r(P) = #triangles containing >= 2 of the lines through P
                       c(P) = #shared segments lying on a line through P
                              and having P as an endpoint
Identity checked by the engine: 3T == used + sh   and  m == S - used.

CLI:  python v04_engine.py <file.json>      -> report on {"lines": [[a,b,c],...]}

Intersection point canonical form makes exact equality of two "crossings of the
same pair of lines" automatic, so triple points are detected exactly (no eps).
"""
import json
import sys
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd


# ---------------------------------------------------------------- basic algebra
def norm_line(t):
    """Scale a rational/integer line (a,b,c) to a primitive integer triple."""
    a, b, c = (F(x) for x in t)
    den = 1
    for v in (a, b, c):
        den = den * v.denominator // gcd(den, v.denominator)
    ia, ib, ic = int(a * den), int(b * den), int(c * den)
    g = gcd(gcd(abs(ia), abs(ib)), abs(ic))
    if g:
        ia //= g
        ib //= g
        ic //= g
    return (ia, ib, ic)


def inter(A, B):
    """Exact intersection of lines A, B as a canonical point (xn, yn, d), d>0."""
    a1, b1, c1 = A
    a2, b2, c2 = B
    d = a1 * b2 - a2 * b1
    if d == 0:
        return None                      # parallel
    xn = b1 * c2 - b2 * c1
    yn = c1 * a2 - c2 * a1
    if d < 0:
        d, xn, yn = -d, -xn, -yn
    g = gcd(gcd(abs(xn), abs(yn)), d)
    return (xn // g, yn // g, d // g)


def frac(P):
    return (F(P[0], P[2]), F(P[1], P[2]))


def through(P, Q):
    """Exact line through two rational points P, Q given as (x,y) pairs of Fractions."""
    x1, y1 = P
    x2, y2 = Q
    return norm_line((y1 - y2, x2 - x1, x1 * y2 - x2 * y1))


def through_dir(P, u, v):
    """Line through rational point P=(x,y) with direction (u,v)."""
    x, y = P
    a, b = F(v), F(-u)
    c = -(a * x + b * y)
    return norm_line((a, b, c))


# ---------------------------------------------------------------- the analysis
def analyze(Lin, want_triangles=False):
    L = [norm_line(t) for t in Lin]
    m = len(L)
    out = {"m": m, "lines": L, "ok": True}

    # -- parallel pairs (the classical Kobon count allows them; our census of
    #    "exactly two triple points" samples rejects them, as the source scripts do)
    par = [(i, j) for i, j in combinations(range(m), 2)
           if L[i][0] * L[j][1] - L[i][1] * L[j][0] == 0]
    out["parallels"] = par
    if par:
        out["ok"] = False
        out["why"] = "parallel"
        return out

    # -- all pairwise crossings, exactly
    pts = {}
    for i, j in combinations(range(m), 2):
        P = inter(L[i], L[j])
        pts[(i, j)] = P
        pts[(j, i)] = P

    # -- points of multiplicity >= 3
    at = defaultdict(set)
    for (i, j), P in pts.items():
        at[P].update((i, j))
    mult = {P: len(s) for P, s in at.items()}
    out["multiplicities"] = {P: mult[P] for P in mult if mult[P] >= 3}
    out["tps"] = sorted(tuple(sorted(at[P])) for P in mult if mult[P] >= 3)

    # -- order of crossings along every line (exact rational parameters)
    order = [[] for _ in range(m)]
    for i in range(m):
        a, b, _ = L[i]
        arr = []
        for j in range(m):
            if j == i:
                continue
            xn, yn, d = pts[(i, j)]
            arr.append((F(-b * xn + a * yn, d), j, pts[(i, j)]))
        arr.sort(key=lambda z: z[0])
        order[i] = arr

    # -- blocks: consecutive equal points collapse (a k-fold point is one vertex)
    pos = [{} for _ in range(m)]
    blocks = [[] for _ in range(m)]
    for i in range(m):
        blk = -1
        last = None
        for _, j, P in order[i]:
            if P != last:
                blk += 1
                last = P
                blocks[i].append(P)
            pos[i][j] = blk

    # -- bounded segments
    segs = set()
    for i in range(m):
        for k in range(len(blocks[i]) - 1):
            segs.add((i, frozenset((blocks[i][k], blocks[i][k + 1]))))

    # -- triangular cells
    tri = []
    for a, b, c in combinations(range(m), 3):
        if abs(pos[a][b] - pos[a][c]) != 1:
            continue
        if abs(pos[b][a] - pos[b][c]) != 1:
            continue
        if abs(pos[c][a] - pos[c][b]) != 1:
            continue
        tri.append((a, b, c))

    owner = defaultdict(list)
    for t in tri:
        for a in t:
            o = [x for x in t if x != a]
            s = (a, frozenset((pts[(a, o[0])], pts[(a, o[1])])))
            assert s[1] in [frozenset((u, v)) for (u, v) in
                            [(blocks[a][k], blocks[a][k + 1]) for k in range(len(blocks[a]) - 1)]], \
                "triangle side is not a segment"
            owner[s].append(t)

    shared = {s: v for s, v in owner.items() if len(v) >= 2}

    out.update({
        "T": len(tri),
        "S": len(segs),
        "used": len(owner),
        "sh": len(shared),
        "m_missing": len(segs) - len(owner),
        "shared": shared,
        "owner": owner,
        "tri": tri,
        "pts": pts,
        "pos": pos,
        "segs": segs,
    })
    # bookkeeping identities
    assert 3 * out["T"] == out["used"] + out["sh"], "3T = used + sh FAILED"
    assert out["m_missing"] == out["S"] - out["used"]
    # triangle count must equal (sum over lines of #segments used) / 3 etc.
    out["sum_mult"] = sum(mult[P] * (mult[P] - 2) for P in mult if mult[P] >= 2)

    # -- per triple point r and c
    perc = {}
    for P, ss in at.items():
        if len(ss) < 3:
            continue
        lines_here = tuple(sorted(ss))
        r = sum(1 for t in tri if sum(1 for x in t if x in lines_here) >= 2)
        cseg = [s for s in shared if s[0] in lines_here and P in s[1]]
        perc[P] = {"lines": lines_here, "r": r, "c": len(cseg),
                   "segments": [(s[0], sorted(x for x in s[1] if x != P)[0]) for s in cseg],
                   "xy": frac(P)}
    out["per_point"] = perc
    if not want_triangles:
        out.pop("tri")
        out.pop("owner")
        out.pop("segs")
    return out


def side_analysis(Lin):
    """Return the multiset of shared-segment multiplicities (for extra safety)."""
    r = analyze(Lin, want_triangles=True)
    hist = defaultdict(int)
    for s, v in r["shared"].items():
        hist[len(v)] += 1
    return r, dict(hist)


# ---------------------------------------------------------------- utilities
def gen_two_tp_exact(rng_lines, R1, R2, R3):
    """Build 16 lines with (generically) exactly two triple points, exactly.

    rng_lines: iterable of integer triples (>=16 needed); the construction
    uses the first 16 entries but overwrites entries 9 and 10 by lines through
    the crossings of (0,1) and (2,3).
    """
    pass


if __name__ == "__main__":
    path = sys.argv[1]
    d = json.load(open(path))
    lines = d["lines"]
    exact = "exact" in sys.argv or "-e" in sys.argv
    if exact:
        lines = [[F(x).limit_denominator(10 ** 7) for x in row] for row in lines]
    res = analyze(lines)
    print("file", path, "| claimed T", d.get("T"), "| claimed sh", d.get("sh"))
    print("lines", res["lines"])
    print("T", res["T"], "S", res["S"], "used", res["used"], "sh", res["sh"],
          "m", res["m_missing"])
    print("triple points", len(res["tps"]), res["tps"])
    for P, info in res["per_point"].items():
        print("  at", info["xy"], "lines", info["lines"], "r", info["r"], "c", info["c"])
    print("shared segments:")
    for s, v in sorted(res["shared"].items(), key=lambda kv: (kv[0][0], str(kv[0][1]))):
        a, (p, q) = s[0], tuple(s[1])
        print("   line", a, "from", frac(p), "to", frac(q), "triangles", v)
