import sys, json, time
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from augment import base_triangles, candidates, inter
from augment_fast import count_fast

base_lines, _ = parse_lean(r"research/kobon16/N016T00072H391cf79a.lean")
i, j, k = 3, 6, 15
V = inter(base_lines[i], base_lines[j])
a, b, c = base_lines[k]
lines = list(base_lines)
lines[k] = (a, b, -float(a * V[0] + b * V[1]))
triple = {i, j, k}
cur = len(base_triangles(lines))
print("start", cur)

t0 = time.time()
for sweep in range(5):
    improved = False
    for l in range(len(lines)):
        if l in triple:
            continue
        base = [L for idx, L in enumerate(lines) if idx != l]
        tris = base_triangles(base)
        tp = [(A, B, C) for (_, _, _, A, B, C) in tris]
        cands, _ = candidates(base)
        best = (-1, None)
        for (m, bb) in cands:
            cnt = count_fast(base, tp, m, bb)
            if cnt is not None and cnt > best[0]:
                best = (cnt, (m, bb))
        if best[0] > cur:
            old = cur
            lines[l] = (best[1][0], -1.0, best[1][1])
            cur = best[0]
            improved = True
            print(f"sweep {sweep} line {l}: {old} -> {cur}  elapsed {time.time()-t0:.0f}s", flush=True)
            json.dump(lines, open(r"research/kobon16/best_fixed_triple.json", "w"))
        if cur >= 73:
            print("FOUND 73")
            sys.exit(0)
    if not improved:
        print("converged at", cur)
        break
print("final", cur)
json.dump(lines, open(r"research/kobon16/best_fixed_triple.json", "w"))
