"""Adversarial scan (impl_C_review).

Exact rational arithmetic throughout (fractions.Fraction, integer line coefficients).

Targets
-------
(1) sh = 3 at one triple point.  Sector tiling forces the three host rays to be an
    independent set of the 6-cycle of rays, i.e. the ALTERNATING triple.  The earlier
    screen sh3_local.py used the triple A+,B+,C+ which is NOT independent (A+ ~ B+),
    so it could never produce sh = 3 -- the screen was vacuous.  We redo it on the
    correct triple.
(2) sh = 2 on two different lines, for each cyclic distance of the two host rays.
(3) sh = 2 on the two rays of one line (the known equality case).
(4) Max number of shared segments at P over random 6-line configurations (test of sh<=3).

Line = (a,b,c) meaning a*x + b*y + c = 0, integer coefficients.
Triangle (i,j,k) is "empty" iff no other line crosses the interior of the compact
triangle bounded by lines i,j,k.  Empty triangles = triangular faces.
"""
from fractions import Fraction as F
from itertools import combinations
import random, sys

def inter(l1, l2):
    a1, b1, c1 = l1; a2, b2, c2 = l2
    d = a1 * b2 - a2 * b1
    if d == 0:
        return None
    return (F(b1 * c2 - b2 * c1, d), F(c1 * a2 - c2 * a1, d))

def val(l, p):
    return l[0] * p[0] + l[1] * p[1] + l[2]

def empty(lines, tri):
    i, j, k = tri
    vs = [inter(lines[i], lines[j]), inter(lines[i], lines[k]), inter(lines[j], lines[k])]
    if any(v is None for v in vs):
        return None                      # parallel: reject sample
    for idx, L in enumerate(lines):
        if idx in tri:
            continue
        s = [val(L, v) for v in vs]
        if any(x == 0 for x in s):
            return None                  # degenerate: line through a vertex
        if min(s) < 0 < max(s):
            return False
    return True

def line_through(P0, d):
    """line through P0 with direction d=(p,q); normal (q,-p)."""
    a, b = d[1], -d[0]
    c = -(a * P0[0] + b * P0[1])
    if a == 0 and b == 0:
        return None
    return (a, b, c)

def rays_of(lines3):
    """six rays as (angle_proxy, line_index, sign) sorted cyclically.
    Use float angle only to fix the combinatorial cyclic order (robust: the
    base lines are fixed, so the order is fixed)."""
    import math
    out = []
    for i, L in enumerate(lines3):
        d = (L[1], -L[0])            # direction along the line
        ang = math.atan2(d[1], d[0])
        out.append((ang, i, +1))
        out.append((ang + math.pi, i, -1))
    out.sort(key=lambda t: t[0] % (2 * math.pi))
    return out

# ----------------------------------------------------------------- base geometry
A = (0, 1, 0)      # y = 0        rays: 0 deg (+) / 180 (-)
B = (1, -1, 0)     # y = x        rays: 45 (+) / 225 (-)
C = (2, 1, 0)      # y = -2x      rays: atan(-2)= -63.43 (300.9) / 116.6 (-)
BASE = [A, B, C]

# ray offsets in the cyclic 6-cycle, order = [A+ , B+ , C- , A- , B- , C+ ]
ORDER = [(0, +1), (1, +1), (2, -1), (0, -1), (1, -1), (2, +1)]
IDX = {r: i for i, r in enumerate(ORDER)}

def ray_dir(line_i, sign):
    L = BASE[line_i]
    d = (L[1], -L[0])
    if sign == -1:
        d = (-d[0], -d[1])
    return d

