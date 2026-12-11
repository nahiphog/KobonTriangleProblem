"""Focused probes of the structural predictions of the sector/incidence lemmas.

P1  case A: a run of length >= 3 at P forces (a) the break ray to be the ray of
    line PQ towards Q, (b) Q to be the nearest vertex on that ray, i.e. [P,Q] is
    a segment -- so eps = 1.
P2  case A: c(P) = 3 only with (r,gamma,lengths) = (4,1,[4]).
P3  case B: run lengths are always <= 2, c <= 2.
P4  t3 = 1  : no break is possible, so runs <= 2, r <= 4, c <= 2, and c = 2 only
    on the two OPPOSITE rays of a single line (the report's confinement claim).
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations
from collections import Counter, defaultdict
import sharing_bound_test as S

random.seed(4242)

def caseA_probe(n=4000):
    hist = Counter(); bad = []
    got = 0
    while got < n:
        L = S.sample_caseA()
        if L is None: continue
        d = S.analyze(L)
        if d is None or d['case'] != 'A': continue
        got += 1
        SP, SQ = d['SP'], d['SQ']
        for Sx, tag in ((SP, 'P'), (SQ, 'Q')):
            hist[(Sx['r'], Sx['gamma'], tuple(Sx['lengths']), Sx['c'])] += 1
            if Sx['c'] == 3:
                if not (Sx['r'] == 4 and Sx['gamma'] == 1 and Sx['lengths'] == [4]):
                    bad.append(('c3 shape', tag, Sx['r'], Sx['gamma'], Sx['lengths']))
            if any(L2 >= 3 for L2 in Sx['lengths']) and d['eps'] != 1:
                bad.append(('long run without [PQ]', tag, Sx['lengths'], d['eps']))
        if d['sh'] > 4:
            bad.append(('sh>4', d['sh']))
    print("case A, (r,gamma,lengths,c) histogram:")
    for k, v in sorted(hist.items(), key=lambda kv: -kv[1]):
        print("   ", k, v)
    print("   anomalies:", bad[:10], "total", len(bad))

def caseB_probe(n=4000):
    hist = Counter(); bad = []
    got = 0
    while got < n:
        L = S.sample_caseB()
        if L is None: continue
        d = S.analyze(L)
        if d is None or d['case'] != 'B': continue
        got += 1
        for Sx, tag in ((d['SP'], 'P'), (d['SQ'], 'Q')):
            hist[(Sx['r'], Sx['gamma'], tuple(Sx['lengths']), Sx['c'])] += 1
            if any(L2 > 2 for L2 in Sx['lengths']):
                bad.append(('run>2', tag, Sx['lengths']))
            if Sx['c'] > 2:
                bad.append(('c>2', tag, Sx['c']))
        if d['sh'] > 4:
            bad.append(('sh>4', d['sh']))
    print("case B, (r,gamma,lengths,c) histogram:")
    for k, v in sorted(hist.items(), key=lambda kv: -kv[1]):
        print("   ", k, v)
    print("   anomalies:", bad[:10], "total", len(bad))

# ---------------------------------------------------------------- t3 = 1 ----

def line_through(P, ang):
    u, v = math.cos(ang), math.sin(ang)
    a, b = -v, u
    return (a, b, -(a * P[0] + b * P[1]))

def randline():
    while True:
        a = random.uniform(-1, 1); b = random.uniform(-1, 1)
        if abs(a) + abs(b) > 0.3:
            return (a, b, random.uniform(-1, 1))

def one_tp_probe(n=4000):
    """t3 = 1: exactly one triple point; record (r,gamma,lengths,c) and the rays."""
    hist = Counter(); bad = []; got = 0; tries = 0
    while got < n and tries < 200 * n:
        tries += 1
        P = (random.uniform(-1, 1), random.uniform(-1, 1))
        L = [line_through(P, random.uniform(0, math.pi)) for _ in range(3)]
        L += [randline() for _ in range(13)]
        # count multiple points
        ok, d = one_tp_analyze(L)
        if not ok: continue
        got += 1
        SP = d
        hist[(SP['r'], SP['gamma'], tuple(SP['lengths']), SP['c'])] += 1
        if SP['c'] > 2: bad.append(('c>2', SP['c'], SP['r'], SP['lengths']))
        if any(L2 > 2 for L2 in SP['lengths']):
            bad.append(('run>2', SP['lengths']))
        if SP['c'] == 2:
            rays = SP['rays_shared']
            if len(rays) == 2:
                a, b = rays
                if a[0] != b[0] or a[1] == b[1]:
                    bad.append(('c=2 not on opposite rays of one line', rays))
    print("t3=1, (r,gamma,lengths,c) histogram:")
    for k, v in sorted(hist.items(), key=lambda kv: -kv[1]):
        print("   ", k, v)
    print("   anomalies:", bad[:10], "total", len(bad))

def one_tp_analyze(L):
    m = len(L)
    pts = {}
    for i, j in combinations(range(m), 2):
        P = S.inter(L, i, j)
        if P is None: return False, None
        pts[(i, j)] = P; pts[(j, i)] = P
    # multiple points: pairs sharing a line
    keys = list(combinations(range(m), 2))
    parent = {k: k for k in keys}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(x, y):
        x, y = find(x), find(y)
        if x != y: parent[x] = y
    for i in range(m):
        rest = [j for j in range(m) if j != i]
        for j, k in combinations(rest, 2):
            A, B = pts[(i, j)], pts[(i, k)]
            if abs(A[0] - B[0]) < S.TOL and abs(A[1] - B[1]) < S.TOL:
                union((min(i, j), max(i, j)), (min(i, k), max(i, k)))
    cl = defaultdict(list)
    for k in keys: cl[find(k)].append(k)
    multi = []
    for rep, ks in cl.items():
        lines = set()
        for (i, j) in ks: lines.add(i); lines.add(j)
        if len(lines) >= 3:
            multi.append((pts[rep], sorted(lines)))
    if len(multi) != 1 or len(multi[0][1]) != 3: return False, None
    P, Plines = multi[0]

    def param(i, Pt):
        a, b, c = L[i]; d = (-b, a)
        return Pt[0] * d[0] + Pt[1] * d[1]
    order = {}
    for i in range(m):
        order[i] = sorted(((param(i, pts[(i, j)]), j) for j in range(m) if j != i))
    pos = [dict() for _ in range(m)]
    for i in range(m):
        blk = -1; last = None
        for t, j in order[i]:
            if last is None or abs(t - last[0]) > 1e-6:
                blk += 1; last = (t, j)
            pos[i][j] = blk
    tri = []
    for a, b, c in combinations(range(m), 3):
        if abs(pos[a][b] - pos[a][c]) != 1: continue
        if abs(pos[b][a] - pos[b][c]) != 1: continue
        if abs(pos[c][a] - pos[c][b]) != 1: continue
        tri.append((a, b, c))
    # shared segments
    owner = defaultdict(int)
    for t in tri:
        for a in t:
            o = [x for x in t if x != a]
            s1 = (round(pts[(a, o[0])][0], 7), round(pts[(a, o[0])][1], 7))
            s2 = (round(pts[(a, o[1])][0], 7), round(pts[(a, o[1])][1], 7))
            owner[(a, frozenset((s1, s2)))] += 1
    shared = [k for k, v in owner.items() if v > 1]
    # sectors
    rays = []
    for l in Plines:
        a, b, c = L[l]
        d = math.atan2(-a, b)
        rays += [(d % (2 * math.pi), l, +1), ((d + math.pi) % (2 * math.pi), l, -1)]
    rays.sort()
    angs = [r[0] for r in rays]
    def ray_index(ang):
        best, bi = 9e9, -1
        for k, r in enumerate(angs):
            dd = abs((ang - r + math.pi) % (2 * math.pi) - math.pi)
            if dd < best: best, bi = dd, k
        return bi
    occ = set()
    for t in tri:
        common = [x for x in t if x in Plines]
        if len(common) != 2: continue
        w = [x for x in t if x not in Plines][0]
        V = [pts[(x, w)] for x in common]
        a1 = math.atan2(V[0][1] - P[1], V[0][0] - P[0])
        a2 = math.atan2(V[1][1] - P[1], V[1][0] - P[0])
        k1, k2 = ray_index(a1), ray_index(a2)
        if (k2 - k1) % 6 == 1: k = k1
        elif (k1 - k2) % 6 == 1: k = k2
        else: return False, None
        occ.add(k)
    r = len(occ)
    c = sum(1 for k in range(6) if k in occ and (k - 1) % 6 in occ)
    if r == 0: gamma, lengths = 0, []
    elif r == 6: gamma, lengths = 1, [6]
    else:
        gamma = sum(1 for k in range(6) if k in occ and (k - 1) % 6 not in occ)
        lengths = []
        for k in range(6):
            if k in occ and (k - 1) % 6 not in occ:
                L2 = 1
                while (k + L2) % 6 in occ: L2 += 1
                lengths.append(L2)
        lengths.sort(reverse=True)
    shared_rays = []
    kP = (round(P[0], 7), round(P[1], 7))
    for (i, s) in shared:
        if kP in s:
            other = [p for p in s if p != kP][0]
            # which ray?
            for k, (ang, l, sgn) in enumerate(rays):
                if l != i: continue
                u = (math.cos(ang), math.sin(ang))
                dvec = (other[0] - P[0], other[1] - P[1])
                if dvec[0] * u[0] + dvec[1] * u[1] > 0:
                    shared_rays.append((i, k))
    return True, dict(r=r, c=c, gamma=gamma, lengths=lengths, rays_shared=shared_rays)

if __name__ == '__main__':
    print("=== P1/P2/P3: two triple points ===", flush=True)
    caseA_probe(3000)
    caseB_probe(3000)
    print()
    print("=== P4: one triple point ===", flush=True)
    one_tp_probe(3000)
