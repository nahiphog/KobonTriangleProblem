import sys, json, time
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from augment import base_triangles, candidates, count_with_line

name = "N016T00072H391cf79a"
lines, claimed = parse_lean(f"research/kobon16/{name}.lean")
results = []
t0 = time.time()
for drop in range(len(lines)):
    base = [L for idx, L in enumerate(lines) if idx != drop]
    tris = base_triangles(base)
    cands, nv = candidates(base)
    best = (-1, None)
    for (m, b) in cands:
        c, lost, gained = count_with_line(base, tris, (m, -1.0, b))
        if c > best[0]:
            best = (c, (m, b, lost, gained))
    results.append({"drop": drop, "base_tris": len(tris), "best": best[0], "cand": best[1]})
    print(f"drop {drop:2d}: base {len(tris):3d} -> best {best[0]:3d}  cand {best[1]}  elapsed {time.time()-t0:.0f}s", flush=True)
    json.dump(results, open("research/kobon16/augment_all.json", "w"), indent=1)

print("MAX", max(r["best"] for r in results))
