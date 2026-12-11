import os
import sys
from math import pi
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import order_type_probe as O

seed = (-2.0, -2.0, -2.0, pi / 2.0, 0.98175, -0.98175)
print('score(seed)=', O.score(seed))
print('margins=', O.margins(O.lines_float(seed)))
# simple quadratic sanity check for the NM maximiser
f = lambda p: -sum((x - 0.3) ** 2 for x in p)
x, v = O.nelder_mead(f, (5.0, 5.0), (0.5, 0.5), iters=2000)
print('quad result', x, v)
