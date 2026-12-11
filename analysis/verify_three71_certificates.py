"""Verify the three published 71-triangle certificates using exact arithmetic.

Run: python analysis/verify_three71_certificates.py
Only Python's standard library and the two local exact verifiers are used.
"""
import itertools as it,json
from pathlib import Path
from verify_linked72_certificate import analyze
from canon import stats

def verify(path):
    doc=json.loads(path.read_text());lines=doc['lines']
    assert len(lines)==16 and all(len(l)==3 and all(type(x) is int for x in l) for l in lines)
    r=analyze(lines);independent=stats(lines,want_detail=True)
    assert r['T']==independent['T']==71
    assert independent['p']==0 and independent['t3']==3
    for name in ('n','T','S','m','sh'):assert doc['statistics'][name]==r[name]
    groups={p:ls for p,ls in r['incident'].items() if len(ls)>2}
    assert len(groups)==3 and all(len(s)==3 for s in groups.values())
    expected=[dict(point=list(p),lines=[i+1 for i in sorted(ls)]) for p,ls in sorted(groups.items())]
    assert doc['triple_points']==expected
    sets=list(groups.values());links=sum(bool(a&b) for a,b in it.combinations(sets,2));assert links>=2
    kind='collinear' if set.intersection(*sets) else 'triangle' if links==3 else 'path'
    assert kind==doc['kind']
    faces={tuple(i+1 for i in sorted(face)) for face in r['faces']}
    assert faces==set(map(tuple,doc['triangles'])) and len(doc['triangles'])==71
    assert set(r['faces'])==set(independent['tri'])
    return dict(kind=kind,triangles=71,triple_points=3,verified=True)

if __name__=='__main__':
    root=Path(__file__).parent/'out'
    for kind in ('collinear','path','triangle'):
        print(json.dumps(verify(root/f'three71-{kind}-certificate.json')))
