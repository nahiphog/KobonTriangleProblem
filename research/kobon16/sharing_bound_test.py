"""
Verification of the sector/incidence bound for two triple points.

Theory being tested (see .cluster/kobon-n16-proof/subagent_01.md):

  (L1) at a triple point P the two sides of a triangular sector on ray rho are
       [P, v(rho)] where v(rho) is the NEAREST vertex on that ray;
  (L2) a segment [P,v] is shared  <=>  both sectors adjacent to that ray are
       triangular.  Hence c(P) = #{rays with both adjacent sectors occupied}
       = r(P) - gamma(P)  (gamma = number of maximal cyclic runs of occupied
       sectors), for r(P) < 6;
  (L3) two adjacent occupied sectors with DIFFERENT closing lines force the
       intermediate nearest vertex to be a triple point; with only P,Q present
       that vertex must be Q, so the ray must lie on line PQ.
  (L4) therefore a run without a "break" has length <= 2, runs are <= 4 in
       case A (P,Q share a line) and <= 2 in case B (they do not);
  (T)  sh = c(P) + c(Q) - eps <= 4, where eps = 1 iff [P,Q] is shared.

Run:  python sharing_bound_test.py [nsamples]
"""

import sys, math, random
from itertools import combinations
from collections import Counter, defaultdict

random.seed(20260105)
TOL = 1e-7

# ---------------------------------------------------------------- geometry ---

def inter(L, i, j):
    a, b = L[i], L[j]
    d = a[0] * b[1] - a[1] * b[0]
    if abs(d) < 1e-12:
        return None
    return ((a[1] * b[2] - a[2] * b[1]) / d, (a[2] * b[0] - a[0] * b[2]) / d)

def randline():
    while True:
        a = random.uniform(-1, 1); b = random.uniform(-1, 1)
        if abs(a) + abs(b) > 0.3:
            return (a, b, random.uniform(-1, 1))

def line_through(P, ang):
    u, v = math.cos(ang), math.sin(ang)
    a, b = -v, u
    return (a, b, -(a * P[0] + b * P[1]))

def line_through_pts(P, Q):
    return (P[1] - Q[1], Q[0] - P[0], P[0] * Q[1] - Q[0] * P[1])

# ---------------------------------------------------------------- analysis ---

