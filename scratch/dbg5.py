import os
import sys
from math import pi
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import order_type_probe as O

seed = (-2.0, -2.0, -2.0, pi / 2.0, 0.98175, -0.98175)
print('seed count', O.count_float(seed), 'margins', [round(m, 3) for m in O.margins(O.lines_float(seed))])
x, v = O.nelder_mead(O.score, seed, (0.5, 0.5, 0.5, 0.4, 0.4, 0.4), iters=2000)
p = tuple(float(z) for z in x)
print('nm count', O.count_float(p), 'score', v, 'params', [round(z, 6) for z in p])
print('margins', [round(m, 3) for m in O.margins(O.lines_float(p))])
for D in (10**6, 10**9, 10**12):
    pe = O.reconstruct(p, D)
    print('D', D, 'close', O.close_enough(pe, p), 'exact', O.count_exact(O.build_exact(pe))[:3])
