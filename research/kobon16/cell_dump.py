import sys, math, random, time, json
import numpy as np
from itertools import combinations
sys.path.insert(0, r"research/kobon16")
from augment import inter
from cell_walk import lines_from_theta, det3, signature, t_from_sig

TWO_PI=2*math.pi
ZERO={('det',(0,1,6)),('det',(0,5,8)),('det',(1,2,7)),('det',(2,3,8)),
      ('det',(3,4,6)),('det',(4,5,7)),('det',(6,7,8))}

def disc_all(x):
    L=lines_from_theta(x)
    if L is None: return None
    out={}
    for tri in combinations(range(9),3):
        L1,L2,L3=L[tri[0]],L[tri[1]],L[tri[2]]
        n1=math.sqrt(sum(v*v for v in L1)); n2=math.sqrt(sum(v*v for v in L2)); n3=math.sqrt(sum(v*v for v in L3))
        out[('det',tri)]=det3(L1,L2,L3)/(n1*n2*n3)
    for i,j in combinations(range(9),2):
        out[('par',(i,j))]=(L[i][0]*L[j][1]-L[j][0]*L[i][1])/(
            math.hypot(L[i][0],L[i][1])*math.hypot(L[j][0],L[j][1]))
    return out

KEYS=[k for k in disc_all(np.array([0.8,2.2,3.6,4.3,5.4])) if k not in ZERO]

def fval(x,k):
    d=disc_all(x); return None if d is None else d.get(k)

def inside(y):
    return all(y[i]>y[i-1]+1e-4 for i in range(1,5)) and y[0]>1e-4 and y[4]<TWO_PI-1e-4

def crossing(x,key,max_t=0.6):
    f0=fval(x,key)
    if f0 is None: return None
    h=1e-6; g=np.zeros(5)
    for i in range(5):
        xp=x.copy(); xm=x.copy(); xp[i]+=h; xm[i]-=h
        fp=fval(xp,key); fm=fval(xm,key)
        if fp is None or fm is None: return None
        g[i]=(fp-fm)/(2*h)
    ng=np.linalg.norm(g)
    if ng<1e-9: return None
    d=-np.sign(f0)*g/ng
    t=1e-3; pf=f0; pt=0.0
    while t<max_t:
        y=x+t*d
        if not inside(y): break
        fy=fval(y,key)
        if fy is None: break
        if fy*pf<=0:
            lo,hi=pt,t
            for _ in range(50):
                mid=(lo+hi)/2; ym=x+mid*d; fm=fval(ym,key)
                if fm is None: break
                if fm*pf<=0: hi=mid
                else: lo=mid
            return x+hi*d,d,hi
        pt=t; pf=fy; t*=1.4
    return None

def neighbor(x,key):
    r=crossing(x,key)
    if r is None: return None
    b,d,t=r
    for delta in (1e-2,3e-2,5e-2):
        y=b+delta*d
        if not inside(y): continue
        dx=disc_all(x); dy=disc_all(y)
        if dx is None or dy is None: continue
        ch=[k for k in KEYS if dx[k]*dy[k]<0]
        if ch==[key] and min(abs(dy[k]) for k in KEYS if k!=key)>1e-4:
            return y
    return None

def bfs(seed,limit=2000):
    s=signature(seed); vis={s:np.array(seed)}; q=[np.array(seed)]
    while q and len(vis)<limit:
        x=q.pop(0)
        for key in KEYS:
            y=neighbor(x,key)
            if y is None: continue
            sy=signature(y)
            if sy is None or sy in vis: continue
            vis[sy]=np.array(y); q.append(np.array(y))
            if len(vis)%100==0: print("cells",len(vis),flush=True)
            if len(vis)>=limit: break
    return vis

mode=sys.argv[1] if len(sys.argv)>1 else "0"
if mode=="0":
    ts=[4.0,-1.0,-2.0,0.2,-0.2,2/3]
    def t2a(t): return math.atan2(2*t/(1+t*t),(1-t*t)/(1+t*t))%(2*math.pi)
    base=sorted(t2a(t) for t in ts); base=[(a-base[0])%(2*math.pi) for a in base]
    seed=np.array(base[1:])
else:
    ref=set(json.load(open(r"research/kobon16/bfs_types.json")))
    random.seed(2026); seed=None
    for _ in range(2000):
        x=np.array(sorted(random.uniform(0.05,2*TWO_PI-0.05) for _ in range(5)))
        s=signature(x)
        if s is not None and str(s) in ref:
            seed=x; break
print("mode",mode,"seed",seed)
t0=time.time()
v=bfs(seed,limit=2000)
out=[{"sig":str(s),"x":[float(z) for z in x],"T":int(t_from_sig(s))} for s,x in v.items()]
json.dump(out,open(rf"research/kobon16/component_{mode}.json","w"))
print("saved",len(out),"time",round(time.time()-t0,1))
