import sys, math, time
from mpmath import iv
from itertools import combinations

def line_from_angle(th):
    return (iv.cos(th), iv.sin(th), iv.mpf(-1))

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
DEGEN = set()
for pair, others in CONC.items():
    a, b = tuple(pair)
    for c in others:
        DEGEN.add(tuple(sorted((a, b, c))))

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

def evaluate(angles):
    L, P = core_interval(angles)
    if L is None:
        return None
    V = {}
    def vert(i, j):
        key = (i, j) if i < j else (j, i)
        if key not in V:
            V[key] = inter(L[i], L[j])
        return V[key]
    empty = 0; und = 0; r = 0; rund = 0
    for a,b,c in combinations(range(9), 3):
        if (a,b,c) in DEGEN:
            continue
        A = vert(a,b); B = vert(a,c); C = vert(b,c)
        if A is None or B is None or C is None:
            und += 1; continue
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if area.a <= 0 <= area.b:
            und += 1; continue
        status = True
        for l in range(9):
            if l in (a,b,c): continue
            ab = l in CONC.get(frozenset((a,b)), set())
            ac = l in CONC.get(frozenset((a,c)), set())
            bc = l in CONC.get(frozenset((b,c)), set())
            cr = crossing(L, l, A, B, C, ab, ac, bc)
            if cr is None:
                status = None; break
            if cr:
                status = False; break
        atP = sum(1 for x in (a,b,c) if x >= 6) == 2
        if status is True:
            empty += 1
            if atP: r += 1
        elif status is None:
            und += 1
            if atP: rund += 1
    return empty, und, r, rund

def make_box(base, width):
    out = [iv.mpf(0)]
    for i in range(1,6):
        out.append(iv.mpf([base[i]-width, base[i]+width]))
    return out

def box_widths(box):
    return [float(box[i].b - box[i].a) for i in range(6)]

def split_box(box):
    # split the widest interval (excluding the fixed first)
    widths = box_widths(box)
    i = max(range(1,6), key=lambda k: widths[k])
    lo = float(box[i].a); hi = float(box[i].b)
    mid = (lo+hi)/2
    b1 = list(box); b2 = list(box)
    b1[i] = iv.mpf([lo, mid]); b2[i] = iv.mpf([mid, hi])
    return b1, b2

def ordered(box):
    for i in range(1,5):
        if float(box[i].b) > float(box[i+1].a):
            return False
    return True

base = [0.0, 0.7812140873953735, 2.256844207636304, 3.6740967518916436, 4.317597860684928, 5.493603067780063]
width = 0.05
box = make_box(base, width)

stats = {'prune':0, 'counter':0, 'split':0, 'deep':0, 'nodes':0}
t0 = time.time()
LIMIT = 5000

def cover(box, depth=0):
    stats['nodes'] += 1
    if stats['nodes'] >= LIMIT:
        return
    if not ordered(box):
        # split the widest interval among the first five
        b1, b2 = split_box(box)
        stats['split'] += 1
        cover(b1, depth+1); cover(b2, depth+1)
        return
    res = evaluate(box)
    if res is None:
        b1, b2 = split_box(box); stats['split'] += 1
        cover(b1, depth+1); cover(b2, depth+1); return
    empty, und = res[0], res[1]
    if empty + und <= 18:
        stats['prune'] += 1; return
    if empty >= 19:
        stats['counter'] += 1
        print("COUNTEREXAMPLE box", box, res, flush=True); return
    widths = box_widths(box)
    if max(widths) < 1e-4:
        stats['deep'] += 1
        if stats['deep'] < 10: print("deep box", widths, res, flush=True)
        return
    b1, b2 = split_box(box); stats['split'] += 1
    cover(b1, depth+1); cover(b2, depth+1)

cover(box)
print("stats", stats, "time", round(time.time()-t0,1))
