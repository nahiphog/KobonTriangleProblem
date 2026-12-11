"""Exact audit of endpoint slack identity and extreme-host sign predicates."""
import json,itertools as it
from pathlib import Path
import canon
from parity_repair import inspect

def det(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))

def check(lines):
    r=canon.stats(lines,want_detail=True);a=inspect(lines)
    assert 'skipped' not in a
    n,c,m,b,md,R,q,C=[a[k] for k in ('n','c','m','b','missing_dirty','unchargeable_missing_endpoints','q0','single_count')]
    parts=[m-md-q,C-(n-c-q-b),2*m-R-C]
    assert min(parts)>=0 and sum(parts)==a['counting_slack']
    at,blocks=r['_at'],r['_blocks'];dirty={i for p in at if len(at[p])>2 for i in at[p]}
    tested=extreme=0;tailhosts=set()
    for host,ends in r['shared']:
        multiple=[p for p in ends if len(at[p])>2];simple=[p for p in ends if len(at[p])==2]
        if len(multiple)!=1 or len(simple)!=1:continue
        p,v=multiple[0],simple[0];closing,=at[v]-{host}
        if closing in dirty:continue
        ref=next(i for i in at[p] if i!=host)
        def side(k):return det(lines[host],lines[k],lines[closing])*det(lines[host],lines[k],(0,0,1))
        reference=side(ref);assert reference
        predicate=all(side(k)*reference>0 for k in range(len(lines)) if k not in (host,closing))
        actual=v in (blocks[host][0],blocks[host][-1])
        assert predicate==actual
        tested+=1;extreme+=actual
        if not actual:tailhosts.add(host)
    tails=tested-extreme
    assert 3*m>=n-c-tested+tails+len(tailhosts)
    assert 3*m>=n-c-tested+tails+(tails+1)//2
    if n==16 and r['T']==72 and r['t3']==3 and r['sh']==3:
        assert c==7 and m==2 and b==3 and md==R==0 and q==2 and C==4
        assert tested==extreme==3
    return dict(T=r['T'],slacks=parts,external_legs=tested,extreme_legs=extreme)

if __name__=='__main__':
    P=Path(__file__).resolve().parent
    seeds=json.loads((P/'out/plateau-search-runpod.json').read_text())['results']
    rows=[check(r['lines']) for r in seeds]
    result=dict(arrangements=len(rows),external_legs=sum(r['external_legs'] for r in rows),
                extreme_legs=sum(r['extreme_legs'] for r in rows),all_passed=True,
                qualification='Predicate and slack audit; no 72-triangle three-linked fixture is known.',rows=rows)
    (P/'out/three-shared-equality-audit.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k!='rows'}))
