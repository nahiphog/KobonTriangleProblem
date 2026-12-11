import sys, time
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean, precompute_blockers

def sweep_np(lines, k=16, chunk=20000):
    n = len(lines)
    recs = precompute_blockers(lines)  # (triple_mask, blocker_mask, triple)
    # keep only triples that could ever fit in a k-subset
    recs = [(tm, bm, tr) for tm, bm, tr in recs if bin(bm).count("1") <= k - 3]
    print(f"n={n}: candidate triples with |B| <= {k-3}: {len(recs)}")
    subsets = list(combinations(range(n), k))
    m = len(subsets)
    print(f"subsets: {m}")
    best = (-1, None)
    hist = {}
    for start in range(0, m, chunk):
        block = subsets[start:start+chunk]
        B = len(block)
        inc = np.zeros((n, B), dtype=bool)
        for c in range(k):
            inc[np.array([s[c] for s in block]), np.arange(B)] = True
        counts = np.zeros(B, dtype=np.int16)
        for tm, bm, tr in recs:
            i, j, kk = tr
            ok = inc[i] & inc[j] & inc[kk]
            b = bm
            while b:
                low = b & -b
                idx = low.bit_length() - 1
                ok &= ~inc[idx]
                b ^= low
            counts += ok
        mx = int(counts.max())
        if mx > best[0]:
            pos = int(counts.argmax())
            best = (mx, block[pos])
        for v in counts.tolist():
            hist[v] = hist.get(v, 0) + 1
    return best, hist

if __name__ == "__main__":
    name = sys.argv[1]
    lines, claimed = parse_lean(f"research/kobon16/{name}.lean")
    t0 = time.time()
    (mx, sub), hist = sweep_np(lines, 16)
    print("BEST", mx, "subset", sub, "time", time.time()-t0)
    print("TOP HIST", sorted(hist.items(), reverse=True)[:15])
