import sys, math
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from stats_exact import inter, crosses
from r6_core_analyze import build

ts = [F(0), F(1,4), F(1,3), F(1,2), F(-3), F(-4)]
T6, dg, V, P = build(ts)
L9 = T6 + dg

def analyse(L):
    # parameter along L: use x unless L vertical
    a, b, c = L
    pts = []
    for i, line in enumerate(L9):
        Q = inter(L, line)
        if Q is None:
            continue
        t = Q[0] if abs(b) > 1e-12 else Q[1]
        pts.append((t, i, Q))
    pts.sort()
    out = []
    for k in range(len(pts)-1):
        t1, i, P1 = pts[k]
        t2, j, P2 = pts[k+1]
        Q = inter(L9[i], L9[j])
        if Q is None:
            continue
        side = a*Q[0] + b*Q[1] + c
        sidestr = 'L' if side > 0 else ('R' if side < 0 else '0')
        empty = not any(crosses(L9[l], P1, P2, Q) for l in range(9) if l not in (i, j))
        out.append((sidestr, 'Y' if empty else '.', i, j))
    return out

for L in [(F(0),F(1),F(10)), (F(0),F(1),F(-10)), (F(1),F(0),F(3)),
          (F(1),F(1),F(5)), (F(1),F(-1),F(5)), (F(1),F(2),F(8))]:
    seq = analyse(L)
    print("L", L)
    print("  ", " ".join(f"{s}{e}" for s,e,_,_ in seq))
    print("   gain", sum(1 for s,e,_,_ in seq if e=='Y'),
          "left-empty", sum(1 for s,e,_,_ in seq if e=='Y' and s=='L'),
          "right-empty", sum(1 for s,e,_,_ in seq if e=='Y' and s=='R'),
          "left-total", sum(1 for s,e,_,_ in seq if s=='L'),
          "right-total", sum(1 for s,e,_,_ in seq if s=='R'))
