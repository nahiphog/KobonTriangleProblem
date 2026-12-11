import os
import sys
from math import pi
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import order_type_probe as O

best = (0, None)
hist = {}
for i in range(400):
    lu = -2.0 + 4.0 * i / 399.0
    for j in range(400):
        th = pi * j / 400.0
        p = (lu, lu, lu, pi / 2.0, th, -th)
        c = O.count_float(p)
        hist[c] = hist.get(c, 0) + 1
        if c > best[0]:
            best = (c, p)
            print('new best', c, [round(x, 4) for x in p], flush=True)
print('hist', sorted(hist.items()))
print('best', best[0], [round(x, 5) for x in best[1]] if best[1] else None)
