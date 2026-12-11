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


data = json.load(open(r"research/kobon16/near15_eq62.json"))
data.sort(key=lambda x: -x[0])
results = []
t0 = time.time()
for idx, (c0, arr) in enumerate(data):
    raw = [tuple(x) for x in arr]
    lines, _ = normalize_lines(raw)
    tris = base_triangles(lines)
    tp = [(A, B, C) for (_, _, _, A, B, C) in tris]
    cands, _ = candidates(lines, min_eps=1e-5)
    scored = []
    for (m, b) in cands:
        c = count_fast(lines, tp, m, b)
        if c is not None and c >= 70:
            scored.append((c, m, b))
    scored.sort(reverse=True)
    seen = set()
    reps = []
    for (c, m, b) in scored:
        s = signature(lines + [(m, -1.0, b)])
        if s is not None and s not in seen:
            seen.add(s)
            reps.append((c, m, b))
        if len(reps) >= 10:
            break
    exact_best = -1
    exact_arg = None
    for (c, m, b) in reps:
        ex = [tuple(Fraction(v) for v in L) for L in lines + [(m, -1.0, b)]]
        ce = len(all_triangles(ex))
        if ce > exact_best:
            exact_best = ce
            exact_arg = (m, b)
    results.append((c0, len(tris), scored[0][0] if scored else -1, exact_best, idx, len(reps)))
    print(f"{idx}: stored {c0} base {len(tris)} -> float {scored[0][0] if scored else -1} exact {exact_best} types {len(reps)}  elapsed {time.time()-t0:.0f}s", flush=True)
    json.dump(results, open(r"research/kobon16/augment_eq62_results.json", "w"))
    if exact_best >= 73:
        print("FOUND EXACT 73 at", idx, "base", c0, "add", exact_arg)
        json.dump({"base": arr, "add": exact_arg, "exact": exact_best}, open(r"research/kobon16/found73.json", "w"))
        break
print("MAX float", max(r[2] for r in results), "MAX exact", max(r[3] for r in results))



