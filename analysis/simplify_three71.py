"""Find small coefficients inside exact sign cells and certify all three types."""
import itertools as it,json
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
from verify_linked72_certificate import analyze,primitive,LINES
from canon import stats
P=Path(__file__).parent/'out'

def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def sign(x):return (x>0)-(x<0)
def pivot_simplify(lines,index):
    old=lines[index];fixed=[l for i,l in enumerate(lines) if i!=index]
    zeros=[]
    for i,j in it.combinations(range(15),2):
        point=cross(fixed[i],fixed[j])
        if sum(a*b for a,b in zip(old,point))==0:zeros.append((i,j,primitive(point)))
    if len({p for i,j,p in zeros})!=1:return old
    i,j,_=zeros[0];A,B=fixed[i],fixed[j]
    for x,y in it.combinations(range(3),2):
        den=A[x]*B[y]-A[y]*B[x]
        if den:
            alpha=F(old[x]*B[y]-old[y]*B[x],den);beta=F(A[x]*old[y]-A[y]*old[x],den);break
    assert alpha;value=beta/alpha;roots=set()
    for a,b in it.combinations(fixed,2):
        point=cross(a,b);u=sum(x*y for x,y in zip(A,point));v=sum(x*y for x,y in zip(B,point))
        if v:roots.add(F(-u,v))
    for a,b,c in fixed:
        u=A[0]*b-A[1]*a;v=B[0]*b-B[1]*a
        if v:roots.add(F(-u,v))
    if value in roots:return old
    low=max((r for r in roots if r<value),default=None);high=min((r for r in roots if r>value),default=None)
    for q in range(1,100001):
        lo=(low*q).__floor__()+1 if low is not None else -10**20
        hi=(high*q).__ceil__()-1 if high is not None else 10**20
        if lo<=hi:
            p=min(hi,max(lo,round(value*q)))
            return list(primitive(tuple(q*a+p*b for a,b in zip(A,B))))
    return old
def simplify(lines,index):
    A,B,C=lines[index]
    if A==0:return lines[index]
    if A<0:A,B,C=-A,-B,-C
    fixed=[l for i,l in enumerate(lines) if i!=index];constraints=[]
    for a,b in it.combinations(fixed,2):
        x,y,z=cross(a,b);s=sign(A*x+B*y+C*z)
        if not s:return pivot_simplify(lines,index)
        constraints.append((s*y,s*z,s*x))
    for a,b,c in fixed:
        s=sign(A*b-B*a);assert s;constraints.append((-s*a,0,s*b))
    bound=int(max(abs(F(B,A)),abs(F(C,A))))+10
    poly=[(F(-bound),F(-bound)),(F(bound),F(-bound)),(F(bound),F(bound)),(F(-bound),F(bound))]
    for a,b,c in constraints:
        new=[]
        for u,v in zip(poly,poly[1:]+poly[:1]):
            x=a*u[0]+b*u[1]+c;y=a*v[0]+b*v[1]+c
            if x>=0:new.append(u)
            if (x<0<y) or (y<0<x):
                ratio=x/(x-y);new.append((u[0]+ratio*(v[0]-u[0]),u[1]+ratio*(v[1]-u[1])))
        poly=list(dict.fromkeys(new));assert len(poly)>=3
    x=sum(p[0] for p in poly)/len(poly);y=sum(p[1] for p in poly)/len(poly)
    assert all(a*x+b*y+c>0 for a,b,c in constraints)
    for scale in range(1,100001):
        u,v=round(x*scale),round(y*scale)
        if all(a*u+b*v+c*scale>0 for a,b,c in constraints):return list(primitive((scale,u,v)))
    scale=lcm(x.denominator,y.denominator);return list(primitive((scale,int(scale*x),int(scale*y))))

data=json.loads((P/'three-triple-line-moves-audit.json').read_text())
path=[list(l) for l in LINES];path[0]=[12,1047,4591]
triangle=next(r['lines'] for r in data['records'] if r['T']==71 and r['type']=='triangle')
collinear=json.loads((P/'collinear-greedy-runpod.json').read_text())['lines']
certificates=[]
for kind,initial in [('path',path),('triangle',triangle),('collinear',collinear)]:
    lines=[list(l) for l in initial];before=analyze(lines);assert before['T']==71
    for i in range(16):
        if max(map(abs,lines[i]))>10000:lines[i]=simplify(lines,i)
    r=analyze(lines);independent=stats(lines);assert r['T']==independent['T']==71
    multiple={p:ls for p,ls in r['incident'].items() if len(ls)>2}
    assert len(multiple)==3 and all(len(ls)==3 for ls in multiple.values())
    groups=list(multiple.values());links=sum(bool(a&b) for a,b in it.combinations(groups,2))
    observed='collinear' if set.intersection(*groups) else 'triangle' if links==3 else 'path';assert observed==kind and links>=2
    cert=dict(kind=kind,line_equation='a*x+b*y+c=0',line_labels='1-based',lines=lines,
              statistics={k:r[k] for k in ('n','T','S','m','sh')},
              triple_points=[dict(point=list(p),lines=[i+1 for i in sorted(ls)]) for p,ls in sorted(multiple.items())],
              triangles=[[i+1 for i in face] for face in r['faces']],
              verification='Exact integer side predicates, rational vertex orders, and independent canon.py agree.')
    (P/f'three71-{kind}-certificate.json').write_text(json.dumps(cert,indent=2));certificates.append(cert)
    print(json.dumps(dict(kind=kind,T=r['T'],largest_coefficient=max(abs(x) for l in lines for x in l),lines=lines)),flush=True)
(P/'three71-certificates.json').write_text(json.dumps(certificates,indent=2))
