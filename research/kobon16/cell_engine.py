import json, math
import numpy as np
from itertools import combinations

CONFIG_PATH = r"research/kobon16/cell_config.json"
CFG = json.load(open(CONFIG_PATH))
TOL = float(CFG["tol"])
MARGIN = float(CFG["margin"])
VERSION = CFG["version"]
TWO_PI = 2*math.pi

ZERO = {('det',(0,1,6)),('det',(0,5,8)),('det',(1,2,7)),('det',(2,3,8)),
        ('det',(3,4,6)),('det',(4,5,7)),('det',(6,7,8))}

def _inter(L1,L2):
    a1,b1,c1=L1; a2,b2,c2=L2
    D=a1*b2-a2*b1
    if abs(D)<1e-14: return None
    return ((b1*c2-b2*c1)/D,(c1*a2-c2*a1)/D)

def _line_through(P,Q):
    x1,y1=P; x2,y2=Q
    a=y1-y2; b=x2-x1; c=x1*y2-x2*y1
    n=math.hypot(a,b)
    return (a/n,b/n,c/n)

def build_lines(x):
    th=[0.0]+list(x)
    L=[(math.cos(t),math.sin(t),-1.0) for t in th]
    V=[_inter(L[i],L[(i+1)%6]) for i in range(6)]
    if any(v is None for v in V): return None
    d0=_line_through(V[0],V[3]); d1=_line_through(V[1],V[4])
    P=_inter(d0,d1)
    if P is None: return None
    d2=_line_through(P,V[2])
    return L+[d0,d1,d2]

def keys_all(L):
    ks=[]
    for tri in combinations(range(9),3):
        if ('det',tri) in ZERO: continue
        ks.append(('det',tri))
    for i,j in combinations(range(9),2):
        ks.append(('par',(i,j)))
    return ks

KEYS = keys_all(None)

def one_disc(L,key):
    if key[0]=='det':
        i,j,k=key[1]
        A,B,C=L[i],L[j],L[k]
        det=(A[0]*(B[1]*C[2]-B[2]*C[1])
             -A[1]*(B[0]*C[2]-B[2]*C[0])
             +A[2]*(B[0]*C[1]-B[1]*C[0]))
        n=(math.sqrt(A[0]*A[0]+A[1]*A[1]+A[2]*A[2])
           *math.sqrt(B[0]*B[0]+B[1]*B[1]+B[2]*B[2])
           *math.sqrt(C[0]*C[0]+C[1]*C[1]+C[2]*C[2]))
        return det/n
    else:
        i,j=key[1]
        A,B=L[i],L[j]
        return (A[0]*B[1]-B[0]*A[1])/(math.hypot(A[0],A[1])*math.hypot(B[0],B[1]))

def disc_all(L):
    return {k:one_disc(L,k) for k in KEYS}

def signature(L):
    n=9; out=[]
    for i in range(n):
        d=(-L[i][1],L[i][0]); pts=[]
        for j in range(n):
            if i==j: continue
            P=_inter(L[i],L[j])
            if P is None: return None
            t=P[0]*d[0]+P[1]*d[1]
            pts.append((t,j))
        pts.sort()
        blocks=[]; cur=[]; last=None
        for t,j in pts:
            if last is not None and abs(t-last)>TOL*max(1.0,abs(t)):
                blocks.append(tuple(sorted(cur))); cur=[]
            cur.append(j); last=t
        if cur: blocks.append(tuple(sorted(cur)))
        out.append(tuple(blocks))
    return tuple(out)

def t_from_sig(sig):
    n=9; pos=[{} for _ in range(n)]
    for i in range(n):
        for bi,blk in enumerate(sig[i]):
            for j in blk: pos[i][j]=bi
    T=0
    for a,b,c in combinations(range(n),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        T+=1
    return T

def inside(y):
    return all(y[i]>y[i-1]+1e-4 for i in range(1,5)) and y[0]>1e-4 and y[4]<TWO_PI-1e-4

def crossing(x,key,Lx,f0,max_t=0.6):
    h=1e-6; g=np.zeros(5)
    for i in range(5):
        xp=x.copy(); xm=x.copy(); xp[i]+=h; xm[i]-=h
        Lp=build_lines(xp); Lm=build_lines(xm)
        if Lp is None or Lm is None: return None
        g[i]=(one_disc(Lp,key)-one_disc(Lm,key))/(2*h)
    ng=np.linalg.norm(g)
    if ng<1e-9: return None
    d=-np.sign(f0)*g/ng
    t=1e-3; pf=f0; pt=0.0
    while t<max_t:
        y=x+t*d
        if not inside(y): break
        Ly=build_lines(y)
        if Ly is None: break
        fy=one_disc(Ly,key)
        if fy*pf<=0:
            lo,hi=pt,t
            for _ in range(55):
                mid=(lo+hi)/2; ym=x+mid*d; Lm=build_lines(ym)
                if Lm is None: break
                fm=one_disc(Lm,key)
                if fm*pf<=0: hi=mid
                else: lo=mid
            return x+hi*d,d
        pt=t; pf=fy; t*=1.4
    return None

def neighbor(x,key,Lx,dx):
    f0=dx[key]
    r=crossing(x,key,Lx,f0)
    if r is None: return None
    b,d=r
    for delta in (1e-2,3e-2,5e-2):
        y=b+delta*d
        if not inside(y): continue
        Ly=build_lines(y)
        if Ly is None: continue
        dy=disc_all(Ly)
        ch=[k for k in KEYS if dx[k]*dy[k]<0]
        if ch==[key] and min(abs(dy[k]) for k in KEYS if k!=key)>MARGIN:
            return y,Ly,dy
    return None

def bfs(seed,limit=2000,verbose=False):
    L0=build_lines(seed)
    s0=signature(L0); d0=disc_all(L0)
    vis={s0:(np.array(seed),L0,d0)}; q=[s0]
    while q and len(vis)<limit:
        s=q.pop(0); x,Lx,dx=vis[s]
        for key in KEYS:
            r=neighbor(x,key,Lx,dx)
            if r is None: continue
            y,Ly,dy=r
            sy=signature(Ly)
            if sy is None or sy in vis: continue
            vis[sy]=(np.array(y),Ly,dy); q.append(sy)
            if verbose and len(vis)%50==0: print("cells",len(vis),flush=True)
            if len(vis)>=limit: break
    return vis
