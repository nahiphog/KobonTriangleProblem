import sys, json, time
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, candidates
from augment_fast import count_fast

data = json.load(open(r"research/kobon16/near15.json"))
data.sort(key=lambda x: -x[0])
print("arrangements", len(data))
results = []
t0 = time.time()
for idx, (c0, arr) in enumerate(data):
    lines = [tuple(x) for x in arr]
    tris = base_triangles(lines)
    tp = [(A, B, C) for (_, _, _, A, B, C) in tris]
    cands, _ = candidates(lines)
    best = (-1, None)
    for (m, b) in cands:
        c = count_fast(lines, tp, m, b)
        if c is not None and c > best[0]:
            best = (c, (m, b))
    results.append((c0, best[0], idx))
    print(f"{idx}: base {c0} (recount {len(tris)}) -> best {best[0]}  elapsed {time.time()-t0:.0f}s", flush=True)
    json.dump(results, open(r"research/kobon16/augment_near15_results.json", "w"))
    if best[0] >= 73:
        print("FOUND 73 at", idx, "base", c0, "add", best[1])
        json.dump({"base": arr, "add": best[1]}, open(r"research/kobon16/found73.json", "w"))
        break
print("MAX", max(r[1] for r in results))
