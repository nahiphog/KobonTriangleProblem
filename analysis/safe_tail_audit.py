"""Check distinct safe-leg endpoints and all safe continuation credits."""
import json
from pathlib import Path
import canon
from parity_repair import inspect

def check(lines):
    r=canon.stats(lines,want_detail=True);base=inspect(lines)
    at,owner,blocks=r['_at'],r['_owner'],r['_blocks']
    dirty={h for p in at if len(at[p])>2 for h in at[p]}
    endpoints=set();tails=set();tailends=set();hosts=set();external=0;safe=0
    for host,ends in r['shared']:
        multi=[p for p in ends if len(at[p])>2];simple=[p for p in ends if len(at[p])==2]
        if len(multi)!=1 or len(simple)!=1:continue
        p,v=multi[0],simple[0];closing,=at[v]-{host}
        external+=closing not in dirty
        thirds=[]
        for tri in owner[host,ends]:
            vertices={r['_pts'][a,b] for a in tri for b in tri if a!=b}
            third,=vertices-ends;thirds.append(third)
        if any(len(at[q])>2 for q in thirds):continue
        assert v not in endpoints;endpoints.add(v);safe+=1
        i,j=blocks[host].index(p),blocks[host].index(v);k=2*j-i
        if 0<=k<len(blocks[host]):
            seg=host,frozenset((v,blocks[host][k]));assert seg not in owner
            tails.add(seg);tailends.add((seg,v));hosts.add(host)
            assert v not in (blocks[closing][0],blocks[closing][-1])
    K=len(tailends);H=len(hosts)
    triples=[ls for ls in at.values() if len(ls)>2]
    if len(triples)==3 and all(len(ls)==3 for ls in triples):
        pairing_bound=2 if set.intersection(*triples) else 1
        assert len(tails)>=K-pairing_bound
        assert 3*r['m']>=r['n']-len(dirty)-external+2*K-pairing_bound
    assert base['unchargeable_missing_endpoints']>=K
    assert base['missing_dirty']>=len(tails)>=max(H,(K+1)//2)
    assert 3*r['m']>=r['n']-len(dirty)-external+K+H
    assert 3*r['m']>=r['n']-len(dirty)-external+K+(K+1)//2
    return dict(safe=safe,external=external,K=K,H=H,internal_safe=safe-external)

if __name__=='__main__':
    P=Path(__file__).resolve().parent
    cloud=json.loads((P/'out/runpod-three-triple-20261210.json').read_text())
    lines=[[[int(x) for x in l] for l in r['lines']] for w in cloud['results'] for r in w['by'].values()]
    lines += [r['lines'] for r in json.loads((P/'out/plateau-search-runpod.json').read_text())['results']]
    rows=[check(x) for x in lines]
    result=dict(arrangements=len(rows),safe_legs=sum(r['safe'] for r in rows),
                internal_safe_legs=sum(r['internal_safe'] for r in rows),safe_tail_incidences=sum(r['K'] for r in rows),all_passed=True)
    (P/'out/safe-tail-audit.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
