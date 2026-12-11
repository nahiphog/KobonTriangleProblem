import sys, math
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from stats_exact import inter, crosses
from r6_core_analyze import build, ts
T6, diags, V, P = build(ts)
L=T6+diags
print("P",P)
for i in [6,7,8]:
    print("line",i)
    for j in range(6):
        Q=inter(L[i],L[j])
        # parameter along line i direction
        d=(-L[i][1],L[i][0])
        t=(Q[0]-P[0])*d[0]+(Q[1]-P[1])*d[1]
        print("   tangent",j,"Q",Q,"param",float(t))
# sector triangle side endpoints on line 6
sec=[(0,6,8),(1,6,7),(2,7,8),(3,6,8),(4,6,7),(5,7,8)]
print("sector triangles and their intersections with each P-line:")
for t in sec:
    vs=[inter(L[t[0]],L[t[1]]),inter(L[t[0]],L[t[2]]),inter(L[t[1]],L[t[2]])]
    print(t,"vertices",vs)
