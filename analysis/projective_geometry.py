"""Independent projective triangular faces from circular vertex orders.

No line-side test is used. Each line's oriented points are sorted around its
two-dimensional vector plane; a face has three consecutive circular arcs.
"""
import itertools as it
from functools import cmp_to_key
from verify_linked72_certificate import primitive

def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

def faces(lines):
    n=len(lines);points={};adj=[]
    for i,j in it.combinations(range(n),2):points[i,j]=points[j,i]=primitive(cross(lines[i],lines[j]))
    for i,L in enumerate(lines):
        omit=next(k for k,x in enumerate(L) if x);axes=[k for k in range(3) if k!=omit]
        oriented=[(p,s) for p in {points[i,j] for j in range(n) if i!=j} for s in (-1,1)]
        def xy(v):p,s=v;return (s*p[axes[0]],s*p[axes[1]])
        def compare(u,v):
            a,b=xy(u);c,d=xy(v);h=int(b<0 or (b==0 and a<0));k=int(d<0 or (d==0 and c<0))
            if h!=k:return h-k
            determinant=a*d-b*c;assert determinant or u==v
            return -(determinant>0)+(determinant<0)
        oriented.sort(key=cmp_to_key(compare))
        adj.append({frozenset((a,b)) for a,b in zip(oriented,oriented[1:]+oriented[:1])})
    result=[]
    for i,j,k in it.combinations(range(n),3):
        a,b,c=points[i,j],points[i,k],points[j,k]
        if len({a,b,c})<3:continue
        for sb,sc in it.product((-1,1),repeat=2):
            A,B,C=(a,1),(b,sb),(c,sc)
            if frozenset((A,B)) in adj[i] and frozenset((A,C)) in adj[j] and frozenset((B,C)) in adj[k]:
                result.append(dict(lines=(i,j,k),vertices=(a,b,c),orientations=(1,sb,sc)))
    return result

def transform(lines,infinity):
    k=next(i for i,x in enumerate(infinity) if x);u=[0,0,0];v=[0,0,0];u[(k+1)%3]=1;v[(k+2)%3]=1
    columns=[cross(v,infinity),cross(infinity,u),cross(u,v)]
    return [list(primitive(tuple(sum(a*b for a,b in zip(l,c)) for c in columns))) for l in lines]

if __name__=='__main__':
    import json
    from pathlib import Path
    P=Path(__file__).parent/'out'
    for kind in ('path','triangle','collinear'):
        lines=json.loads((P/f'three71-{kind}-certificate.json').read_text())['lines'];f=faces(lines);assert len(f)==73
        print(json.dumps(dict(kind=kind,projective_faces=len(f))))
