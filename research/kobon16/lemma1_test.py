import sys, random, time
from fractions import Fraction
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from stats_exact import stats_exact, inter

def make(n, ntrip, rng):
    L = []
    while len(L) < n:
        a = rng.randint(-20, 20); b = rng.randint(-20, 20); c = rng.randint(-40, 40)
        if a == 0 and b == 0:
            continue
        if any(a*L2[1] - L2[0]*b == 0 and a*L2[2] - L2[0]*c == 0 for L2 in L):
            continue
        L.append((Fraction(a), Fraction(b), Fraction(c)))
    for t in range(ntrip):
        i, j = rng.sample(range(n), 2)
        V = inter(L[i], L[j])
        if V is None:
            continue
        k = rng.choice([x for x in range(n) if x not in (i, j)])
        a, b, c = L[k]
        L[k] = (a, b, -(a*V[0] + b*V[1]))
    return L

rng = random.Random(2026)
best = (-1, None)
worst_margin = 10**9
t0 = time.time()
viol = 0
for trial in range(400):
    L = make(16, 1 if trial % 2 == 0 else 2, rng)
    s = stats_exact(L)
    margin = s["u"] - (8 - s["t3"])
    if margin < worst_margin:
        worst_margin = margin
        print("new worst margin", margin, s, "trial", trial, "time", round(time.time()-t0, 1), flush=True)
    if s["w"] < 8:
        viol += 1
        print("*** w < 8", s, flush=True)
    if s["T"] > best[0]:
        best = (s["T"], s)
        print("new best T", best, flush=True)
print("done worst margin", worst_margin, "violations", viol, "best", best)
