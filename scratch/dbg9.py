import os
import sys
from math import pi, sqrt
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import order_type_probe as O

th = pi * 125 / 400.0
p = (-2.0, -2.0, -2.0, pi / 2.0, th, -th)
L = O.lines_float(p)
print('count', O.count_float(p))
for ti, tri in enumerate(O.TRIS):
    V = [O.meet(L[tri[i]], L[tri[j]]) for i, j in O.PAIRS]
    print('tri', ti, tri)
    for li, l in enumerate(L):
        if li in tri:
            continue
        nrm = sqrt(l[0]**2 + l[1]**2)
        s = [round((l[0]*x + l[1]*y + l[2])/nrm, 6) for x, y in V]
        tag = 'CROSS' if min(s) < 0 < max(s) else 'miss'
        print('   line', li, s, tag)
