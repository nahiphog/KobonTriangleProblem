"""Independent exact checks for the connected-three-triple-point argument."""
import json
from collections import Counter
from pathlib import Path
import canon
from parity_repair import inspect


def check(lines, allow_disconnected=False):
    r = canon.stats(lines, want_detail=True)
    at, blocks, owners = r['_at'], r['_blocks'], r['_owner']
    multi = [p for p in at if len(at[p])>2]
    assert not r['p'] and len(multi)==3 and all(len(at[p])==3 for p in multi)
    dirty = set.union(*(at[p] for p in multi))
    joins = [(p,q,next(iter(at[p]&at[q]))) for i,p in enumerate(multi)
             for q in multi[i+1:] if at[p]&at[q]]
    assert allow_disconnected or len(joins)>=2
    kind = ('separated' if len(joins)==0 else 'pair_isolated' if len(joins)==1 else
            'path' if len(joins)==2 else 'collinear' if len({h for _,_,h in joins})==1 else 'triangle')
    shared, missing = set(r['shared']), r['_segs']-set(owners)
    connectors = [s for s in shared if all(p in multi for p in s[1])]
    local = {p:[s for s in shared if p in s[1]] for p in multi}
    legs = {p:[s for s in local[p] if not all(v in multi for v in s[1])] for p in multi}
    degree = {p:sum(p in ends for _,ends in connectors) for p in multi}
    external, safe, unsafe = {p:[] for p in multi}, {p:[] for p in multi}, []
    tails, tailends, safetails = set(), set(), set()
    for p in multi:
        assert len(legs[p])<=2
        for s in legs[p]:
            host,ends = s
            v, = ends-{p}
            closing, = at[v]-{host}
            third = []
            for tri in owners[s]:
                vs = {r['_pts'][i,j] for i in tri for j in tri if i!=j}
                z, = vs-ends
                third.append(z)
            is_safe = all(len(at[z])==2 for z in third)
            if is_safe:
                safe[p].append(s)
            else:
                unsafe.append((p,s))
            is_external = closing not in dirty
            if is_external:
                external[p].append(s)
                assert is_safe
            a,b = blocks[host].index(p),blocks[host].index(v)
            beyond = b+b-a
            if is_safe and 0<=beyond<len(blocks[host]):
                tail = (host,frozenset((v,blocks[host][beyond])))
                assert tail in missing
                assert v not in (blocks[closing][0],blocks[closing][-1])
                safetails.add((tail,v))
                if is_external:
                    tails.add(tail)
                    tailends.add((tail,v))
        assert len(external[p]) <= (2 if degree[p]==0 else 1 if degree[p]==1 else 0)
        if degree[p]==0 and len(legs[p])==2:
            (h,e),(h2,e2)=legs[p]
            assert h==h2
            v,=e-{p};v2,=e2-{p}
            assert (blocks[h].index(v)-blocks[h].index(p))*(blocks[h].index(v2)-blocks[h].index(p))==-1
    h,a,c = len(connectors),sum(map(len,external.values())),len(dirty)
    base = inspect(lines)
    assert r['sh']<=6
    if r['sh']==6:
        if h==0:
            assert all(len(legs[p])==2 for p in multi)
            assert len(unsafe)%2==0, 'unsafe legs pair when every point has two opposite legs'
            if a>=3:
                assert base['missing_dirty']+base['unchargeable_missing_endpoints']>=a-2
        elif h==1:
            assert a<=3
            if a==3:
                assert base['missing_dirty']+base['unchargeable_missing_endpoints']>=2
        elif h==2:
            assert kind!='path'
            assert a==0 if kind=='collinear' else a<=2
        else:
            assert h==3 and kind=='triangle' and a==0
    exceptional=False
    if kind=='pair_isolated' and r['sh']==6 and h==0 and a==4:
        P,Q,M=joins[0]
        isolated,=set(multi)-{P,Q}
        exceptional=(len(external[isolated])==2 and len(external[P])==len(external[Q])==1
                     and len(safe[P])==len(safe[Q])==1)
    if exceptional:
        assert r['sh']==6 and h==0 and a==4
        P,Q,M=joins[0]
        isolated,=set(multi)-{P,Q}
        assert len(external[isolated])==2 and len(external[P])==len(external[Q])==1
        assert len(safe[P])==len(safe[Q])==1
        assert (M,frozenset((P,Q))) in owners
        assert all(host!=M for host,_ in shared)
        assert P not in (blocks[M][0],blocks[M][-1]) and Q not in (blocks[M][0],blocks[M][-1])
        eligible=(set(range(r['n']))-dirty)|{M}
        imperfect={host for host,_ in missing}
        singles=set()
        for line in eligible-imperfect:
            signs=[]
            for u,v in zip(blocks[line],blocks[line][1:]):
                tri,=owners[line,frozenset((u,v))]
                j,k=[i for i in tri if i!=line]
                x,y,z=r['_pts'][j,k]
                aa,bb,cc=r['_L'][line]
                signs.append(1 if aa*x+bb*y+cc*z>0 else -1)
            if line==M:
                assert all(s!=t for s,t in zip(signs,signs[1:]))
            own=[]
            for v in (blocks[line][0],blocks[line][-1]):
                other,=at[v]-{line}
                if v not in (blocks[other][0],blocks[other][-1]):
                    own.append(v)
                    assert any(host==other and v in ends for host,ends in missing)
            if line==M:
                assert own
            singles.update(own)
        q=len(eligible&imperfect)
        remainder=sum(host not in eligible for host,_ in missing)
        residual=sum(v not in singles for _,ends in missing for v in ends)
        assert remainder>=1 and residual>=1
        assert len(singles)>=r['n']-7-q-base['b']
        assert len(singles)<=2*r['m']-residual
        assert 3*r['m']>=r['n']-7-base['b']+remainder+residual
    else:
        assert base['sufficient_bound_margin']>=0, 'three-triple component charge'
    assert 3*r['w']>=r['n']
    if r['n']==16:
        assert r['T']<=72
    return dict(n=r['n'],T=r['T'],sh=r['sh'],m=r['m'],b=base['b'],a=a,h=h,c=c,type=kind,
                local=[len(local[p]) for p in multi],external=[len(external[p]) for p in multi],
                md=base['missing_dirty'],R=base['unchargeable_missing_endpoints'],
                tails=len(tails),tailEnds=len(tailends),margin=base['sufficient_bound_margin'],
                externalMargin=27-c-a-3*r['sh']+len(tails)+len(tailends),
                connector_extension=exceptional)


