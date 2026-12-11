"""Exact fixtures exercising internal safe-leg SAT predicates."""
import itertools as it,json
from functools import cmp_to_key
from pathlib import Path
from determinant_sat import det
from verify_linked72_certificate import analyze
from safe_tail_audit import check

def normalize(lines,kind):
    r=analyze(lines);triples=[ls for ls in r['incident'].values() if len(ls)==3]
    if kind=='path':
        middle=next(t for t in triples if sum(bool(t&u) for u in triples if u!=t)==2)
        left,right=[t for t in triples if t!=middle]
        h0,=left&middle;h3,=middle&right;h4,=middle-{h0,h3}
        prefix=[h0,*sorted(left-{h0}),h3,h4,*sorted(right-{h3})]
    elif kind=='triangle':
        left,middle,right=triples;h0,=left&middle;h1,=left&right;h2,=middle&right
        prefix=[h0,h1,h2,*sorted(left-{h0,h1}),*sorted(middle-{h0,h2}),*sorted(right-{h1,h2})]
    else:raise ValueError(kind)
    common=prefix[0]
    def sign(x):return (x>0)-(x<0)
    def delta(a,b):return a[0]*b[1]-a[1]*b[0]
    oriented=[[-x for x in l] if i!=common and delta(lines[common],l)<0 else l for i,l in enumerate(lines)]
    dirty=set().union(*triples);clean=sorted(set(range(16))-dirty,key=cmp_to_key(lambda a,b:-sign(delta(oriented[a],oriented[b]))))
    order=prefix+clean
    normalized=[oriented[i] for i in order]+[[0,0,1]]
    anchor=next(key for key in it.combinations(range(16),3) if det(*(normalized[i] for i in key)))
    if det(*(normalized[i] for i in anchor))<0:normalized=[[-x for x in l] for l in normalized[:-1]]+[[0,0,1]]
    pins=[dict(labels=key,sign=sign(det(*(normalized[i] for i in key)))) for key in it.combinations(range(17),3)]
    return normalized[:-1],pins

if __name__=='__main__':
    P=Path(__file__).resolve().parent;cloud=json.loads((P/'out/runpod-three-triple-20261210.json').read_text());rows=[];seen=set()
    for w in cloud['results']:
        for rec in w['by'].values():
            kind=rec['stats']['type']
            if kind not in ('path','triangle'):continue
            if len(rec['lines'])!=16:continue
            lines=[[int(x) for x in l] for l in rec['lines']];stats=check(lines)
            if not stats['internal_safe']:continue
            key=tuple(stats.values())
            if key in seen:continue
            seen.add(key);lines,pins=normalize(lines,kind);r=analyze(lines)
            rows.append(dict(kind=kind,lines=lines,pins=pins,expected=dict(T=r['T'],shared=rec['stats']['sh'],**stats)))
            if len(rows)==5:break
        if len(rows)==5:break
    assert rows
    (P/'out/safe-tail-fixtures.json').write_text(json.dumps(rows));print(json.dumps([r['expected'] for r in rows]))
