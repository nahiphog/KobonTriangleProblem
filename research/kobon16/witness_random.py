import sys, random, time
from fractions import Fraction
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from witness_test import segment_usage
from augment import inter

def forced(n, seed):
    random.seed(seed)
    L = []
    while len(L) < n - 1:
        a = random.uniform(-2, 2); b = random.uniform(-2, 2); c = random.uniform(-5, 5)
        if abs(a) + abs(b) > 0.4:
            L.append((a, b, c))
    i, j = random.sample(range(n - 1), 2)
    V = inter(L[i], L[j])
    k = random.choice([x for x in range(n - 1) if x not in (i, j)])
    a, b, c = L[k]
    L[k] = (a, b, -(a * V[0] + b * V[1]))
    return L, (i, j, k)

for n in (16, 20):
    worst = 0
    hist = {}
    t0 = time.time()
    for s in range(200):
        L, trip = forced(n, s)
        T, hu, pts, LL = segment_usage(L)
        # the forced triple point
        missing = sum(1 for x in trip if not hu[x])
        hist[missing] = hist.get(missing, 0) + 1
        worst = max(worst, missing)
    print("n", n, "hist", hist, "worst", worst, "time", round(time.time()-t0, 1))
