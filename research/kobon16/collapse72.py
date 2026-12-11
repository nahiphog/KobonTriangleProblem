import sys, json, time
from fractions import Fraction
from itertools import combinations, permutations
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, inter
from normalize import normalize_lines
from kobon import all_triangles

arrs = json.load(open(r"research/kobon16/all72.json"))
print("arrangements", len(arrs))
best = (-1, None)
t0 = time.time()
for ai, rec in enumerate(arrs):
    lines, _ = normalize_lines([tuple(x) for x in rec["lines"]])
    if len(base_triangles(lines)) != rec["T"]:
        print("WARN normalization changed", ai, len(base_triangles(lines)), rec["T"])
    for i, j, k in combinations(range(len(lines)), 3):
        for a, b, c in ((i, j, k), (i, k, j), (j, k, i)):
            V = inter(lines[a], lines[b])
            if V is None:
                continue
            aa, bb, cc = lines[c]
            new = list(lines)
            new[c] = (aa, bb, -(aa * V[0] + bb * V[1]))
            cnt = len(base_triangles(new))
            if cnt >= 73:
                ex = [tuple(Fraction(v) for v in L) for L in new]
                ce = len(all_triangles(ex))
                if ce > best[0]:
                    best = (ce, (ai, i, j, k, (a, b, c)))
                    print("new best", best, "elapsed", time.time()-t0, flush=True)
                if ce >= 73:
                    json.dump({"lines": new, "T": ce, "meta": (ai, i, j, k, (a, b, c))},
                              open(r"research/kobon16/collapse73.json", "w"))
                    print("FOUND 73")
                    sys.exit(0)
    print(f"arr {ai} done, best {best[0]}, elapsed {time.time()-t0:.0f}s", flush=True)
print("BEST", best)
