import sys, math, random, time
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, inter, crosses

def core_from_angles(angs):
    L = [(math.cos(a), math.sin(a), -1.0) for a in angs]
    V = [inter(L[i], L[(i+1) % 6]) for i in range(6)]
    if any(v is None for v in V):
        return None, None
    def line_through(P, Q):
        x1,y1=P; x2,y2=Q
        return (y1-y2, x2-x1, x1*y2-x2*y1)
    P = inter(line_through(V[0],V[3]), line_through(V[1],V[4]))
    if P is None:
        return None, None
    diags = [line_through(P, V[i]) for i in range(3)]
    return L + diags, P

def r_at(L, P):
    cnt = 0
    for a,b,c in combinations(range(9),3):
        A=inter(L[a],L[b]); B=inter(L[a],L[c]); C=inter(L[b],L[c])
        if A is None or B is None or C is None: continue
        area=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
        if abs(area)<1e-12: continue
        if not any(abs(V[0]-P[0])<1e-7 and abs(V[1]-P[1])<1e-7 for V in (A,B,C)): continue
        if any(crosses(L[l],A,B,C) for l in range(9) if l not in (a,b,c)): continue
        cnt += 1
    return cnt

random.seed(4242)
best = -1
hits = 0
t0 = time.time()
N = 300000
for trial in range(N):
    angs = [0.0] + sorted(random.uniform(0, 2*math.pi) for _ in range(5))
    L, P = core_from_angles(angs)
    if L is None:
        continue
    T = len(base_triangles(L))
    if T > best:
        best = T
        print("new best", T, "trial", trial, "elapsed", round(time.time()-t0,1), flush=True)
    if T >= 18:
        if r_at(L, P) == 6:
            hits += 1
            if T >= 19:
                print("FOUND T>=19 LINE CORE", T, angs, flush=True)
                break
    if trial % 50000 == 0 and trial:
        print("...", trial, "best", best, "hits", hits, "elapsed", round(time.time()-t0,1), flush=True)
print("done best", best, "hits", hits, "tested", N)
