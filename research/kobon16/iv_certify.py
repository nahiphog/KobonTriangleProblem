import sys, math
from itertools import combinations
from mpmath import iv

iv.dps = 20

def I(a,b=None):
    if b is None: return iv.mpf([a,a])
    return iv.mpf([a,b])

def sub(a,b): return a-b
def mul(a,b): return a*b

def line_iv(t):
    # t is interval cumulative gap in [0,1]
    ang = 2*iv.pi*t
    return (iv.cos(ang), iv.sin(ang), I(-1))

def inter_iv(A,B):
    a1,b1,c1=A; a2,b2,c2=B
    d=a1*b2-a2*b1
    if d.a<=0<=d.b: return None
    x=(b1*c2-b2*c1)/d
    y=(c1*a2-c2*a1)/d
    return (x,y)

def line_through_iv(P,Q):
    x1,y1=P; x2,y2=Q
    a=y1-y2; b=x2-x1; c=x1*y2-x2*y1
    n=iv.sqrt(a*a+b*b)
    return (a/n, b/n, c/n)

def build_iv(gaps):
    # gaps: list of 6 intervals summing to 1
    angles=[]; cum=I(0)
    for g in gaps[:5]:
        cum=cum+g; angles.append(cum)
    L=[line_iv(I(0))]
    for a in angles: L.append(line_iv(a))
    V=[]
    for i in range(6):
        P=inter_iv(L[i],L[(i+1)%6])
        if P is None: return None
        V.append(P)
    d0=line_through_iv(V[0],V[3]); d1=line_through_iv(V[1],V[4])
    Pp=inter_iv(d0,d1)
    if Pp is None: return None
    d2=line_through_iv(Pp,V[2])
    return L+[d0,d1,d2]

ZERO={frozenset(t) for t in [(0,1,6),(1,2,7),(2,3,8),(3,4,6),(4,5,7),(5,0,8),(6,7,8)]}
PAIRS=[(i,j) for i,j in combinations(range(9),2)]
TRIPLES=[t for t in combinations(range(9),3) if frozenset(t) not in ZERO]

def det3iv(A,B,C):
    a1,b1,c1=A; a2,b2,c2=B; a3,b3,c3=C
    return (a1*(b2*c3-b3*c2)-b1*(a2*c3-a3*c2)+c1*(a2*b3-a3*b2))

def signs_iv(L):
    out={}
    for t in TRIPLES:
        out[('det',t)]=det3iv(L[t[0]],L[t[1]],L[t[2]])
    for i,j in PAIRS:
        a1,b1,_=L[i]; a2,b2,_=L[j]
        out[('par',(i,j))]=a1*b2-a2*b1
    return out

if __name__=="__main__":
    import json
    import numpy as np
    sys.path.insert(0,r"research/kobon16")
    from cell_engine import build_lines, disc_all, KEYS
    cells=json.load(open(r"research/kobon16/interior32.json"))
    c=next(x for x in cells if x["cc"]==[6,6,6])
    g=c["g"]
    gaps=[I(float(x)) for x in g]
    L=build_iv(gaps)
    s=signs_iv(L)
    # float reference
    th=[0.0]
    for x in g: th.append(th[-1]+2*math.pi*x)
    Lf=build_lines(np.array(th[1:6]))
    df=disc_all(Lf)
    bad=0
    for k in KEYS:
        v=s[k]; f=df[k]
        sv=1 if v.a>0 else (-1 if v.b<0 else 0)
        sf=1 if f>0 else -1
        if sv==0 or sv!=sf: bad+=1; print("MISMATCH",k,v,f)
    print("checked",len(KEYS),"mismatches",bad)
