import os
import random
import sys
from math import sqrt
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import order_type_probe as O

random.seed(1)
ps = []
for t in range(6):
    ps.append((random.uniform(-0.7, 0.7), random.uniform(-0.7, 0.7), random.uniform(-0.7, 0.7),
               random.uniform(0, O.pi), random.uniform(0, O.pi), random.uniform(0, O.pi)))
p = ps[3]
L = O.lines_float(p)
for nm, l in zip('A B C DA DB DC'.split(), L):
    print(nm, [round(x, 6) for x in l])
for ti, tri in enumerate(O.TRIS):
    V = [O.meet(L[tri[i]], L[tri[j]]) for i, j in O.PAIRS]
    print('tri', ti, tri, 'V', [[round(z, 4) for z in v] for v in V])
    for li, l in enumerate(L):
        if li in tri:
            continue
        nrm = sqrt(l[0]**2 + l[1]**2)
        s = [round((l[0]*x + l[1]*y + l[2])/nrm, 8) for x, y in V]
        print('   line', li, 's', s, 'mx-mn', max(s), min(s))