def analyze(L):
    """Return a dict with all diagnostics, or None if degenerate/unsuitable."""
    m = len(L)
    pts = {}
    for i, j in combinations(range(m), 2):
        P = inter(L, i, j)
        if P is None:
            return None                     # parallel pair: skip (handled separately)
        pts[(i, j)] = P; pts[(j, i)] = P

    # ---- cluster intersection points (only pairs sharing a line can coincide)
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
            if abs(A[0] - B[0]) < TOL and abs(A[1] - B[1]) < TOL:
                union((min(i, j), max(i, j)), (min(i, k), max(i, k)))
    clusters = defaultdict(list)
    for k in keys:
        clusters[find(k)].append(k)
    info = []
    for rep, ks in clusters.items():
        lines = set()
        for (i, j) in ks:
            lines.add(i); lines.add(j)
        info.append((pts[rep], sorted(lines)))
    multidict = [x for x in info if len(x[1]) >= 3]
    if any(len(x[1]) >= 4 for x in info):
        return None                          # quadruple point: not our case
    if len(multidict) != 2:
        return None
    P, Plines = multidict[0]
    Q, Qlines = multidict[1]
    if len(Plines) != 3 or len(Qlines) != 3:
        return None
    shared_line = [l for l in Plines if l in Qlines]

    # ---- blocks (position of each vertex along each line)
    def param(i, Pt):
        a, b, c = L[i]
        d = (-b, a)
        return Pt[0] * d[0] + Pt[1] * d[1]
    order = {}
    for i in range(m):
        arr = sorted(((param(i, pts[(i, j)]), j) for j in range(m) if j != i))
        order[i] = arr
    pos = [dict() for _ in range(m)]
    for i in range(m):
        blk = -1; last = None
        for t, j in order[i]:
            if last is None or abs(t - last[0]) > 1e-6:
                blk += 1; last = (t, j)
            pos[i][j] = blk

    # ---- triangles
    tri = []
    for a, b, c in combinations(range(m), 3):
        if abs(pos[a][b] - pos[a][c]) != 1: continue
        if abs(pos[b][a] - pos[b][c]) != 1: continue
        if abs(pos[c][a] - pos[c][b]) != 1: continue
        tri.append((a, b, c))

    # ---- segments and shared segments
    segs = set()
    for i in range(m):
        uniq = []
        for t, j in order[i]:
            if not uniq or abs(t - uniq[-1]) > 1e-6:
                uniq.append(t)
        for k in range(len(uniq) - 1):
            segs.add((i, frozenset((round(uniq[k], 7), round(uniq[k + 1], 7)))))
    owner = defaultdict(int)
    for t in tri:
        for a in t:
            o = [x for x in t if x != a]
            s1 = (round(pts[(a, o[0])][0], 7), round(pts[(a, o[0])][1], 7))
            s2 = (round(pts[(a, o[1])][0], 7), round(pts[(a, o[1])][1], 7))
            owner[(a, frozenset((s1, s2)))] += 1
    shared = [k for k, v in owner.items() if v > 1]

    # ---- sectors at a triple point
    def sector_data(P, lines):
        rays = []
        for l in lines:
            a, b, c = L[l]
            d = math.atan2(-a, b)          # direction of the line
            rays += [d % (2 * math.pi), (d + math.pi) % (2 * math.pi)]
        rays.sort()
        occ = set(); runs = []

        def ray_index(ang):
            best, bi = 9e9, -1
            for k, r in enumerate(rays):
                d = abs((ang - r + math.pi) % (2 * math.pi) - math.pi)
                if d < best: best, bi = d, k
            return bi

        tri_at = []
        for t in tri:
            common = [x for x in t if x in lines]
            if len(common) < 2: continue
            others = [x for x in t if x not in lines]
            if len(others) != 1: continue
            w = others[0]
            V = [pts[(x, w)] for x in common]
            angs = [math.atan2(V[k][1] - P[1], V[k][0] - P[0]) for k in range(2)]
            ka, kb = ray_index(angs[0]), ray_index(angs[1])
            if (kb - ka) % 6 == 1:
                k = ka
            elif (ka - kb) % 6 == 1:
                k = kb
            else:
                return None               # angle not inside a single sector
            occ.add(k)
            tri_at.append((k, tuple(common), w))
        r = len(occ)
        c = sum(1 for k in range(6) if k in occ and (k - 1) % 6 in occ)
        # cyclic runs
        if r == 0:
            gamma = 0; lengths = []
        elif r == 6:
            gamma = 1; lengths = [6]
        else:
            gamma = sum(1 for k in range(6) if k in occ and (k - 1) % 6 not in occ)
            lengths = []
            for k in range(6):
                if k in occ and (k - 1) % 6 not in occ:      # start of a run
                    L2 = 1
                    while (k + L2) % 6 in occ:
                        L2 += 1
                    lengths.append(L2)
            lengths.sort(reverse=True)
        return dict(P=P, rays=rays, occ=occ, r=r, c=c, gamma=gamma,
                    lengths=lengths, tri_at=tri_at)

    SP = sector_data(P, Plines)
    SQ = sector_data(Q, Qlines)
    if SP is None or SQ is None:
        return None

    # ---- shared segments with an endpoint at P / at Q
    def key(Pt): return (round(Pt[0], 7), round(Pt[1], 7))
    kP, kQ = key(P), key(Q)
    cP = sum(1 for (i, s) in shared if kP in s)
    cQ = sum(1 for (i, s) in shared if kQ in s)
    eps = 1 if any(kP in s and kQ in s for (i, s) in shared) else 0
    # shared segments whose endpoint is neither P nor Q
    other = sum(1 for (i, s) in shared
                if kP not in s and kQ not in s)

    return dict(T=len(tri), sh=len(shared), cP=cP, cQ=cQ, eps=eps, other=other,
                SP=SP, SQ=SQ, case='A' if shared_line else 'B',
                shared_line=shared_line, P=P, Q=Q, Plines=Plines, Qlines=Qlines)

# ---------------------------------------------------------------- generator ---

