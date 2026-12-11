import sys, math, time
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, candidates, inter
from augment_fast import count_fast

def core():
    L = []
    for th in (0, 60, 120):
        nn = math.radians(th + 90)
        L.append((math.cos(nn), math.sin(nn), 0.0))
    for th in (30, 90, 150, 210, 270, 330):
        nn = math.radians(th)
        L.append((math.cos(nn), math.sin(nn), -1.0))
    return L

def greedy(add=7, beam=1):
    states = [(len(base_triangles(core())), core())]
    for step in range(add):
        nxt = []
        for score, lines in states:
            tris = base_triangles(lines)
            tp = [(A, B, C) for (_, _, _, A, B, C) in tris]
            cands, _ = candidates(lines, n_angles=4, min_eps=1e-3)
            scored = []
            for m, b in cands:
                c = count_fast(lines, tp, m, b)
                if c is not None:
                    scored.append((c, m, b))
            scored.sort(reverse=True)
            for c, m, b in scored[:beam]:
                nxt.append((c, lines + [(m, -1.0, b)]))
        nxt.sort(key=lambda x: -x[0])
        # dedupe by rough signature
        seen = set(); keep = []
        for c, L in nxt:
            sig = tuple(sorted((round(a, 6), round(b, 6), round(cc, 6)) for a, b, cc in L))
            if sig in seen:
                continue
            seen.add(sig); keep.append((c, L))
        states = keep[:beam]
        print("step", step + 1, "best", states[0][0], "n", len(states[0][1]), flush=True)
    return states[0]

if __name__ == "__main__":
    t0 = time.time()
    score, lines = greedy(int(sys.argv[1]) if len(sys.argv) > 1 else 7,
                          int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    print("final count", len(base_triangles(lines)), "time", time.time() - t0)
