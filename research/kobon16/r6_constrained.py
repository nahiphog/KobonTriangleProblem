import sys, math, time
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, candidates, inter, crosses
from r6_gain import core, r_at_P

L = core()
# the six triangles at P, as triples of line indices
six = []
P = (0.0, 0.0)
for a, b, c in combinations(range(9), 3):
    A = inter(L[a], L[b]); B = inter(L[a], L[c]); C = inter(L[b], L[c])
    if A is None or B is None or C is None:
        continue
    area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
    if abs(area) < 1e-9:
        continue
    if not any(abs(V[0]) < 1e-7 and abs(V[1]) < 1e-7 for V in (A, B, C)):
        continue
    if any(crosses(L[l], A, B, C) for l in range(9) if l not in (a, b, c)):
        continue
    six.append((a, b, c, A, B, C))
print("six core triangles", len(six), "T", len(base_triangles(L)), flush=True)

def preserves(lines, m, b):
    new = (m, -1.0, b)
    for (a, bb, c, A, B, C) in six:
        if crosses(new, A, B, C):
            return False
    return True

t0 = time.time()
for step in range(7):
    T0 = len(base_triangles(L))
    cands, _ = candidates(L, n_angles=6, min_eps=1e-3)
    best = (-1, None)
    for m, b in cands:
        if not preserves(L, m, b):
            continue
        T = len(base_triangles(L + [(m, -1.0, b)]))
        if T > best[0]:
            best = (T, (m, b))
    if best[1] is None:
        print("no preserving candidate"); break
    L = L + [(best[1][0], -1.0, best[1][1])]
    print("step", step + 1, "T", best[0], "r", r_at_P(L), "elapsed", round(time.time()-t0, 1), flush=True)
print("final T", len(base_triangles(L)), "n", len(L))
