import sys, random, math, time
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from stats_exact import inter, crosses
from r6_core_analyze import build
from kobon import all_triangles

def r_at(L, P):
    cnt = 0
    for a,b,c in combinations(range(9),3):
        A=inter(L[a],L[b]); B=inter(L[a],L[c]); C=inter(L[b],L[c])
        if A is None or B is None or C is None: continue
        area=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
        if area==0: continue
        if not any(Q==P for Q in (A,B,C)): continue
        if any(crosses(L[l],A,B,C) for l in range(9) if l not in (a,b,c)): continue
        cnt += 1
    return cnt

random.seed(77)
best_ts = [F(0), F(1,4), F(1,3), F(1,2), F(-3), F(-4)]
T6,dg,V,P = build(best_ts); L = T6+dg
best_T = len(all_triangles(L))
print("start", best_T, flush=True)
t0 = time.time()
cur_ts = list(best_ts); cur_T = best_T
for it in range(30000):
    ts = list(cur_ts)
    i = random.randrange(6)
    delta = F(random.choice([-1,1]), random.choice([50,100,200,500,1000]))
    ts[i] = ts[i] + delta
    if ts[i] == ts[i] - delta:
        continue
    T6b,dgb,Vb,P = build(ts); L = T6b+dgb if T6b is not None else None
    if L is None:
        continue
    if r_at(L, P) != 6:
        continue
    T = len(all_triangles(L))
    if T >= cur_T:
        cur_ts = ts; cur_T = T
        if T > best_T:
            best_T = T; best_ts = ts
            print("new best", T, "it", it, "ts", [str(x) for x in ts], "elapsed", round(time.time()-t0,1), flush=True)
    if it % 5000 == 0 and it:
        # restart from best with a kick
        cur_ts = list(best_ts)
        j = random.randrange(6)
        cur_ts[j] += F(random.choice([-1,1]), random.choice([20,50]))
        T6c,dgc,Vc,P2 = build(cur_ts); L2 = T6c+dgc if T6c is not None else None
        if L2 and r_at(L2, P2) == 6:
            cur_T = len(all_triangles(L2))
        else:
            cur_ts = list(best_ts); cur_T = best_T
        print("restart", it, "best", best_T, flush=True)
print("FINAL", best_T, [str(x) for x in best_ts])
