import os
import random
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import order_type_probe as O

random.seed(1)
for t in range(6):
    p = (random.uniform(-0.7, 0.7), random.uniform(-0.7, 0.7), random.uniform(-0.7, 0.7),
         random.uniform(0, O.pi), random.uniform(0, O.pi), random.uniform(0, O.pi))
    print('params', [round(x, 3) for x in p])
    print('  margins', [round(m, 4) for m in O.margins(O.lines_float(p))])
    print('  count', O.count_float(p))
