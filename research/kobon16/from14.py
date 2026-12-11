import sys, time, json
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from normalize import normalize_lines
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


lines, claimed = parse_lean(r"research/kobon16/N014T00054H10576514.lean")
lines, _ = normalize_lines(lines)
base_tris = base_triangles(lines)
print("base", len(base_tris), flush=True)
tp = [(A, B, C) for (_, _, _, A, B, C) in base_tris]
cands, nv = candidates(lines)
print("candidates", len(cands), "vertices", nv, flush=True)
t0 = time.time()
by_sig = {}
for idx, (m, b) in enumerate(cands):
    c = count_fast(lines, tp, m, b)
    if c is not None and c >= 65:
        arr = lines + [(m, -1.0, b)]
        s = signature(arr)
        if s is not None and s not in by_sig:
            by_sig[s] = arr
            print(f"new 65+ type at {idx}: count {c}, types {len(by_sig)}", flush=True)
print("distinct 65+ types", len(by_sig), "time", time.time() - t0, flush=True)

best_all = 0
for si, arr in enumerate(by_sig.values()):
    bt = base_triangles(arr)
    tp2 = [(A, B, C) for (_, _, _, A, B, C) in bt]
    c2, _ = candidates(arr)
    best = (-1, None)
    for (m, b) in c2:
        c = count_fast(arr, tp2, m, b)
        if c is not None and c > best[0]:
            best = (c, (m, b))
    print(f"type {si}: base {len(bt)} -> best16 {best[0]}", flush=True)
    if best[0] > best_all:
        best_all = best[0]
        json.dump({"base": arr, "add": best[1], "count": best[0]},
                  open(r"research/kobon16/from14_best.json", "w"))
    if best[0] >= 73:
        print("FOUND 73", flush=True)
        break
print("BEST_ALL", best_all)