def sample_caseA():
    P = (random.uniform(-1, 1), random.uniform(-1, 1))
    Q = (random.uniform(-1, 1), random.uniform(-1, 1))
    if abs(P[0] - Q[0]) + abs(P[1] - Q[1]) < 0.5:
        return None
    L = [line_through_pts(P, Q)]
    angs = random.sample(range(1, 180), 4)
    L.append(line_through(P, math.radians(angs[0]) + random.uniform(0, 0.01)))
    L.append(line_through(P, math.radians(angs[1]) + random.uniform(0, 0.01)))
    L.append(line_through(Q, math.radians(angs[2]) + random.uniform(0, 0.01)))
    L.append(line_through(Q, math.radians(angs[3]) + random.uniform(0, 0.01)))
    L += [randline() for _ in range(11)]
    return L

def sample_caseB():
    P = (random.uniform(-1, 1), random.uniform(-1, 1))
    Q = (random.uniform(-1, 1), random.uniform(-1, 1))
    if abs(P[0] - Q[0]) + abs(P[1] - Q[1]) < 0.5:
        return None
    L = [line_through(P, random.uniform(0, math.pi)) for _ in range(3)]
    L += [line_through(Q, random.uniform(0, math.pi)) for _ in range(3)]
    L += [randline() for _ in range(10)]
    return L

# ------------------------------------------------------------------- driver ---

def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    stats = Counter()
    viol = []
    maxsh = Counter()
    rc = Counter()
    runlen = Counter()
    for case, gen in (('A', sample_caseA), ('B', sample_caseB)):
        got = 0; tries = 0
        while got < n and tries < 60 * n:
            tries += 1
            L = gen()
            if L is None: continue
            d = analyze(L)
            if d is None: continue
            if d['case'] != case:
                continue
            got += 1
            SP, SQ = d['SP'], d['SQ']
            # --- consistency checks
            if SP['c'] != d['cP']: viol.append(('cP', case, SP['c'], d['cP']))
            if SQ['c'] != d['cQ']: viol.append(('cQ', case, SQ['c'], d['cQ']))
            for S, cc in ((SP, d['cP']), (SQ, d['cQ'])):
                if S['r'] < 6 and S['c'] != S['r'] - S['gamma']:
                    viol.append(('r-gamma', case, S['r'], S['gamma'], S['c']))
            if d['other'] != 0: viol.append(('other-endpoint', case, d['other']))
            sh2 = d['cP'] + d['cQ'] - d['eps']
            if sh2 != d['sh']: viol.append(('shid', case, sh2, d['sh']))
            if d['sh'] > 4: viol.append(('sh>4', case, d['sh']))
            if SP['r'] > 4 or SQ['r'] > 4: viol.append(('r>4', case, SP['r'], SQ['r']))
            if case == 'B' and (SP['c'] > 2 or SQ['c'] > 2):
                viol.append(('caseB c>2', case, SP['c'], SQ['c']))
            if case == 'A' and (SP['c'] > 3 or SQ['c'] > 3):
                viol.append(('caseA c>3', case, SP['c'], SQ['c']))
            if case == 'A' and SP['c'] == 3 and SQ['c'] == 3:
                viol.append(('A 3,3', case,))
            if case == 'A' and SP['c'] == 3 and d['eps'] != 1:
                viol.append(('A c=3 without [PQ]', case,))
            for S in (SP, SQ):
                for L2 in S['lengths']:
                    runlen[(case, L2)] += 1
                if case == 'B' and any(L2 > 2 for L2 in S['lengths']):
                    viol.append(('B long run', case, S['lengths']))
                if case == 'A' and any(L2 > 4 for L2 in S['lengths']):
                    viol.append(('A long run', case, S['lengths']))
            maxsh[(case, d['sh'])] += 1
            rc[(case, d['cP'], SP['r'], d['cQ'], SQ['r'])] += 1
            stats[(case, d['eps'])] += 1
    print("samples per case:", n)
    print("case/eps counts:", dict(stats))
    print("sh distribution:", dict(sorted(maxsh.items())))
    print("run lengths (case,len):", dict(sorted(runlen.items())))
    print("violations:", len(viol))
    for v in viol[:20]: print("   ", v)
    print("\n(r,c) joint distribution, top 25 (case, cP, rP, cQ, rQ):")
    for k, v in sorted(rc.items(), key=lambda kv: -kv[1])[:25]:
        print("   ", k, v)

if __name__ == '__main__':
    main()
