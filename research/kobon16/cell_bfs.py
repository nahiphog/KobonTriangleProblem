import sys, math, random, time
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import base_triangles, inter
from cell_walk import lines_from_theta, det3, signature, t_from_sig

TWO_PI = 2*math.pi

def disc_all(x):
    L = lines_from_theta(x)
    if L is None: return None
    out = {}
    for tri in combinations(range(9),3):
        L1,L2,L3 = L[tri[0]],L[tri[1]],L[tri[2]]
        n1 = math.sqrt(L1[0]*L1[0]+L1[1]*L1[1]+L1[2]*L1[2])
        n2 = math.sqrt(L2[0]*L2[0]+L2[1]*L2[1]+L2[2]*L2[2])
        n3 = math.sqrt(L3[0]*L3[0]+L3[1]*L3[1]+L3[2]*L3[2])
        out[('det',tri)] = det3(L1,L2,L3)/(n1*n2*n3)
    for i,j in combinations(range(9),2):
        out[('par',(i,j))] = (L[i][0]*L[j][1]-L[j][0]*L[i][1]) / (
            math.hypot(L[i][0],L[i][1])*math.hypot(L[j][0],L[j][1]))
    return out

ZERO = {('det',(0,1,6)),('det',(0,5,8)),('det',(1,2,7)),('det',(2,3,8)),
        ('det',(3,4,6)),('det',(4,5,7)),('det',(6,7,8))}
KEYS = None

def init_keys():
    global KEYS
    d = disc_all(np.array([0.8,2.2,3.6,4.3,5.4]))
    KEYS = [k for k in d if k not in ZERO]

def fval(x, key):
    d = disc_all(x)
    return None if d is None else d.get(key)

def crossing(x, key, max_t=0.6):
    f0 = fval(x, key)
    if f0 is None: return None
    h = 1e-6
    grad = np.zeros(5)
    for i in range(5):
        xp = x.copy(); xm = x.copy()
        xp[i] += h; xm[i] -= h
        fp = fval(xp, key); fm = fval(xm, key)
        if fp is None or fm is None: return None
        grad[i] = (fp-fm)/(2*h)
    ng = np.linalg.norm(grad)
    if ng < 1e-9: return None
    direction = -np.sign(f0) * grad/ng
    # ensure moving inside the ordered simplex
    def inside(y):
        return all(y[i] > y[i-1]+1e-4 for i in range(1,5)) and y[0] > 1e-4 and y[4] < TWO_PI-1e-4
    t = 1e-3
    prev_f = f0; prev_t = 0.0
    while t < max_t:
        y = x + t*direction
        if not inside(y):
            break
        fy = fval(y, key)
        if fy is None: break
        if fy*prev_f <= 0:
            # bisect between prev_t and t
            lo, hi = prev_t, t
            for _ in range(50):
                mid = (lo+hi)/2
                ym = x + mid*direction
                fm = fval(ym, key)
                if fm is None: break
                if fm*prev_f <= 0: hi = mid
                else: lo = mid
            return x + hi*direction, direction, hi
        prev_t = t; prev_f = fy
        t *= 1.4
    return None

def neighbor(x, key):
    res = crossing(x, key)
    if res is None: return None
    b, direction, t = res
    for delta in (1e-2, 3e-2, 5e-2):
        y = b + delta*direction
        if not all(y[i] > y[i-1]+1e-4 for i in range(1,5)): continue
        if y[0] <= 1e-4 or y[4] >= TWO_PI-1e-4: continue
        dx = disc_all(x); dy = disc_all(y)
        if dx is None or dy is None: continue
        changed = [k for k in KEYS if dx[k]*dy[k] < 0]
        if changed == [key] and min(abs(dy[k]) for k in KEYS if k != key) > 1e-4:
            return y
    return None

def bfs(seed, limit=50):
    init_keys()
    s = signature(seed)
    visited = {s: seed}
    queue = [seed]
    t0 = time.time()
    while queue and len(visited) < limit:
        x = queue.pop(0)
        for key in KEYS:
            y = neighbor(x, key)
            if y is None: continue
            sy = signature(y)
            if sy is None or sy in visited: continue
            visited[sy] = y
            queue.append(y)
            print("new cell", len(visited), "T", t_from_sig(sy), "from", key, "time", round(time.time()-t0,1), flush=True)
            if len(visited) >= limit: break
    return visited

ts=[4.0,-1.0,-2.0,0.2,-0.2,2/3]
def t_to_angle(t): return math.atan2(2*t/(1+t*t),(1-t*t)/(1+t*t))%(2*math.pi)
base=sorted(t_to_angle(t) for t in ts); base=[(a-base[0])%(2*math.pi) for a in base]
seed=np.array(base[1:])
init_keys()
print("keys", len(KEYS), "seed T", t_from_sig(signature(seed)))
v = bfs(seed, limit=1000)
print("visited", len(v))
import json
json.dump([str(k) for k in v.keys()], open(r"research/kobon16/bfs_types.json","w"))
print("max T", max(t_from_sig(k) for k in v.keys()))
