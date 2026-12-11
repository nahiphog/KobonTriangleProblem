import sys, json, math, time
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, candidates, inter, crosses

rec = json.load(open(r"research/kobon16/r6_best_core.json"))
L0 = [tuple(x) for x in rec["lines"]]
P = inter(L0[6], L0[7])
print("core T", len(base_triangles(L0)), "P", P, flush=True)

six = []
for a, b, c in combinations(range(9), 3):
    A = inter(L0[a], L0[b]); B = inter(L0[a], L0[c]); C = inter(L0[b], L0[c])
    if A is None or B is None or C is None:
        continue
    area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
    if abs(area) < 1e-9:
        continue
    if not any(abs(V[0]-P[0]) < 1e-6 and abs(V[1]-P[1]) < 1e-6 for V in (A, B, C)):
        continue
    if any(crosses(L0[l], A, B, C) for l in range(9) if l not in (a, b, c)):
        continue
    six.append((A, B, C))
print("six", len(six), flush=True)

def preserves(m, b):
    new = (m, -1.0, b)
    return all(not crosses(new, A, B, C) for (A, B, C) in six)

def sig(L):
    return tuple(sorted((round(a, 6), round(b, 6), round(c, 6)) for a, b, c in L))

BEAM = 3
states = [(len(base_triangles(L0)), L0)]
t0 = time.time()
for step in range(7):
    pool = []
    for score, L in states:
        cands, _ = candidates(L, n_angles=4, min_eps=1e-3)
        for m, b in cands:
            if preserves(m, b):
                arr = L + [(m, -1.0, b)]
                pool.append((len(base_triangles(arr)), arr))
    pool.sort(key=lambda x: -x[0])
    seen = set(); keep = []
    for s, L in pool:
        k = sig(L)
        if k in seen:
            continue
        seen.add(k); keep.append((s, L))
        if len(keep) >= BEAM:
            break
    states = keep
    print("step", step + 1, "best", states[0][0], "elapsed", round(time.time()-t0, 1), flush=True)
print("FINAL", states[0][0])
json.dump({"T": states[0][0], "lines": states[0][1]}, open(r"research/kobon16/r6_best16.json", "w"))

