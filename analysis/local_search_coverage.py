"""Independent combinatorial coverage counts for the one-line local searches.

Uses Python integers/Fractions and a dual-incidence map. Does not share the C++
candidate-generation or triangle-counting implementation.
"""
import itertools as it,json
from collections import defaultdict
from fractions import Fraction
from math import gcd
from pathlib import Path
from verify_linked72_certificate import LINES

def primitive(v):
    g=0
    for x in v:g=gcd(g,abs(x))
    assert g
    v=tuple(x//g for x in v)
    if next(x for x in v if x)<0:v=tuple(-x for x in v)
    return v
def cross(a,b):return primitive((a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def delta(a,b):return a[0]*b[1]-a[1]*b[0]
def points(lines):
    result=defaultdict(set)
    for i,j in it.combinations(range(len(lines)),2):result[cross(lines[i],lines[j])].update((i,j))
    return dict(result)
def connected(groups):
    reached=set(groups[0])
    for _ in range(len(groups)):
        for group in groups:
            if reached&group:reached|=group
    return reached==set().union(*groups)
def dual_vertices(constraints):
    vertices=defaultdict(set)
    for i,j in it.combinations(range(len(constraints)),2):
        line=cross(constraints[i],constraints[j])
        vertices[line].update((i,j))
    return vertices
def census(seed):
    original=[ls for ls in points(seed).values() if len(ls)==3];assert len(original)==3
    rows=[]
    for removed in range(16):
        required=sum(removed in group for group in original)
        base=[tuple(l) for i,l in enumerate(seed) if i!=removed];vertices=points(base)
        old=[ls for ls in vertices.values() if len(ls)==3]
        row=dict(removed=removed,required=required)
        if required==0:
            constraints=list(vertices)+[primitive((-b,a,0)) for a,b,c in base]
            assert len(set(constraints))==len(constraints)
            centers=dual_vertices(constraints);count=number=0
            for center,incidence in centers.items():
                if center[1]==0:continue
                finite=sum(constraints[p][2]!=0 for p in incidence);assert finite>=1
                count+=2*(finite+1);number+=1
            row.update(representatives=count,dual_vertices=number)
        elif required==1:
            count=pencils=0
            for point,ls in vertices.items():
                if len(ls)!=2 or not connected(old+[ls|{15}]):continue
                i,j=sorted(ls);A,B=base[i],base[j];roots=set()
                for q in vertices:
                    denominator=dot(B,q)
                    if denominator:roots.add(Fraction(-dot(A,q),denominator))
                for line in base:
                    denominator=delta(B,line)
                    if denominator:roots.add(Fraction(-delta(A,line),denominator))
                count+=len(roots)+1;pencils+=1
            row.update(representatives=count,pencils=pencils)
        else:
            constraints=list(vertices);centers=dual_vertices(constraints);count=0
            for line,incidence in centers.items():
                if any(delta(line,L)==0 for L in base):continue
                if len(incidence)!=required:continue
                new=[vertices[constraints[p]] for p in incidence]
                if any(len(x)!=2 for x in new):continue
                if not connected(old+[x|{15} for x in new]):continue
                count+=1
            row.update(representatives=count)
        rows.append(row)
    return dict(generic_representatives=sum(r['representatives'] for r in rows if r['required']==0),
                generic_dual_vertices=sum(r.get('dual_vertices',0) for r in rows),
                multiple_representatives=sum(r['representatives'] for r in rows if r['required']>0),
                pencils=sum(r.get('pencils',0) for r in rows),rows=rows)

if __name__=='__main__':
    P=Path(__file__).parent/'out';path=[list(l) for l in LINES];path[0]=[12,1047,4591]
    d=json.loads((P/'three-triple-line-moves-audit.json').read_text())
    triangle=next(r['lines'] for r in d['records'] if r['T']==71 and r['type']=='triangle')
    results={}
    for kind,seed,expected in [('path',path,(244566,44100,25067,225)),('triangle',triangle,(271680,48990,21750,162))]:
        result=census(seed)
        actual=tuple(result[k] for k in ('generic_representatives','generic_dual_vertices','multiple_representatives','pencils'))
        assert actual==expected,(kind,actual,expected)
        results[kind]=result;print(json.dumps(dict(kind=kind,counts=actual)),flush=True)
    (P/'local-search-independent-coverage.json').write_text(json.dumps(dict(all_assertions_passed=True,results=results),indent=2))
