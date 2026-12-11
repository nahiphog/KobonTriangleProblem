import sys, math, random, time
import numpy as np
sys.path.insert(0, r"research/kobon16")
from cell_engine import build_lines, signature, disc_all, t_from_sig, MARGIN, TOL

TWO_PI=2*math.pi
random.seed(4242)

def inside(y):
    return all(y[i]>y[i-1]+1e-5 for i in range(1,5)) and y[0]>1e-5 and y[4]<TWO_PI-1e-5

def eval_at(z):
    L=build_lines(z)
    if L is None: return None,None,None
    d=disc_all(L)
    if min(abs(v) for v in d.values())<=MARGIN: return None,None,None
    s=signature(L)
    if s is None: return None,None,None
    return s,L,d

def neighbor_on_segment(x,y,sig_x,max_iter=45):
    # y must have a different signature and good margin
    lo,hi=0.0,1.0
    for _ in range(max_iter):
        mid=(lo+hi)/2
        z=x+mid*(y-x)
        s,_,_=eval_at(z)
        if s is None:
            # near boundary; shrink toward lo? treat as far side
            hi=mid
        elif s==sig_x:
            lo=mid
        else:
            hi=mid
    # step beyond the boundary on the far side
    for extra in (0.01,0.02,0.05,0.1):
        z=x+(hi+extra)*(y-x)
        if not inside(z): continue
        s,L,d=eval_at(z)
        if s is not None and s!=sig_x:
            return z,s
    return None,None

def segment_neighbors(x,sig_x,M=60):
    found={}
    for _ in range(M):
        u=np.array([random.gauss(0,1) for _ in range(5)]); n=np.linalg.norm(u)
        if n<1e-9: continue
        u/=n
        r=random.choice([0.05,0.1,0.2,0.4])
        y=x+r*u
        if not inside(y): continue
        s,L,d=eval_at(y)
        if s is None or s==sig_x: continue
        z,s2=neighbor_on_segment(x,y,sig_x)
        if z is None: continue
        key=str(s2)
        if key not in found:
            found[key]=z
    return found

def bfs_seg(seed,limit=3000,verbose=False):
    s0,L0,d0=eval_at(np.array(seed))
    vis={s0:np.array(seed)}; q=[s0]; t0=time.time()
    while q and len(vis)<limit:
        s=q.pop(0); x=vis[s]
        for key,z in segment_neighbors(x,s).items():
            if key in vis: continue
            s2,L2,d2=eval_at(z)
            if s2 is None: continue
            vis[s2]=np.array(z); q.append(s2)
            if verbose and len(vis)%50==0:
                print("cells",len(vis),"time",round(time.time()-t0,1),flush=True)
            if len(vis)>=limit: break
    return vis
