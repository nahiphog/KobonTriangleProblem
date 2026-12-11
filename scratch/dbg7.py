import os
import sys
from math import pi
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import order_type_probe as O

for j in range(370, 400):
    th = pi * j / 400.0
    p = (-2.0, -2.0, -2.0, pi / 2.0, th, -th)
    ms = O.margins(O.lines_float(p))
    c = O.count_float(p)
    if c >= 3:
        print(j, round(th, 6), 'count', c, 'mins', [round(m, 4) for m in ms])
