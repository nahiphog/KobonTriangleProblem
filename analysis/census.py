"""census.py -- exact census of (T, t3, c, sh, m) across construction families.

Families
  one        one triple point, 13 random lines
  two        two disjoint triple points
  twoshared  two triple points sharing a line
  disj_k     k disjoint triple points (k = 3..5), c = 3k
  chain_k    k triple points in a chain, c = 2k+1
  star_k     k triple points on one common line, c = 2k+1

Every arrangement is analysed exactly with canon.stats; parallel-free only.
Output: analysis/out/census.jsonl
"""
import json
import os
import random
import sys
from fractions import Fraction as F
from math import gcd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import canon

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
M = 40
RR = 25


def norm_line(t):
    a, b, c = (F(x) for x in t)
    den = 1
    for v in (a, b, c):
        den = den * v.denominator // gcd(den, v.denominator)
    ia, ib, ic = int(a * den), int(b * den), int(c * den)
    g = gcd(gcd(abs(ia), abs(ib)), abs(ic))
    if g:
        ia, ib, ic = ia // g, ib // g, ic // g
    return (ia, ib, ic)


def rand_line(rng):
    while True:
        a = rng.randint(-M, M)
        b = rng.randint(-M, M)
        c = rng.randint(-2 * M, 2 * M)
        if a or b:
            return norm_line((a, b, c))


def rand_point(rng):
    return (F(rng.randint(-RR, RR)), F(rng.randint(-RR, RR)))


def line_through(P, Q):
    x1, y1 = P
    x2, y2 = Q
    return norm_line((y1 - y2, x2 - x1, x1 * y2 - x2 * y1))


def line_dir(P, u, v):
    x, y = P
    a, b = F(v), F(-u)
    if a == 0 and b == 0:
        return None
    return norm_line((a, b, -(a * x + b * y)))


def rand_dir_through(rng, P, forbidden=None):
    for _ in range(200):
        L = line_dir(P, rng.randint(-5, 5), rng.randint(-5, 5))
        if L is None:
            continue
        if forbidden and any(L[0] * g[1] - L[1] * g[0] == 0 for g in forbidden):
            continue
        return L
    return None


def fill(rng, core):
    n = 16 - len(core)
    return list(core) + [rand_line(rng) for _ in range(n)]


def build_one(rng):
    P = rand_point(rng)
    core = [rand_dir_through(rng, P) for _ in range(3)]
    if any(c is None for c in core):
        return None
    return fill(rng, core)


def build_two(rng, shared=False):
    if shared:
        P, Q = rand_point(rng), rand_point(rng)
        if P == Q:
            return None
        core = [line_through(P, Q)]
        core += [rand_dir_through(rng, P) for _ in range(2)]
        core += [rand_dir_through(rng, Q) for _ in range(2)]
        if any(c is None for c in core):
            return None
        return fill(rng, core)
    P, Q = rand_point(rng), rand_point(rng)
    core = [rand_dir_through(rng, P) for _ in range(3)]
    core += [rand_dir_through(rng, Q) for _ in range(3)]
    if any(c is None for c in core):
        return None
    return fill(rng, core)


def build_disjoint(rng, k):
    core = []
    for _ in range(k):
        P = rand_point(rng)
        core += [rand_dir_through(rng, P) for _ in range(3)]
    if any(c is None for c in core):
        return None
    return fill(rng, core)


def build_chain(rng, k):
    pts = [rand_point(rng) for _ in range(k)]
    core = []
    for i, P in enumerate(pts):
        if i + 1 < k:
            L = line_through(P, pts[i + 1])
            if L is None:
                return None
            core.append(L)
        extra = 1 if 0 < i < k - 1 else 2
        for _ in range(extra):
            L = rand_dir_through(rng, P)
            if L is None:
                return None
            core.append(L)
    return fill(rng, core)


def build_star(rng, k):
    base = rand_line(rng)
    pts = []
    for _ in range(k):
        L = rand_line(rng)
        d = base[0] * L[1] - base[1] * L[0]
        if d == 0:
            return None
        P = (F(base[1] * L[2] - L[1] * base[2], d),
             F(base[2] * L[0] - L[2] * base[0], d))
        if P in pts:
            return None
        pts.append(P)
    core = [base]
    for P in pts:
        a = rand_dir_through(rng, P, forbidden=[base])
        b = rand_dir_through(rng, P, forbidden=[base, a] if a else [base])
        if a is None or b is None:
            return None
        core += [a, b]
    return fill(rng, core)


def record(mode, L):
    try:
        r = canon.stats(L)
    except AssertionError:
        return None
    if not r.get("ok"):
        return None
    d = {k: r.get(k) for k in ("T", "S", "used", "sh", "m", "t3", "t4", "c", "p", "w",
                               "sh_multi", "sh_maxline", "sh_lines")}
    d["mode"] = mode
    return d


def run_family(mode, n, seed, builder):
    rng = random.Random(seed)
    out, tries = [], 0
    while len(out) < n and tries < 300 * n:
        tries += 1
        L = builder(rng)
        if not L or len(L) != 16:
            continue
        r = record(mode, L)
        if r is None or r["p"]:
            continue
        out.append(r)
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    rows = []
    rows += run_family("one", n, seed, build_one)
    rows += run_family("two", n, seed + 1, lambda rng: build_two(rng, False))
    rows += run_family("twoshared", n, seed + 2, lambda rng: build_two(rng, True))
    for k in (3, 4, 5):
        rows += run_family("disj%d" % k, n // 2, seed + 10 + k,
                           lambda rng, k=k: build_disjoint(rng, k))
        rows += run_family("chain%d" % k, n // 2, seed + 20 + k,
                           lambda rng, k=k: build_chain(rng, k))
        rows += run_family("star%d" % k, n // 2, seed + 30 + k,
                           lambda rng, k=k: build_star(rng, k))
    with open(os.path.join(OUT, "census.jsonl"), "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    from collections import Counter
    print("rows", len(rows), Counter(r["mode"] for r in rows))


if __name__ == "__main__":
    main()
