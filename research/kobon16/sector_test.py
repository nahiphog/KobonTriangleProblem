import sys, random, math
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, inter, crosses

def tri_vertices(lines, i, j, k):
    return inter(lines[i], lines[j]), inter(lines[i], lines[k]), inter(lines[j], lines[k])

def sectors_at(lines, i, j, k):
    """Number of triangular faces incident to the triple point of i,j,k."""
    P = inter(lines[i], lines[j])
    cnt = 0
    n = len(lines)
    for a, b, c in combinations(range(n), 3):
        A, B, C = tri_vertices(lines, a, b, c)
        if A is None or B is None or C is None:
            continue
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if abs(area) < 1e-9:
            continue
        if not any(abs(V[0]-P[0]) < 1e-7 and abs(V[1]-P[1]) < 1e-7 for V in (A, B, C) if V):
            continue
        if any(crosses(lines[l], A, B, C) for l in range(n) if l not in (a, b, c)):
            continue
        cnt += 1
    return cnt

random.seed(7)
from collections import Counter
dist = Counter()
best = (-1, None)
for trial in range(800):
    lines = []
    for _ in range(15):
        while True:
            a = random.uniform(-2, 2); b = random.uniform(-2, 2); c = random.uniform(-5, 5)
            if abs(a) + abs(b) > 0.3:
                break
        lines.append((a, b, c))
    i, j = random.sample(range(15), 2)
    V = inter(lines[i], lines[j])
    if V is None:
        continue
    k = random.choice([x for x in range(15) if x not in (i, j)])
    a, b, c = lines[k]
    new = list(lines)
    new[k] = (a, b, -(a*V[0] + b*V[1]))
    r = sectors_at(new, i, j, k)
    T = len(base_triangles(new))
    dist[r] += 1
    if T > best[0]:
        best = (T, r)
print("r distribution", dict(dist))
print("best", best)
