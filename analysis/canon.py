"""canon.py -- canonical exact statistics for Kobon line arrangements.

Independent of research/kobon16/v04_engine.py (written from scratch here so the
two can be cross-checked).  Everything is exact: lines are primitive integer
triples a*x + b*y + c = 0, intersections are canonical points (xn, yn, d) with
d > 0 and gcd = 1, and all ordering uses rationals.

Quantities
----------
T        triangular faces
S        bounded segments          (S = n(n-2) - sum_v m_v(m_v-2) - 2*parallels)
used     segments that are a side of >= 1 triangle
sh       segments that are a side of >= 2 triangles
m        missing segments = S - used        (identity: m = S + sh - 3T)
t3,t4..  vertices of multiplicity 3,4,..
c        lines that pass through >= 1 vertex of multiplicity >= 3
sh_multi shared segments with an endpoint of multiplicity >= 3
p        parallel pairs
per_point[P] = {lines, r, c}   r = #triangles with >= 2 lines through P
"""
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict
from math import gcd


DEN_CAP = 10 ** 7


def _rat(x):
    if isinstance(x, F):
        return x
    if isinstance(x, int):
        return F(x)
    return F(x).limit_denominator(DEN_CAP)


def norm(t):
    """Primitive integer triple for the rational line t = (a,b,c)."""
    a, b, c = (_rat(x) for x in t)
    den = 1
    for v in (a, b, c):
        den = den * v.denominator // gcd(den, v.denominator)
    ia, ib, ic = int(a * den), int(b * den), int(c * den)
    g = gcd(gcd(abs(ia), abs(ib)), abs(ic))
    if g:
        ia, ib, ic = ia // g, ib // g, ic // g
    # canonical sign: first nonzero coordinate positive
    for v in (ia, ib, ic):
        if v:
            if v < 0:
                ia, ib, ic = -ia, -ib, -ic
            break
    return (ia, ib, ic)


def inter(A, B):
    a1, b1, c1 = A
    a2, b2, c2 = B
    d = a1 * b2 - a2 * b1
    if d == 0:
        return None
    xn = b1 * c2 - b2 * c1
    yn = c1 * a2 - c2 * a1
    if d < 0:
        d, xn, yn = -d, -xn, -yn
    g = gcd(gcd(abs(xn), abs(yn)), d)
    return (xn // g, yn // g, d // g)


def stats(lines, want_detail=False, den_cap=None):
    global DEN_CAP
    if den_cap is not None:
        DEN_CAP = den_cap
    L = [norm(t) for t in lines]
    n = len(L)
    out = {"n": n}
    par = [(i, j) for i, j in combinations(range(n), 2)
           if L[i][0] * L[j][1] - L[i][1] * L[j][0] == 0]
    parset = {frozenset(p) for p in par}
    out["p"] = len(par)
    pts = {}
    for i, j in combinations(range(n), 2):
        if frozenset((i, j)) in parset:
            continue
        P = inter(L[i], L[j])
        pts[(i, j)] = P
        pts[(j, i)] = P

    at = defaultdict(set)
    for (i, j), P in pts.items():
        at[P].update((i, j))
    mult = {P: len(s) for P, s in at.items()}

    # order of vertices along each line: exact rational parameter
    order = [[] for _ in range(n)]
    for i in range(n):
        a, b, _ = L[i]
        arr = []
        for j in range(n):
            if j == i or frozenset((i, j)) in parset:
                continue
            xn, yn, d = pts[(i, j)]
            arr.append((F(-b * xn + a * yn, d), j, pts[(i, j)]))
        arr.sort(key=lambda z: z[0])
        order[i] = arr

    pos = [{} for _ in range(n)]
    blocks = [[] for _ in range(n)]
    for i in range(n):
        blk = -1
        last = None
        for _, j, P in order[i]:
            if P != last:
                blk += 1
                last = P
                blocks[i].append(P)
            pos[i][j] = blk

    segs = set()
    for i in range(n):
        for k in range(len(blocks[i]) - 1):
            segs.add((i, frozenset((blocks[i][k], blocks[i][k + 1]))))

    tri = []
    for a, b, c in combinations(range(n), 3):
        if (frozenset((a, b)) in parset or frozenset((a, c)) in parset
                or frozenset((b, c)) in parset):
            continue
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
            owner[(a, frozenset((pts[(a, o[0])], pts[(a, o[1])])))].append(t)

    shared = {s: v for s, v in owner.items() if len(v) >= 2}
    tps = [tuple(sorted(at[P])) for P in mult if mult[P] >= 3]
    clines = set()
    for t in tps:
        clines.update(t)

    sh_multi = 0
    for s, v in shared.items():
        ends = tuple(s[1])
        if any(mult.get(e, 0) >= 3 for e in ends):
            sh_multi += 1
    per_line = defaultdict(int)
    for s in shared:
        per_line[s[0]] += 1

    out.update({
        "ok": True,
        "T": len(tri),
        "S": len(segs),
        "used": len(owner),
        "sh": len(shared),
        "m": len(segs) - len(owner),
        "t3": sum(1 for P in mult if mult[P] == 3),
        "t4": sum(1 for P in mult if mult[P] == 4),
        "tmulti": sum(1 for P in mult if mult[P] >= 3),
        "c": len(clines),
        "sh_multi": sh_multi,
        "sh_maxline": max(per_line.values()) if per_line else 0,
        "sh_lines": len(per_line),
        "w": n * (n - 2) - 3 * len(tri),
    })
    assert 3 * out["T"] == out["used"] + out["sh"], "3T = used + sh failed"
    assert out["m"] == out["S"] + out["sh"] - 3 * out["T"], "m identity failed"
    _expect = n * (n - 2) - sum(mult[P] * (mult[P] - 2)
                                for P in mult if mult[P] >= 3) - 2 * len(par)
    assert out["S"] == _expect, "S identity failed: %d != %d" % (out["S"], _expect)

    if want_detail:
        out["_pos"] = pos
        out["_blocks"] = blocks
        out["_pts"] = pts
        out["_mult"] = mult
        out["_L"] = L
        out["_at"] = at
        out["_segs"] = segs
        out["_owner"] = owner
        per = {}
        for P, ss in at.items():
            if len(ss) < 3:
                continue
            here = tuple(sorted(ss))
            hs = set(here)
            r = sum(1 for t in tri if len(set(t) & hs) >= 2)
            cs = [s for s in shared if s[0] in hs and P in s[1]]
            per[P] = {"lines": here, "r": r, "c": len(cs)}
        out["per_point"] = per
        out["c_max"] = max([p["c"] for p in per.values()], default=0)
        out["tri"] = tri
        out["shared"] = shared
        out["mult"] = mult
    return out


def load_lines(path):
    """Read a JSON arrangement file or a list of lines."""
    import json
    d = json.load(open(path))
    if isinstance(d, dict):
        return d["lines"], d
    if isinstance(d, list):
        return d[0]["lines"] if isinstance(d[0], dict) else d, d
    raise ValueError(path)
