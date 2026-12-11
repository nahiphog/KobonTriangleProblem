import sys, json, time
from fractions import Fraction
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, candidates, inter
from augment_fast import count_fast
from normalize import normalize_lines
from kobon import all_triangles


def signature(lines):
    n = len(lines)
    out = []
    for i in range(n):
        d = (-lines[i][1], lines[i][0])
        pts = []
        for j in range(n):
            if i == j:
                continue
            P = inter(lines[i], lines[j])
            if P is None:
                return None
            pts.append((P[0] * d[0] + P[1] * d[1], j))
        out.append(tuple(j for _, j in sorted(pts)))
    return tuple(sorted(out))


data = json.load(open(r"research/kobon16/near15.json"))
data.sort(key=lambda x: -x[0])
bases = [(c, a) for c, a in data if c == 65]
print("bases", len(bases))
saved = {}
for bi, (c0, arr) in enumerate(bases):
    lines, _ = normalize_lines([tuple(x) for x in arr])
    tris = base_triangles(lines)
    tp = [(A, B, C) for (_, _, _, A, B, C) in tris]
    cands, _ = candidates(lines, min_eps=1e-5)
    scored = sorted(((count_fast(lines, tp, m, b) or -1, m, b) for m, b in cands), reverse=True)
    best_exact = -1
    best_arr = None
    checked = 0
    for c, m, b in scored:
        if c < 71 or checked >= 12:
            continue
        checked += 1
        ex = [tuple(Fraction(v) for v in L) for L in lines + [(m, -1.0, b)]]
        ce = len(all_triangles(ex))
        if ce > best_exact:
            best_exact = ce
            best_arr = lines + [(m, -1.0, b)]
        if ce >= 73:
            break
    if best_arr is not None and best_exact >= 72:
        s = signature(best_arr)
        if s not in saved:
            saved[s] = {"lines": [tuple(float(v) for v in L) for L in best_arr], "T": best_exact}
        print(f"base {bi}: exact {best_exact}, distinct 72 types {len(saved)}", flush=True)
    else:
        print(f"base {bi}: no 72 found (best {best_exact})", flush=True)
json.dump(list(saved.values()), open(r"research/kobon16/all72.json", "w"))
print("saved", len(saved))
