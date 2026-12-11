import os
import random
import sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import order_type_probe as O

random.seed(7)
hist = Counter()
best = []
for t in range(100000):
    p = (random.uniform(-0.7, 0.7), random.uniform(-0.7, 0.7), random.uniform(-0.7, 0.7),
         random.uniform(0, O.pi), random.uniform(0, O.pi), random.uniform(0, O.pi))
    c = O.count_float(p)
    hist[c] += 1
    if c >= 3:
        best.append((c, O.score(p), p))
print(sorted(hist.items()))
best.sort(key=lambda z: (-z[0], -z[1]))
print('num >=3:', len(best))
for c, s, p in best[:5]:
    print(c, round(s, 4), [round(x, 3) for x in p])