def verify(path):
    data=json.loads(Path(path).read_text())
    counts=Counter();unique=set();rows=[]
    for worker in data['results']:
        for rec in worker['by'].values():
            lines=[[int(v) for v in l] for l in rec['lines']]
            row=check(lines,allow_disconnected=True)
            # Node and Fraction sort the global point inventory differently;
            # compare per-point pairs as a multiset rather than by vertex index.
            for key,val in rec['stats'].items():
                if key in ('local','external'):
                    continue
                assert row[key]==val,(key,row,rec['stats'])
            assert sorted(zip(row['local'],row['external']))==sorted(zip(rec['stats']['local'],rec['stats']['external']))
            counts[row['type']]+=1
            unique.add(tuple(sorted(canon.norm(l) for l in lines)))
            rows.append(row)
    result=dict(records=len(rows),unique=len(unique),types=dict(counts),all_assertions_passed=True,
                max_sh=max(r['sh'] for r in rows),min_margin=min(r['margin'] for r in rows),
                connector_extensions_checked=sum(r['connector_extension'] for r in rows))
    print(json.dumps(result))
    return result


if __name__=='__main__':
    import sys
    path=sys.argv[1] if len(sys.argv)>1 else str(Path(__file__).resolve().parent/'out/three-triple-census.json')
    result=verify(path)
    Path(path).with_suffix('.verified.json').write_text(json.dumps(result,indent=2))
