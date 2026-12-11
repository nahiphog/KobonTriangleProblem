"""Independent Fraction verification of four-triple exact-search records."""
import json
import sys
from pathlib import Path
from collections import Counter
import canon
from parity_repair import inspect
from eligible_charge import inspect_eligible


def check(lines):
    r = canon.stats(lines, want_detail=True)
    at, blocks, owners = r['_at'], r['_blocks'], r['_owner']
    multi = [p for p in at if len(at[p]) > 2]
    assert not r['p'] and len(multi) == 4 and all(len(at[p]) == 3 for p in multi)
    dirty = set.union(*(at[p] for p in multi))
    shared, missing = set(r['shared']), r['_segs'] - set(owners)
    connectors = [s for s in shared if all(p in multi for p in s[1])]
    external, safe, degrees, local = [], [], [], []
    tails, safe_tails = set(), set()
    for p in multi:
        incident = [s for s in shared if p in s[1]]
        legs = [s for s in incident if not all(q in multi for q in s[1])]
        degree = sum(p in ends for _, ends in connectors)
        ext_count = safe_count = 0
        for host, ends in legs:
            v, = ends - {p}
            closing, = at[v] - {host}
            thirds = []
            for tri in owners[host, ends]:
                vertices = {r['_pts'][i,j] for i in tri for j in tri if i != j}
                third, = vertices - ends
                thirds.append(third)
            is_safe = all(len(at[q]) == 2 for q in thirds)
            is_external = closing not in dirty
            assert not is_external or is_safe
            safe_count += is_safe
            ext_count += is_external
            a, b = blocks[host].index(p), blocks[host].index(v)
            beyond = 2*b-a
            if is_safe and 0 <= beyond < len(blocks[host]):
                tail = host, frozenset((v, blocks[host][beyond]))
                assert tail in missing
                assert v not in (blocks[closing][0], blocks[closing][-1])
                safe_tails.add((tail,v))
                if is_external:
                    tails.add((tail,v))
        assert ext_count <= (2 if degree == 0 else 1 if degree == 1 else 0)
        if degree == 0 and len(legs) == 2:
            (host,e), (host2,e2) = legs
            assert host == host2
            v, = e-{p}; v2, = e2-{p}
            assert (blocks[host].index(v)-blocks[host].index(p))*(blocks[host].index(v2)-blocks[host].index(p)) == -1
        assert len(legs) <= (3 if degree == 3 else 2)
        external.append(ext_count); safe.append(safe_count)
        degrees.append(degree); local.append(len(incident))
    base = inspect(lines)
    a, c, h = sum(external), len(dirty), len(connectors)
    result = dict(n=r['n'],T=r['T'],s=r['sh'],m=r['m'],b=base['b'],a=a,c=c,h=h,
                  md=base['missing_dirty'],R=base['unchargeable_missing_endpoints'],
                  local=local,hd=degrees,external=external,safe=safe,
                  tails=len({s for s,v in tails}),tailEnds=len(tails),
                  safeTails=len({s for s,v in safe_tails}),safeEnds=len(safe_tails))
    assert base['b'] <= a
    result['margin'] = 36-c-base['b']-3*r['sh']+result['md']+result['R']
    result['externalMargin'] = 36-c-a-3*r['sh']+result['tails']+result['tailEnds']
    result['safeMargin'] = 36-c-a-3*r['sh']+result['safeTails']+result['safeEnds']
    if c==9:
        assert r['sh']<=8
        assert h<=3
        if h==3:
            assert r['sh']<=7
        if h==0 and r['sh']==8 and a==4 and external==[1]*4 and safe==[1]*4:
            pair_lines=set()
            for p in multi:
                for tri in r['tri']:
                    vertices={r['_pts'][i,j] for i in tri for j in tri if i!=j}
                    if p in vertices and len(vertices & set(multi))==2:
                        q,=(vertices & set(multi))-{p}
                        host,=at[p]&at[q]
                        pair_lines.add(host)
            candidates=[host for host in pair_lines if sum(host in at[p] for p in multi) in (2,4)
                        and not any(i==host for i,ends in shared)]
            assert candidates,'exceptional eligible connector exists'
            inspect_eligible(lines,(set(range(r['n']))-dirty)|{candidates[0]})
    return result


if __name__ == '__main__':
    source = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'out/four-triple-census.json'
    data = json.loads(source.read_text())
    checked = {}; records=0; types=Counter(); witness=None
    for worker in data['results']:
        for record in worker['by'].values():
            lines = [[int(x) for x in l] for l in record['lines']]
            key = tuple(tuple(l) for l in lines)
            if key not in checked:
                checked[key] = check(lines)
            actual = checked[key]
            for field,value in actual.items():
                if isinstance(value,list):
                    continue  # multiple-point ordering differs between engines
                assert value == record['stats'][field], (field,value,record['stats'][field])
            assert sorted(zip(actual['local'],actual['hd'],actual['external'],actual['safe'])) == sorted(zip(*(record['stats'][k] for k in ('local','hd','external','safe'))))
            records += 1; types[record['stats']['type']] += 1
            if actual['s'] > 8 and (witness is None or actual['n'] < witness['stats']['n']):
                witness = dict(lines=lines,stats=actual,incidenceType=record['stats']['type'])
    summary = dict(records=records,distinct=len(checked),types=dict(types),all_assertions_passed=True,
                   max_shared=max(x['s'] for x in checked.values()),
                   min_safe_margin=min(x['safeMargin'] for x in checked.values()))
    source.with_suffix('.verified.json').write_text(json.dumps(summary,indent=2))
    if witness:
        (source.parent/'four-triple-nine-shared-obstruction.json').write_text(json.dumps(witness,indent=2))
    print(json.dumps(summary))
