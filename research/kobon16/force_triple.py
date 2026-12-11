import sys, time
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from augment import base_triangles, inter

lines, _ = parse_lean(r"research/kobon16/N016T00072H391cf79a.lean")
n = len(lines)
print("base count", len(base_triangles(lines)))
res = []
t0 = time.time()
for i, j in combinations(range(n), 2):
    V = inter(lines[i], lines[j])
    if V is None:
        continue
    for k in range(n):
        if k == i or k == j:
            continue
        a, b, c = lines[k]
        c2 = -(a * V[0] + b * V[1])
        newk = (a, b, c2)
        arr = list(lines)
        arr[k] = newk
        cnt = len(base_triangles(arr))
        res.append((cnt, i, j, k))
res.sort(reverse=True)
print("tested", len(res), "time", time.time() - t0)
seen = set()
for cnt, i, j, k in res[:200]:
    key = cnt
    if key in seen:
        continue
    seen.add(key)
    print(cnt, "triple", (i, j, k))
    if len(seen) >= 10:
        break
import json
json.dump(res[:50], open(r"research/kobon16/force_triple.json", "w"))
