import sys, math
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from stats_exact import inter, crosses
from r6_core_analyze import build

ts = [F(0), F(1,4), F(1,3), F(1,2), F(-3), F(-4)]
T6, dg, V, P = build(ts)
L9 = T6 + dg
n = 9

# six core triangles
six = []
for a,b,c in combinations(range(9),3):
    A=inter(L9[a],L9[b]); B=inter(L9[a],L9[c]); C=inter(L9[b],L9[c])
    if A is None or B is None or C is None: continue
    area=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
    if area==0: continue
    if not any(Q==P for Q in (A,B,C)): continue
    if any(crosses(L9[l],A,B,C) for l in range(9) if l not in (a,b,c)): continue
    six.append((a,b,c))

def preserves(L):
    for a,b,c in six:
        A=inter(L9[a],L9[b]); B=inter(L9[a],L9[c]); C=inter(L9[b],L9[c])
        if crosses(L,A,B,C): return False
    return True

# count triangles of the 10-line arrangement
def count10(L):
    arr = L9 + [L]
    T = 0
    for a,b,c in combinations(range(10),3):
        A=inter(arr[a],arr[b]); B=inter(arr[a],arr[c]); C=inter(arr[b],arr[c])
        if A is None or B is None or C is None: continue
        area=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
        if area==0: continue
        if any(crosses(arr[l],A,B,C) for l in range(10) if l not in (a,b,c)): continue
        T += 1
    return T

T0 = count10((F(1),F(0),F(100)))  # dummy? no
# base core count
base = 0
for a,b,c in combinations(range(9),3):
    A=inter(L9[a],L9[b]); B=inter(L9[a],L9[c]); C=inter(L9[b],L9[c])
    if A is None or B is None or C is None: continue
    area=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
    if area==0: continue
    if any(crosses(L9[l],A,B,C) for l in range(9) if l not in (a,b,c)): continue
    base += 1
print("core T", base, "six", len(six), flush=True)

# dual cells: lines b = y_v - m x_v
verts = list({Q for Q in (inter(L9[i],L9[j]) for i,j in combinations(range(9),2)) if Q is not None})
print("vertices", len(verts), flush=True)
cands = {}
for (x1,y1),(x2,y2) in combinations(verts,2):
    if x1 == x2:
        continue
    m0 = (y1-y2)/(x1-x2)
    b0 = y1 - m0*x1
    dmin = None
    for (x,y) in verts:
        d = abs(x*m0 + b0 - y)/math.sqrt(float(x*x+1))
        if d > 1e-12 and (dmin is None or d < dmin):
            dmin = d
    if dmin is None:
        continue
    eps = F(str(0.05*float(dmin))).limit_denominator(10**9)
    if eps == 0:
        continue
    for t in range(8):
        ang = 2*math.pi*t/8
        dm = eps * F(str(round(math.cos(ang),9))).limit_denominator(10**6)
        db = eps * F(str(round(math.sin(ang),9))).limit_denominator(10**6)
        m = m0 + dm; b = b0 + db
        key = (m,b)
        cands[key] = (m,b)
print("candidates", len(cands), flush=True)

best = -1
hist = {}
for idx,(m,b) in enumerate(cands.items()):
    m,b = m
    L = (m, -1, b)
    if not preserves(L):
        continue
    T = count10(L)
    g = T - base
    hist[g] = hist.get(g,0)+1
    if g > best:
        best = g
        print("new best gain", g, "T", T, "L", (float(m),float(b)), flush=True)
print("BEST", best)
print("hist", sorted(hist.items(), reverse=True)[:12])
