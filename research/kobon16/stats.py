import sys, json
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from augment import inter

def stats(lines):
    n = len(lines)
    # direction per line
    dirs = [(-L[1], L[0]) for L in lines]
    line_pts = [[] for _ in range(n)]
    for i, j in combinations(range(n), 2):
        P = inter(lines[i], lines[j])
        if P is None:
            continue
        for idx in (i, j):
            d = dirs[idx]
            t = P[0] * d[0] + P[1] * d[1]
            line_pts[idx].append((t, round(P[0], 9), round(P[1], 9)))
    # dedupe points per line (concurrency)
    clean = []
    for i in range(n):
        seen = {}
        for t, x, y in line_pts[i]:
            seen.setdefault((x, y), t)
        clean.append(sorted((t, (x, y)) for (x, y), t in seen.items()))
    # segments
    segs = {}
    for i in range(n):
        for s in range(len(clean[i]) - 1):
            segs[(i, s)] = 0
    # mark triangle sides
    tris = []
    for i, j, k in combinations(range(n), 3):
        A = inter(lines[i], lines[j]); B = inter(lines[i], lines[k]); C = inter(lines[j], lines[k])
        if A is None or B is None or C is None:
            continue
        area = (B[0]-A[0])*(C[1]-A[1]) - (B[1]-A[1])*(C[0]-A[0])
        if abs(area) < 1e-12:
            continue
        ok = True
        for l in range(n):
            if l in (i, j, k):
                continue
            s = [lines[l][0]*P[0]+lines[l][1]*P[1]+lines[l][2] for P in (A, B, C)]
            if max(s) > 1e-9 and min(s) < -1e-9:
                ok = False; break
        if not ok:
            continue
        tris.append((i, j, k))
        for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
            # side on line a between intersections with b and c
            Pa = inter(lines[a], lines[b]); Pb = inter(lines[a], lines[c])
            if Pa is None or Pb is None:
                continue
            ca = clean[a]
            def pos(P):
                for idx, (t, Q) in enumerate(ca):
                    if abs(Q[0]-P[0]) < 1e-7 and abs(Q[1]-P[1]) < 1e-7:
                        return idx
                return None
            ia, ib = pos(Pa), pos(Pb)
            if ia is None or ib is None or abs(ia-ib) != 1:
                continue
            segs[(a, min(ia, ib))] += 1
    u = sum(1 for v in segs.values() if v == 0)
    d = sum(1 for v in segs.values() if v >= 2)
    over = sum(1 for v in segs.values() if v > 2)
    return len(tris), len(segs), u, d, over

if __name__ == "__main__":
    for path in sys.argv[1:]:
        if path.endswith(".json"):
            lines = [tuple(x) for x in json.load(open(path))]
        else:
            lines, _ = parse_lean(path)
        print(path, stats(lines))