def build(hosts, rng):
    """hosts: list of (line_i, sign) triples -> one shared segment per host.
    Returns (lines, six triangles) or None."""
    D = []
    for (li, sg) in hosts:
        d = ray_dir(li, sg)
        t = F(rng.randint(1, 12), rng.randint(1, 3))
        Q = (d[0] * t, d[1] * t)
        dd = (rng.randint(-7, 7), rng.randint(-7, 7))
        if dd == (0, 0):
            return None
        L = line_through(Q, dd)
        if L is None or L[2] == 0:        # through P -> 4-fold, reject
            return None
        D.append(L)
    lines = BASE + D
    # triangles: for host (li, sg) with extra lines the two other base lines
    tris = []
    for h, (li, sg) in enumerate(hosts):
        others = [x for x in (0, 1, 2) if x != li]
        for o in others:
            tris.append((li, o, 3 + h))
    return lines, tris

def scan(hosts, n=4000, seed=0, verbose=False):
    rng = random.Random(seed)
    best, bestrec = -1, None
    hist = {}
    for _ in range(n):
        r = build(hosts, rng)
        if r is None:
            continue
        lines, tris = r
        ok = [empty(lines, t) for t in tris]
        if any(v is None for v in ok):
            continue
        c = sum(1 for v in ok if v)
        hist[c] = hist.get(c, 0) + 1
        if c > best:
            best, bestrec = c, (lines, tris, ok)
            if verbose:
                print("   best", c, [t for t, v in zip(tris, ok) if v], flush=True)
    return best, hist, bestrec

def short(hosts):
    return "+".join(f"{'ABC'[i]}{'+' if s > 0 else '-'}" for i, s in hosts)

if __name__ == "__main__":
    print("cyclic order of rays:", " ".join(f"{'ABC'[i]}{'+' if s>0 else '-'}" for i, s in ORDER))
    print("index map:", {f"{'ABC'[i]}{'+' if s>0 else '-'}": k for (i, s), k in
                         (((i, s), IDX[(i, s)]) for (i, s) in ORDER)})

    # ---- (1) sh = 3 : the only admissible ray triple is the alternating one
    alt1 = [(0, +1), (1, -1), (2, -1)]
    alt2 = [(1, +1), (0, -1), (2, +1)]
    print("\n[1] sh=3, alternating host triple (correct object)")
    for hosts in (alt1, alt2):
        idx = sorted(IDX[h] for h in hosts)
        print(f"  hosts {short(hosts)}  cycle indices {idx} (independent: {all((idx[(k+1)%3]-idx[k])%6>=2 for k in range(3))})")
        best, hist, rec = scan(hosts, n=3000, seed=11, verbose=True)
        print(f"  -> max empty triangles = {best}/6 ; histogram {dict(sorted(hist.items()))}")

    # ---- (1b) the WRONG triple used by the earlier screen
    print("\n[1b] sh=3 with the earlier screen's triple A+ B+ C+ (adjacent -> sector overlap)")
    wrong = [(0, +1), (1, +1), (2, +1)]
    print(f"  hosts {short(wrong)} cycle indices {sorted(IDX[h] for h in wrong)}")
    best, hist, _ = scan(wrong, n=3000, seed=12, verbose=True)
    print(f"  -> max empty triangles = {best}/6 ; histogram {dict(sorted(hist.items()))}")

    # ---- (2) sh = 2 on two different lines, all cyclic distances
    print("\n[2] sh=2 on two DIFFERENT lines (4 empty triangles required)")
    for h1 in [(0, +1), (0, -1)]:
        for h2 in [(1, +1), (1, -1), (2, +1), (2, -1)]:
            d = (IDX[h2] - IDX[h1]) % 6
            best, hist, _ = scan([h1, h2], n=1200, seed=hash((h1, h2)) % 9999)
            print(f"  {short([h1,h2]):8s} distance {d}  max empties {best}/4  hist {dict(sorted(hist.items()))}")

    # ---- (3) sh = 2 on the two rays of one line
    print("\n[3] sh=2 on the two rays of ONE line (known equality case)")
    for li in range(3):
        hosts = [(li, +1), (li, -1)]
        best, hist, rec = scan(hosts, n=1200, seed=100 + li)
        print(f"  {'ABC'[li]}+ and {'ABC'[li]}-  distance 3  max empties {best}/4  hist {dict(sorted(hist.items()))}")
