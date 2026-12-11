import sys, time, json
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from augment import base_triangles, candidates
from augment_fast import count_fast

lines, _ = parse_lean(r"research/kobon16/N016T00072H391cf79a.lean")
from augment import inter as _inter
_V = _inter(lines[3], lines[6])
_a, _b, _c = lines[15]
lines[15] = (_a, _b, -(_a*_V[0] + _b*_V[1]))
n = len(lines)
best_all = (-1, None)
t0 = time.time()
for pi, (i, j) in enumerate(combinations(range(n), 2)):
    base = [L for k, L in enumerate(lines) if k not in (i, j)]
    tris = base_triangles(base)
    tp = [(A, B, C) for (_, _, _, A, B, C) in tris]
    cands, _ = candidates(base, n_angles=4, min_eps=1e-3)
    scored = []
    for m, b in cands:
        c = count_fast(base, tp, m, b)
        if c is not None:
            scored.append((c, m, b))
    scored.sort(reverse=True)
    # keep top 2 first additions
    for c1, m1, b1 in scored[:2]:
        arr = base + [(m1, -1.0, b1)]
        tris2 = base_triangles(arr)
        tp2 = [(A, B, C) for (_, _, _, A, B, C) in tris2]
        cands2, _ = candidates(arr, n_angles=4, min_eps=1e-3)
        for m2, b2 in cands2:
            c2 = count_fast(arr, tp2, m2, b2)
            if c2 is not None and c2 > best_all[0]:
                best_all = (c2, (i, j, (m1, b1), (m2, b2)))
                print("new best", best_all[0], "pair", (i, j), "elapsed", time.time()-t0, flush=True)
                if c2 >= 73:
                    json.dump({"pair": (i, j), "add": [(m1, b1), (m2, b2)], "T": c2},
                              open(r"research/kobon16/two_move_forced_73.json", "w"))
                    print("FOUND 73")
                    sys.exit(0)
    if pi % 10 == 0:
        print(f"pair {pi}/120 best {best_all[0]} elapsed {time.time()-t0:.0f}s", flush=True)
print("BEST", best_all[0], best_all[1])
