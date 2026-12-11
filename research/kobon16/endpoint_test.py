import json, math
import numpy as np
from itertools import combinations
from collections import Counter, defaultdict

d=json.load(open(r"research/kobon16/best72_tp1.json"))
L0=[np.array(x,dtype=float) for x in d["lines"]]
m=16

def inter(L,i,j):
    a,b=L[i],L[j]; dd=a[0]*b[1]-a[1]*b[0]
    if abs(dd)<1e-12: return None
    return np.array([(a[1]*b[2]-a[2]*b[1])/dd,(a[2]*b[0]-a[0]*b[2])/dd])

def analyze(L):
    pts={}
    for i,j in combinations(range(m),2):
        P=inter(L,i,j)
        if P is None: return None
        pts[(i,j)]=P; pts[(j,i)]=P
    # orders and blocks
    order={}
    for i in range(m):
        arr=sorted([(pts[(i,j)][0],pts[(i,j)][1],j) for j in range(m) if j!=i])
        order[i]=arr
    # blocks
    pos=[{} for _ in range(m)]
    for i in range(m):
        blk=-1; last=None
        for x,y,j in order[i]:
            key=(round(x,7),round(y,7))
            if key!=last: blk+=1; last=key
            pos[i][j]=blk
    tri=[]
    for a,b,c in combinations(range(m),3):
        if abs(pos[a][b]-pos[a][c])!=1: continue
        if abs(pos[b][a]-pos[b][c])!=1: continue
        if abs(pos[c][a]-pos[c][b])!=1: continue
        tri.append((a,b,c))
    # segments: consecutive distinct points on each line
    segs=set(); seg_pts={}
    for i in range(m):
        uniq=[]
        for x,y,j in order[i]:
            k=(round(x,7),round(y,7))
            if not uniq or uniq[-1]!=k: uniq.append(k)
        for t in range(len(uniq)-1):
            key=(i,frozenset((uniq[t],uniq[t+1])))
            segs.add(key); seg_pts[key]=(uniq[t],uniq[t+1])
    owner=defaultdict(int)
    for t in tri:
        for a in t:
            o=[x for x in t if x!=a]
            s1=(round(pts[(a,o[0])][0],7),round(pts[(a,o[0])][1],7))
            s2=(round(pts[(a,o[1])][0],7),round(pts[(a,o[1])][1],7))
            owner[(a,frozenset((s1,s2)))]+=1
    return pts,order,segments_status(segs,owner),tri

def segments_status(segs,owner):
    st={}
    for s in segs:
        c=owner.get(s,0)
        st[s]="missing" if c==0 else ("used" if c==1 else "shared")
    return st

def single_endpoint_check(L):
    r=analyze(L)
    if r is None: return None
    pts,order,st,tri=r
    # extremes: first and last block per line
    ext={}
    for i in range(m):
        if not order[i]: continue
        first=order[i][0]; last=order[i][-1]
        ext[i]=( (round(first[0],7),round(first[1],7)), (round(last[0],7),round(last[1],7)) )
    # perfect lines
    missing_by={i:0 for i in range(m)}
    for (i,s),v in st.items():
        if v=="missing": missing_by[i]+=1
    res=Counter(); details=[]
    for i in range(m):
        if missing_by[i]>0: continue
        for side in (0,1):
            v=ext[i][side]
            # crossing line at v
            cross=None
            for j in range(m):
                if j==i: continue
                if (round(pts[(i,j)][0],7),round(pts[(i,j)][1],7))==v: cross=j; break
            if cross is None: continue
            # is v extreme on cross?
            oncross = v in ext.get(cross,())
            if oncross: continue  # double endpoint, not single
            # segments of cross adjacent to v: find the two segments containing v
            adj=[]
            for (k,s),val in st.items():
                if k!=cross: continue
                if v in s: adj.append(val)
            res[tuple(sorted(adj))]+=1
            details.append((i,cross,v,adj))
    return res,details,missing_by

res,det,mb=single_endpoint_check(L0)
print("single-endpoint adjacent status distribution:")
for k,v in res.items(): print(k,v)
print("examples:",det[:5])
