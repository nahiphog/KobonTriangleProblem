import sys, math, time
from mpmath import iv
from itertools import combinations

def icos(x): return iv.cos(x)
def isin(x): return iv.sin(x)

def line_from_angle(th):
    return (icos(th), isin(th), iv.mpf(-1))

def inter(L1, L2):
    a1,b1,c1 = L1; a2,b2,c2 = L2
    D = a1*b2 - a2*b1
    if D.a <= 0 <= D.b:
        return None
    return ((b1*c2 - b2*c1)/D, (c1*a2 - c2*a1)/D)

def line_through(P, Q):
    x1,y1 = P; x2,y2 = Q
    return (y1-y2, x2-x1, x1*y2-x2*y1)

def sign_def(v):
    if v.a > 0: return 1
    if v.b < 0: return -1
    return 0

def value_at(L, P):
    return L[0]*P[0] + L[1]*P[1] + L[2]

# concurrency lookup: for each pair of lines, the set of other lines through
# their intersection (empty for a simple vertex).
def build_conc():
    C = {}
    for i in range(6):
        k = i % 3
        C[frozenset((i, (i+1) % 6))] = {6+k}
        C[frozenset((i, 6+k))] = {(i+1) % 6}
        C[frozenset(((i+1) % 6, 6+k))] = {i}
    C[frozenset((6, 7))] = {8}
    C[frozenset((6, 8))] = {7}
    C[frozenset((7, 8))] = {6}
    return C

CONC = build_conc()

def degenerate_triples():
    bad = set()
    for pair, others in CONC.items():
        a, b = tuple(pair)
        for c in others:
            bad.add(tuple(sorted((a, b, c))))
    return bad

DEGEN = degenerate_triples()

def core_interval(angles):
    L = [line_from_angle(a) for a in angles]
    V = []
    for i in range(6):
        v = inter(L[i], L[(i+1) % 6])
        if v is None: return None, None
        V.append(v)
    d = [line_through(V[i], V[(i+3) % 6]) for i in range(3)]
    P = inter(d[0], d[1])
    if P is None: return None, None
    d[2] = line_through(P, V[2])
    return L + d, P

def crossing(L, l, A, B, C, ab, ac, bc):
    """Return True/False/None: does line l cross the open triangle ABC?
    ab/ac/bc are booleans: l passes through the vertex (a,b), (a,c), (b,c)."""
    if ab:
        sB = sign_def(value_at(L[l], B)); sC = sign_def(value_at(L[l], C))
        if sB == 0 or sC == 0: return None
        return sB != sC
    if ac:
        sA = sign_def(value_at(L[l], A)); sC = sign_def(value_at(L[l], C))
        if sA == 0 or sC == 0: return None
        return sA != sC
    if bc:
        sA = sign_def(value_at(L[l], A)); sB = sign_def(value_at(L[l], B))
        if sA == 0 or sB == 0: return None
        return sA != sB
    s = [sign_def(value_at(L[l], A)), sign_def(value_at(L[l], B)), sign_def(value_at(L[l], C))]
    if 0 in s: return None
    return (max(s) > 0 and min(s) < 0)

def evaluate_box(angles):
    L, P = core_interval(angles)
    if L is None:
        return 'split', 0, 0, 0
    # vertices cache
    V = {}
    def vert(i, j):
        key = (i, j) if i < j else (j, i)
        if key not in V:
            V[key] = inter(L[i], L[j])
        return V[key]
    empty_def = 0; undecided = 0; r_def = 0; r_und = 0; area_und = 0; cross_und = 0; pinfo = []
    for a,b,c in combinations(range(9), 3):
        if (a,b,c) in DEGEN:
            continue
        A = vert(a,b); B = vert(a,c); C = vert(b,c)
        if A is None or B is None or C is None:
            undecided += 1; area_und += 1; continue
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if area.a <= 0 <= area.b:
            undecided += 1; area_und += 1; continue
        status = True
        for l in range(9):
            if l in (a,b,c): continue
            ab = l in CONC.get(frozenset((a,b)), set())
            ac = l in CONC.get(frozenset((a,c)), set())
            bc = l in CONC.get(frozenset((b,c)), set())
            cr = crossing(L, l, A, B, C, ab, ac, bc)
            if cr is None:
                status = None; cross_und += 1; break
            if cr:
                status = False; break
        is_at_P = sum(1 for x in (a,b,c) if x>=6) == 2
        if is_at_P:
            pinfo.append(((a,b,c), status, None))
        if status is True:
            empty_def += 1
            if is_at_P: r_def += 1
        elif status is None:
            undecided += 1
            if is_at_P: r_und += 1
    return 'ok', empty_def, undecided, (r_def, r_und, area_und, cross_und), pinfo

# test box around T=18 core
ts = [4.0, -1.0, -2.0, 1/5, -1/5, 2/3]
def t_to_angle(t):
    return math.atan2(2*t/(1+t*t), (1-t*t)/(1+t*t)) % (2*math.pi)
base = sorted(t_to_angle(t) for t in ts)
base = [(a - base[0]) % (2*math.pi) for a in base]
print("base", base)
width = 1e-6
angles = [iv.mpf(0)] + [iv.mpf([a-width, a+width]) for a in base[1:]]
t0 = time.time()
res = evaluate_box(angles)
print(res[:4])
for x in res[4]: print(x)
print("time", time.time()-t0)
