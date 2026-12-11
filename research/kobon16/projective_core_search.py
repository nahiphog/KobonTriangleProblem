import sys, random, math
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from stats_exact import inter, crosses
from r6_core_analyze import build
from kobon import all_triangles

ts = [F(0), F(1,4), F(1,3), F(1,2), F(-3), F(-4)]
T6, dg, V, P = build(ts)
L = T6 + dg

def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
            - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
            + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))

def inv_transpose(m):
    d = det3(m)
    # adjugate transpose = cofactor matrix
    c = [[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            a = [[m[r][c2] for c2 in range(3) if c2 != j] for r in range(3) if r != i]
            minor = a[0][0]*a[1][1] - a[0][1]*a[1][0]
            c[j][i] = ((-1)**(i+j)) * minor / d  # (M^{-1})^T = cofactor/det
    return c

def apply(M, line):
    a,b,cc = line
    out = []
    for row in M:
        out.append(row[0]*a + row[1]*b + row[2]*cc)
    # normalize: divide by first nonzero
    for v in out:
        if v != 0:
            return tuple(x/v for x in out)
    return tuple(out)

random.seed(123)
best = (-1, None)
tested = 0
for trial in range(3000):
    while True:
        M = [[F(random.randint(-2,2)) for _ in range(3)] for _ in range(3)]
        if det3(M) != 0:
            break
    T = inv_transpose(M)
    Lp = [apply(T, l) for l in L]
    # transformed P
    px, py = P
    h = [M[0][0]*px + M[0][1]*py + M[0][2],
         M[1][0]*px + M[1][1]*py + M[1][2],
         M[2][0]*px + M[2][1]*py + M[2][2]]
    if h[2] == 0:
        continue
    Pp = (h[0]/h[2], h[1]/h[2])
    # count triangles at Pp
    r = 0
    for a,b,cc in combinations(range(9),3):
        A=inter(Lp[a],Lp[b]); B=inter(Lp[a],Lp[cc]); C=inter(Lp[b],Lp[cc])
        if A is None or B is None or C is None: continue
        area=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
        if area==0: continue
        if not any(Q==Pp for Q in (A,B,C)): continue
        if any(crosses(Lp[l],A,B,C) for l in range(9) if l not in (a,b,cc)): continue
        r += 1
    if r < 6:
        continue
    tested += 1
    Tcnt = len(all_triangles(Lp))
    if Tcnt > best[0]:
        best = (Tcnt, (M, Pp))
        print("new best T", Tcnt, "r", r, "trial", trial, flush=True)
    if Tcnt >= 19:
        print("FOUND T>=19 line core!", Tcnt, "r", r, "M", M, flush=True)
        break
print("tested r6 charts", tested, "best", best[0])
