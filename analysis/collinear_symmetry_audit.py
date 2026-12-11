"""Normalize the exact 71 fixture into every SAT symmetry convention."""
import itertools as it,json
from functools import cmp_to_key
from pathlib import Path
from determinant_sat import det
from verify_linked72_certificate import analyze
P=Path(__file__).parent/'out';d=json.loads((P/'three71-collinear-certificate.json').read_text());lines=d['lines'];r=analyze(lines)
triples=[ls for ls in r['incident'].values() if len(ls)==3];common,=set.intersection(*triples)
def sign(x):return (x>0)-(x<0)
def delta(a,b):return a[0]*b[1]-a[1]*b[0]
oriented=[]
for i,line in enumerate(lines):
    if i!=common and delta(lines[common],line)<0:line=[-x for x in line]
    oriented.append(line)
groups=[]
for triple in triples:
    a,b=triple-{common}
    if delta(oriented[a],oriented[b])<0:a,b=b,a
    groups.append((a,b))
groups.sort(key=cmp_to_key(lambda a,b:-sign(det(oriented[common],oriented[a[0]],oriented[b[0]]))))
dirty=set().union(*triples);clean=sorted(set(range(16))-dirty,key=cmp_to_key(lambda a,b:-sign(delta(oriented[a],oriented[b]))))
order=[common]+[i for g in groups for i in g]+clean;normalized=[oriented[i] for i in order]+[[0,0,1]]
pins=[dict(labels=key,sign=sign(det(*(normalized[i] for i in key)))) for key in it.combinations(range(17),3)]
sgn={tuple(row['labels']):row['sign'] for row in pins}
assert {k for k,v in sgn.items() if v==0}=={(0,1,2),(0,3,4),(0,5,6)}
assert all(sgn[0,j,16]==1 for j in range(1,16))
assert all(sgn[i,j,16]==1 for i,j in it.combinations(range(7,16),2))
assert all(sgn[i,j,16]==1 for i,j in ((1,2),(3,4),(5,6)))
assert all(sgn[0,i,j]==1 for i,j in ((1,3),(1,5),(3,5)))
assert analyze(normalized[:-1])['T']==71
(P/'collinear71-sat-pins.json').write_text(json.dumps(pins))
(P/'collinear71-symmetry-audit.json').write_text(json.dumps(dict(all_assertions_passed=True,order=order,lines=normalized[:-1]),indent=2))
print(json.dumps(dict(all_assertions_passed=True,triangles=71,all_symmetry_conventions_satisfied=True)))
