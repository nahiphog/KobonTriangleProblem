import sys, json, time
from fractions import Fraction
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from augment import base_triangles, candidates, inter
from augment_fast import count_fast
from stats_exact import inter as exact_inter

lines0, _ = parse_lean(r"research/kobon16/N016T00072H391cf79a.lean")
ex0 = [tuple(Fraction(x) for x in L) for L in lines0]
# two forced triple points: line 11 through (9,14), line 0 through (8,10)
ex = list(ex0)
for (i, j), k in (((9, 14), 11), ((8, 10), 0)):
    V = exact_inter(ex[i], ex[j])
    a, b, c = ex[k]
    ex[k] = (a, b, -(a*V[0] + b*V[1]))
lines = [tuple(float(v) for v in L) for L in ex]
fixed = {9, 14, 11, 8, 10, 0}
print("start", len(base_triangles(lines)))
cur = len(base_triangles(lines))
t0 = time.time()
for sweep in range(6):
    improved = False
    for l in range(16):
        if l in fixed:
            continue
        base = [L for idx, L in enumerate(lines) if idx != l]
        tris = base_triangles(base)
        tp = [(A, B, C) for (_, _, _, A, B, C) in tris]
        cands, _ = candidates(base, n_angles=4, min_eps=1e-3)
        best = (-1, None)
        for (m, b) in cands:
            c = count_fast(base, tp, m, b)
            if c is not None and c > best[0]:
                best = (c, (m, b))
        if best[0] > cur:
            old = cur
            lines[l] = (best[1][0], -1.0, best[1][1])
            cur = best[0]
            improved = True
            print(f"sweep {sweep} line {l}: {old} -> {cur} elapsed {time.time()-t0:.0f}s", flush=True)
    if not improved:
        print("converged", cur)
        break
print("final", cur)
