import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations
from collections import Counter, defaultdict
import sharing_bound_test as S
from sharing_structure_probe import line_through, randline

random.seed(4242)
reasons = Counter()
def classify(L):
    m = len(L)
    pts = {}
    for i, j in combinations(range(m), 2):
        P = S.inter(L, i, j)
        if P is None:
            reasons['parallel'] += 1; return
        pts[(i, j)] = P; pts[(j, i)] = P
    keys = list(combinations(range(m), 2))
    parent = {k: k for k in keys}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(x, y):
        x, y = find(x), find(y)
        if x != y: parent[x] = y
    for i in range(m):
        rest = [j for j in range(m) if j != i]
        for j, k in combinations(rest, 2):
            A, B = pts[(i, j)], pts[(i, k)]
            if abs(A[0]-B[0]) < S.TOL and abs(A[1]-B[1]) < S.TOL:
                union((min(i,j),max(i,j)), (min(i,k),max(i,k)))
    cl = defaultdict(list)
    for k in keys: cl[find(k)].append(k)
    multi = []
    for rep, ks in cl.items():
        lines = set()
        for (i,j) in ks: lines.add(i); lines.add(j)
        if len(lines) >= 3: multi.append(len(lines))
    reasons[tuple(sorted(multi))] += 1

for _ in range(200):
    P = (random.uniform(-1,1), random.uniform(-1,1))
    L = [line_through(P, random.uniform(0, math.pi)) for _ in range(3)]
    L += [randline() for _ in range(13)]
    classify(L)
for k, v in reasons.most_common(10):
    print(k, v)
