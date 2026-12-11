import sys, json, time
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from stats_exact import inter, crosses
from kobon import all_triangles
from augment import base_triangles

EPS = F(1, 500)

def canon(l):
    a, b, c = l
    if a != 0:
        return (F(1), b / a, c / a)
    if b != 0:
        return (F(0), F(1), c / b)
    return (F(0), F(0), F(1))

def line_through(P, Q):
    x1, y1 = P; x2, y2 = Q
    return (y1 - y2, x2 - x1, x1*y2 - x2*y1)

def vertices(L):
    out = []
    for i, j in combinations(range(len(L)), 2):
        P = inter(L[i], L[j])
        if P is not None:
            out.append(P)
    return list(set(out))

def candidates(L, cap=4000):
    V = vertices(L)
    out = {}
    for P, Q in combinations(V, 2):
        a, b, c = line_through(P, Q)
        scale = max(abs(a), abs(b), abs(c), F(1))
        d = scale * EPS
        for line in ((a, b, c + d), (a, b, c - d), (a + d, b, c), (a - d, b, c), (a, b + d, c), (a, b - d, c)):
            aa, bb, cc = line
            if aa == 0 and bb == 0:
                continue
            key = canon(line)
            out[key] = line
            if len(out) >= cap:
                return list(out.values())
    return list(out.values())

def six_triangles(L, P):
    six = []
    for a, b, c in combinations(range(9), 3):
        A = inter(L[a], L[b]); B = inter(L[a], L[c]); C = inter(L[b], L[c])
        if A is None or B is None or C is None:
            continue
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if area == 0:
            continue
        if not any(V == P for V in (A, B, C)):
            continue
        if any(crosses(L[l], A, B, C) for l in range(9) if l not in (a, b, c)):
            continue
        six.append((a, b, c))
    return six

def preserves(L, six, new):
    for (a, b, c) in six:
        A = inter(L[a], L[b]); B = inter(L[a], L[c]); C = inter(L[b], L[c])
        if crosses(new, A, B, C):
            return False
    return True

def count_exact(L):
    return len(all_triangles(L))

rec = json.load(open(r"research/kobon16/r6_rational_core.json"))
L0 = [tuple(F(x) for x in line) for line in rec["lines"]]
P = (F(rec["P"][0]), F(rec["P"][1]))
six = six_triangles(L0, P)
print("core T", count_exact(L0), "six", len(six), flush=True)

BEAM = 20
states = [(count_exact(L0), L0)]
t0 = time.time()
for step in range(7):
    screened = []
    for T0, L in states:
        Lf = [tuple(float(x) for x in line) for line in L]
        have = {canon(line) for line in L}
        cands = candidates(L, cap=2500)
        for new in cands:
            if canon(new) in have:
                continue
            if not preserves(L, six, new):
                continue
            arrf = Lf + [tuple(float(x) for x in new)]
            screened.append((len(base_triangles(arrf)), L, new))
    screened.sort(key=lambda x: -x[0])
    pool = []
    seen = set()
    for s, L, new in screened[:40]:
        arr = L + [new]
        k = tuple(sorted(arr))
        if k in seen:
            continue
        seen.add(k)
        pool.append((count_exact(arr), arr))
    pool.sort(key=lambda x: -x[0])
    states = pool[:BEAM]
    print("step", step + 1, "best", states[0][0], "elapsed", round(time.time()-t0, 1), flush=True)
print("FINAL", states[0][0])
json.dump({"T": states[0][0], "lines": [[str(x) for x in L] for L in states[0][1]]},
          open(r"research/kobon16/r6_exact_best20.json", "w"))

