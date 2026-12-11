import sys, math, random, time
from itertools import combinations
from collections import Counter, defaultdict
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, inter

def core_from_angles(angs):
    L = [(math.cos(a), math.sin(a), -1.0) for a in angs]
    V = [inter(L[i], L[(i+1) % 6]) for i in range(6)]
    if any(v is None for v in V):
        return None
    def line_through(P, Q):
        x1,y1=P; x2,y2=Q
        return (y1-y2, x2-x1, x1*y2-x2*y1)
    P = inter(line_through(V[0],V[3]), line_through(V[1],V[4]))
    if P is None:
        return None
    diags = [line_through(P, V[i]) for i in range(3)]
    return L + diags

def signature(L):
    n = 9
    out = []
    for i in range(n):
        d = (-L[i][1], L[i][0])
        pts = []
        for j in range(n):
            if i == j: continue
            P = inter(L[i], L[j])
            if P is None: return None
            pts.append((P[0]*d[0] + P[1]*d[1], j))
        pts.sort()
        groups = []
        cur = []
        last = None
        for t, j in pts:
            if last is not None and abs(t - last) > 1e-7:
                groups.append(tuple(sorted(cur))); cur = []
            cur.append(j); last = t
        if cur: groups.append(tuple(sorted(cur)))
        out.append(tuple(groups))
    return tuple(out)

random.seed(999)
N = 100000
t0 = time.time()
types = {}
counts = Counter()
T_of_type = {}
mismatch = 0
for trial in range(N):
    angs = [0.0] + sorted(random.uniform(0, 2*math.pi) for _ in range(5))
    L = core_from_angles(angs)
    if L is None: continue
    sig = signature(L)
    if sig is None: continue
    T = len(base_triangles(L))
    counts[sig] += 1
    if sig in T_of_type:
        if T_of_type[sig] != T:
            mismatch += 1
    else:
        T_of_type[sig] = T
    if trial % 20000 == 0 and trial:
        print("...", trial, "types", len(counts), "elapsed", round(time.time()-t0,1), flush=True)
print("tested", N, "distinct types", len(counts), "T mismatches", mismatch)
print("T distribution of types:", Counter(T_of_type.values()).most_common())
print("top types by frequency:")
for sig, c in counts.most_common(10):
    print("  count", c, "T", T_of_type[sig])
print("types with T=18:", sum(1 for t in T_of_type.values() if t == 18))
print("types with T>=19:", sum(1 for t in T_of_type.values() if t >= 19))
