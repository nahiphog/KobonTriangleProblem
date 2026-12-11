import sys, time
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from augment import base_triangles, candidates
from augment_fast import count_fast

name = sys.argv[1]
k = int(sys.argv[2]) if len(sys.argv) > 2 else 15
thresh = int(sys.argv[3]) if len(sys.argv) > 3 else 59
lines, _ = parse_lean(f"research/kobon16/{name}.lean")
n = len(lines)
found = []
for sub in combinations(range(n), k):
    base = [lines[i] for i in sub]
    tris = base_triangles(base)
    if len(tris) < thresh:
        continue
    tp = [(a, b, c) for (_, _, _, a, b, c) in tris]
    cands, nv = candidates(base)
    best = (-1, None)
    for (m, b) in cands:
        c = count_fast(base, tp, m, b)
        if c is not None and c > best[0]:
            best = (c, (m, b))
    found.append((len(tris), best[0], sub, best[1]))
    print(f"subset {sub}: base {len(tris)} -> best {best[0]} cand {best[1]}", flush=True)
print("MAX", max(f[1] for f in found) if found else None)
