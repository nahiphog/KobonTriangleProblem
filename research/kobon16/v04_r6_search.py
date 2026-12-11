"""v04_r6_search.py -- find 6-line configurations with r(P)=6 (all six sectors at a
triple point triangular), exactly.

Setup: three concurrent lines A,B,C through the origin; six rays, six sectors.
A sector is a triangular cell iff its two boundary rays are met by ONE line at the
nearest vertex of each ray.  So a "closing" line crossing three consecutive rays
closes the two sectors between them.

Consequence used later: if r(P)=6 then every segment [P,u_i] is a side of both
sector triangles adjacent to ray i, so sh(P)=6 when the six u_i are distinct
double points.  r(P)=6 is therefore an immediate counterexample to any claim of
the form "sh <= 4" or "sh <= 2".
"""
import math
import sys
from itertools import combinations
from fractions import Fraction as F

sys.path.insert(0, "research/kobon16")
from v04_engine import analyze, norm_line, inter

P0 = (F(0), F(0))


def ray_table(conc):
    """list of (line_index, sign, angle) for the six rays, in cyclic order"""
    rays = []
    for j, (a, b, c) in enumerate(conc):
        for sgn in (+1, -1):
            d = (-b * sgn, a * sgn)
            ang = math.degrees(math.atan2(d[1], d[0])) % 360.0
            rays.append((j, sgn, ang, d))
    rays.sort(key=lambda z: z[2])
    return rays


def crossing(conc, rays, line):
    """which ray of each concurrent line does `line` cross?
    returns the list of global ray indices, or None if parallel to one of them"""
    idx = []
    for j, (a, b, c) in enumerate(conc):
        Q = inter((a, b, c), line)
        if Q is None:
            return None
        xn, yn, dd = Q
        d = (-b, a)
        t = d[0] * xn + d[1] * yn
        if t == 0:
            return None                 # passes through P -> not a closing line
        sgn = +1 if t > 0 else -1
        for g, (jj, ss, ang, dd2) in enumerate(rays):
            if jj == j and ss == sgn:
                idx.append(g)
                break
    return idx


def sectors_covered(conc, rays, line):
    idx = crossing(conc, rays, line)
    if idx is None:
        return None
    s = set(idx)
    if len(s) != 3:
        return None
    for k in range(6):
        if s == {(k + t) % 6 for t in range(3)}:
            return frozenset((k, (k + 1) % 6))
    return None


def find_r6(conc, cand, maxsols=6):
    rays = ray_table(conc)
    good = {}
    for ln in cand:
        cov = sectors_covered(conc, rays, ln)
        if cov:
            good.setdefault(ln, cov)
    keys = sorted(good)
    sols = []
    for t in combinations(keys, 3):
        cov = set()
        ok = True
        for ln in t:
            for s in good[ln]:
                if s in cov:
                    ok = False
                    break
                cov.add(s)
            if not ok:
                break
        if not ok or len(cov) != 6:
            continue
        L = list(conc) + list(t)
        r = analyze(L)
        if not r["ok"] or len(r["tps"]) != 1:
            continue
        info = list(r["per_point"].values())[0]
        if info["r"] == 6 and r["sh"] == 6:
            sols.append((t, r))
            if len(sols) >= maxsols:
                break
    return sols, len(good)


CONCS = {
    "slopes 0,1,-1":     [(0, 1, 0), (1, -1, 0), (1, 1, 0)],
    "slopes 0,1/2,-2":   [(0, 1, 0), (1, -2, 0), (2, 1, 0)],
    "slopes 1/2,2,-1/2": [(1, -2, 0), (2, -1, 0), (1, 2, 0)],
    "slopes 1,2,-1":     [(1, -1, 0), (2, -1, 0), (1, 1, 0)],
    "slopes 0,1,-2":     [(0, 1, 0), (1, -1, 0), (2, 1, 0)],
}

cand = []
for a in range(-6, 7):
    for b in range(-6, 7):
        if a == 0 and b == 0:
            continue
        for c in range(-6, 0):
            cand.append(norm_line((a, b, c)))
cand += [(-a, -b, -c) for (a, b, c) in cand]
cand = sorted(set(cand))
print("candidate closing lines:", len(cand))

allsol = []
for name, conc in CONCS.items():
    sols, ngood = find_r6(conc, cand)
    print("\n%-22s useful(closing 2 sectors) = %d   r6-solutions = %d" % (name, ngood, len(sols)))
    for t, r in sols[:4]:
        info = list(r["per_point"].values())[0]
        print("   closing", t, "-> T=%d sh=%d r=%d c=%d" % (r["T"], r["sh"], info["r"], info["c"]))
    allsol += [(name, conc, t, r) for t, r in sols]

print("\ntotal r(P)=6 six-line configurations found:", len(allsol))
if allsol:
    name, conc, t, r = allsol[0]
    print("\nfirst solution:", name, conc, "+", t)
    for s, v in r["shared"].items():
        print("   shared segment on line", s[0], "used by", v)
