import sys, random, time
from fractions import Fraction
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from augment import base_triangles, inter
from stats_exact import inter as exact_inter
from witness_test import segment_usage

lines0, _ = parse_lean(r"research/kobon16/N016T00072H391cf79a.lean")
n = len(lines0)
verts = []
for i, j in combinations(range(n), 2):
    P = inter(lines0[i], lines0[j])
    if P is not None:
        verts.append(((i, j), P))
random.seed(11)
best = (-1, None)
worst_missing = 0
checked = 0
t0 = time.time()
for trial in range(4000):
    (ij, V1), (pq, V2) = random.sample(verts, 2)
    used = set(ij) | set(pq)
    pool = [x for x in range(n) if x not in used]
    if len(pool) < 2:
        continue
    k1, k2 = random.sample(pool, 2)
    arr = list(lines0)
    for k, V in ((k1, V1), (k2, V2)):
        a, b, c = arr[k]
        arr[k] = (a, b, -(a*V[0] + b*V[1]))
    T = len(base_triangles(arr))
    if T > best[0]:
        best = (T, (ij, pq, k1, k2))
    if T >= 70:
        # exact reconstruction
        ex = [tuple(Fraction(v) for v in L) for L in lines0]
        VV1 = exact_inter(ex[ij[0]], ex[ij[1]])
        VV2 = exact_inter(ex[pq[0]], ex[pq[1]])
        for k, V in ((k1, VV1), (k2, VV2)):
            a, b, c = ex[k]
            ex[k] = (a, b, -(a*V[0] + b*V[1]))
        T2, hu, pts, LL = segment_usage(ex)
        mx = 0
        for P, ls in pts.items():
            if len(ls) >= 3:
                mx = max(mx, sum(1 for i in ls if not hu[i]))
        if mx > worst_missing:
            worst_missing = mx
            print("new worst missing", mx, "T", T2, "meta", (ij, pq, k1, k2), "time", round(time.time()-t0, 1), flush=True)
        checked += 1
print("best T", best, "worst missing", worst_missing, "exact checked", checked)
