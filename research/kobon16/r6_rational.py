import sys, math, json
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from stats_exact import inter, stats_exact, crosses

def circle_pt(t):
    return ((1 - t*t) / (1 + t*t), 2*t / (1 + t*t))

def tangent(pt):
    return (pt[0], pt[1], F(-1))

def line_through(P, Q):
    x1, y1 = P; x2, y2 = Q
    a = y1 - y2; b = x2 - x1; c = x1*y2 - x2*y1
    return (a, b, c)

def build(ts):
    pts = [circle_pt(t) for t in ts]
    pts.sort(key=lambda p: math.atan2(float(p[1]), float(p[0])))
    T6 = [tangent(p) for p in pts]
    V = [inter(T6[i], T6[(i+1) % 6]) for i in range(6)]
    d1 = line_through(V[0], V[3])
    d2 = line_through(V[1], V[4])
    P = inter(d1, d2)
    diags = [line_through(P, V[i]) for i in range(3)]
    return T6 + diags, P, V

ts = [F(0), F(1,2), F(1), F(3), F(-1), F(-1,2)]
L, P, V = build(ts)
print("lines", len(L), "P", P)
print(stats_exact(L))
# count triangles at P
cnt = 0
for a,b,c in combinations(range(9),3):
    A=inter(L[a],L[b]); B=inter(L[a],L[c]); C=inter(L[b],L[c])
    if A is None or B is None or C is None: continue
    area=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
    if area==0: continue
    if not any(Q==P for Q in (A,B,C)): continue
    if any(crosses(L[l],A,B,C) for l in range(9) if l not in (a,b,c)): continue
    cnt+=1
print("r at P", cnt)
json.dump({"lines": [[str(x) for x in l] for l in L], "P": [str(P[0]), str(P[1])]},
          open(r"research/kobon16/r6_rational_core.json","w"))
