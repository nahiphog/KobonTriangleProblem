import sys, math, time
from mpmath import iv
from itertools import combinations

# interval helpers
def icos(x): return iv.cos(x)
def isin(x): return iv.sin(x)

def line_from_angle(th):
    return (icos(th), isin(th), iv.mpf(-1))

def inter(L1, L2):
    a1,b1,c1 = L1; a2,b2,c2 = L2
    D = a1*b2 - a2*b1
    if D.a <= 0 <= D.b:
        return None  # possibly parallel
    x = (b1*c2 - b2*c1)/D
    y = (c1*a2 - c2*a1)/D
    return (x,y)

def line_through(P, Q):
    x1,y1 = P; x2,y2 = Q
    return (y1-y2, x2-x1, x1*y2-x2*y1)

def sign_def(v):
    if v.a > 0: return 1
    if v.b < 0: return -1
    return 0

def value_at(L, P):
    return L[0]*P[0] + L[1]*P[1] + L[2]

def crosses(L, A, B, C):
    s = [sign_def(value_at(L, A)), sign_def(value_at(L, B)), sign_def(value_at(L, C))]
    if 0 in s: return None
    return (max(s) > 0 and min(s) < 0)

def core_interval(angles):
    L = [line_from_angle(a) for a in angles]
    V = []
    for i in range(6):
        v = inter(L[i], L[(i+1) % 6])
        if v is None: return None, None
        V.append(v)
    d = []
    for i in range(3):
        d.append(line_through(V[i], V[(i+3) % 6]))
    P = inter(d[0], d[1])
    if P is None: return None, None
    # third diagonal through P and V[2]
    d[2] = line_through(P, V[2])
    return L + d, P

def evaluate_box(angles, verbose=False):
    L, P = core_interval(angles)
    if L is None:
        return 'split', None, None
    empty_def = 0
    undecided = 0
    for a,b,c in combinations(range(9),3):
        A = inter(L[a], L[b]); B = inter(L[a], L[c]); C = inter(L[b], L[c])
        if A is None or B is None or C is None:
            undecided += 1; continue
        # nondegenerate?
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if area.a <= 0 <= area.b:
            undecided += 1; continue
        status = True
        for l in range(9):
            if l in (a,b,c): continue
            cr = crosses(L[l], A, B, C)
            if cr is None:
                status = None; break
            if cr:
                status = False; break
        if status is True:
            empty_def += 1
        elif status is None:
            undecided += 1
    return 'ok', empty_def, undecided

# build a small box around the T=18 core angles
ts = [0.0, 0.25, 1/3, 0.5, -3.0, -4.0]
# t -> angle: point ((1-t^2)/(1+t^2), 2t/(1+t^2))
def t_to_angle(t):
    x = (1-t*t)/(1+t*t); y = 2*t/(1+t*t)
    return math.atan2(y,x) % (2*math.pi)
base = sorted(t_to_angle(t) for t in ts)
# rotate so first is 0
base = [(a - base[0]) % (2*math.pi) for a in base]
print("base angles", base)
width = 1e-3
angles = []
for i,a in enumerate(base):
    if i == 0:
        angles.append(iv.mpf(0))
    else:
        angles.append(iv.mpf([a-width, a+width]))
t0 = time.time()
print(evaluate_box(angles))
print("one box time", time.time()-t0)
