import sys, os, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sharing_bound_test as S
from itertools import combinations
from collections import defaultdict

print("module imported", flush=True)
TOL = S.TOL

L = S.sample_caseA()
print("line sample built", flush=True)
m = len(L)
pts = {}
for i, j in combinations(range(m), 2):
    P = S.inter(L, i, j)
    if P is None:
        print("parallel pair", i, j); break
    pts[(i, j)] = P; pts[(j, i)] = P
print("pairwise intersections done", flush=True)

keys = list(combinations(range(m), 2))
parent = {k: k for k in keys}
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(x, y):
    x, y = find(x), find(y)
    if x != y: parent[x] = y
t0 = time.time()
for i in range(m):
    rest = [j for j in range(m) if j != i]
    for j, k in combinations(rest, 2):
        A, B = pts[(i, j)], pts[(i, k)]
        if abs(A[0] - B[0]) < TOL and abs(A[1] - B[1]) < TOL:
            union((min(i, j), max(i, j)), (min(i, k), max(i, k)))
print("clustering done", round(time.time() - t0, 3), flush=True)

clusters = defaultdict(list)
for k in keys:
    clusters[find(k)].append(k)
for rep, ks in clusters.items():
    lines = set()
    for (i, j) in ks:
        lines.add(i); lines.add(j)
    if len(lines) >= 3:
        print("multi point", len(lines), sorted(lines), pts[rep], flush=True)
