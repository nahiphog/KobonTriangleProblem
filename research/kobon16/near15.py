import sys, time, json
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from augment import base_triangles, candidates, inter
from augment_fast import count_fast

def signature(lines):
    n = len(lines)
    sig = []
    for i in range(n):
        d = (-lines[i][1], lines[i][0])
        pts = []
        for j in range(n):
            if i == j:
                continue
            P = inter(lines[i], lines[j])
            if P is None:
                return None
            t = P[0] * d[0] + P[1] * d[1]
            pts.append((t, j))
        sig.append(tuple(j for _, j in sorted(pts)))
    return tuple(sorted(sig))

lines15, _ = parse_lean(r"research/kobon16/N015T00065H4d3bf3b4.lean")
found = {}
t0 = time.time()
for drop in range(15):
    base = [L for i, L in enumerate(lines15) if i != drop]
    tris = base_triangles(base)
    tp = [(A, B, C) for (_, _, _, A, B, C) in tris]
    cands, _ = candidates(base)
    local = 0
    for (m, b) in cands:
        c = count_fast(base, tp, m, b)
        if c is not None and c >= 62:
            arr = base + [(m, -1.0, b)]
            s = signature(arr)
            if s is not None and s not in found:
                found[s] = (c, arr)
                local += 1
    print(f"drop {drop}: base {len(tris)} new {local} total {len(found)} elapsed {time.time()-t0:.0f}s", flush=True)
    json.dump([[c, a] for c, a in found.values()], open(r"research/kobon16/near15.json", "w"))
print("distinct >=62:", len(found))
from collections import Counter
print(Counter(c for c, _ in found.values()))
