import sys, math, random, time, json
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import inter
from cell_walk import lines_from_theta, det3, signature, t_from_sig

TWO_PI = 2*math.pi
ZERO = {('det',(0,1,6)),('det',(0,5,8)),('det',(1,2,7)),('det',(2,3,8)),
        ('det',(3,4,6)),('det',(4,5,7)),('det',(6,7,8))}

def disc_all(x):
    L = lines_from_theta(x)
    if L is None: return None
    out = {}
    for tri in combinations(range(9),3):
        L1,L2,L3 = L[tri[0]],L[tri[1]],L[tri[2]]
        n1=math.sqrt(sum(v*v for v in L1)); n2=math.sqrt(sum(v*v for v in L2)); n3=math.sqrt(sum(v*v for v in L3))
        out[('det',tri)] = det3(L1,L2,L3)/(n1*n2*n3)
    for i,j in combinations(range(9),2):
        out[('par',(i,j))] = (L[i][0]*L[j][1]-L[j][0]*L[i][1])/(
            math.hypot(L[i][0],L[i][1])*math.hypot(L[j][0],L[j][1]))
    return out

KEYS = [k for k in disc_all(np.array([0.8,2.2,3.6,4.3,5.4])) if k not in ZERO]

def fval(x,key):
    d=disc_all(x); return None if d is None else d.get(key)

def inside(y):
    return all(y[i]>y[i-1]+1e-4 for i in range(1,5)) and y[0]>1e-4 and y[4]<TWO_PI-1e-4

def find_root(x,key,direction,max_t=0.6):
    f0=fval(x,key)
    if f0 is None: return None
    t=1e-3; pf=f0; pt=0.0
    while t<max_t:
        y=x+t*direction
        if not inside(y): break
        fy=fval(y,key)
        if fy is None: break
        if fy*pf<=0:
            lo,hi=pt,t
            for _ in range(60):
                mid=(lo+hi)/2; ym=x+mid*direction; fm=fval(ym,key)
                if fm is None: break
                if fm*pf<=0: hi=mid
                else: lo=mid
            return x+hi*direction,hi
        pt=t; pf=fy; t*=1.4
    return None

def robust_neighbors(x,key,delta=1e-2):
    f0=fval(x,key)
    if f0 is None: return []
    h=1e-6; grad=np.zeros(5)
    for i in range(5):
        xp=x.copy(); xm=x.copy(); xp[i]+=h; xm[i]-=h
        fp=fval(xp,key); fm=fval(xm,key)
        if fp is None or fm is None: return []
        grad[i]=(fp-fm)/(2*h)
    dirs=[]
    if np.linalg.norm(grad)>1e-9: dirs.append(grad/np.linalg.norm(grad))
    random.seed(12345)
    for _ in range(8):
        v=np.array([random.gauss(0,1) for _ in range(5)])
        dirs.append(v/np.linalg.norm(v))
    out=[]
    for v in dirs:
        for s in (1,-1):
            rr=find_root(x,key,s*v)
            if rr is None: continue
            b,t=rr
            for d in (delta,3*delta):
                y=b+d*s*v
                if not inside(y): continue
                dx=disc_all(x); dy=disc_all(y)
                if dx is None or dy is None: continue
                changed=[k for k in KEYS if dx[k]*dy[k]<0]
                if changed==[key] and min(abs(dy[k]) for k in KEYS if k!=key)>1e-4:
                    out.append(y)
    return out


def crossing_simple(x,key,max_t=0.6):
    f0=fval(x,key)
    if f0 is None: return None
    h=1e-6; grad=np.zeros(5)
    for i in range(5):
        xp=x.copy(); xm=x.copy(); xp[i]+=h; xm[i]-=h
        fp=fval(xp,key); fm=fval(xm,key)
        if fp is None or fm is None: return None
        grad[i]=(fp-fm)/(2*h)
    ng=np.linalg.norm(grad)
    if ng<1e-9: return None
    direction=-np.sign(f0)*grad/ng
    t=1e-3; pf=f0; pt=0.0
    while t<max_t:
        y=x+t*direction
        if not inside(y): break
        fy=fval(y,key)
        if fy is None: break
        if fy*pf<=0:
            lo,hi=pt,t
            for _ in range(50):
                mid=(lo+hi)/2; ym=x+mid*direction; fm=fval(ym,key)
                if fm is None: break
                if fm*pf<=0: hi=mid
                else: lo=mid
            return x+hi*direction,direction,hi
        pt=t; pf=fy; t*=1.4
    return None

def neighbor_simple(x,key):
    res=crossing_simple(x,key)
    if res is None: return None
    b,direction,t=res
    for delta in (1e-2,3e-2,5e-2):
        y=b+delta*direction
        if not inside(y): continue
        dx=disc_all(x); dy=disc_all(y)
        if dx is None or dy is None: continue
        changed=[k for k in KEYS if dx[k]*dy[k]<0]
        if changed==[key] and min(abs(dy[k]) for k in KEYS if k!=key)>1e-4:
            return y
    return None

# BFS from second seed
def bfs(seed,limit=2000):
    s=signature(seed); visited={s:seed}; queue=[seed]
    while queue and len(visited)<limit:
        x=queue.pop(0)
        for key in KEYS:
            y=neighbor_simple(x,key)
            if y is None: continue
            sy=signature(y)
            if sy is None or sy in visited: continue
            visited[sy]=y; queue.append(y)
            if len(visited)%50==0: print('cells',len(visited),flush=True)
            if len(visited)>=limit: break
    return visited

ref=set(json.load(open(r"research/kobon16/bfs_types.json")))
random.seed(2026)
seed=None
for _ in range(1000):
    x=np.array(sorted(random.uniform(0.05,2*TWO_PI-0.05) for _ in range(5)))
    s=signature(x)
    if s is not None and str(s) in ref:
        seed=x; break
print("seed found", seed is not None)
t0=time.time()
v=bfs(seed,limit=2000)
print("visited",len(v),"time",round(time.time()-t0,1))
extras=[(s,x) for s,x in v.items() if str(s) not in ref]
print("extras",len(extras))
# stability of first 12 extras
stable=[]
for s,x in extras[:12]:
    cnt=0
    for _ in range(50):
        y=x+np.array([random.gauss(0,1e-5) for _ in range(5)])
        if not inside(y): continue
        if signature(y)==s: cnt+=1
    print("extra T",t_from_sig(s),"stable",cnt,"/50")
    if cnt>=45: stable.append((s,x))
print("stable extras tested",len(stable))
# try crossings from stable extras into ref
for s,x in stable[:6]:
    found=None
    for key in KEYS:
        for y in robust_neighbors(x,key,delta=3e-2):
            sy=signature(y)
            if sy is not None and str(sy) in ref:
                found=(key,t_from_sig(sy)); break
        if found: break
    print("cross to ref:",found)
