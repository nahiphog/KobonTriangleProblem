"""Exact verifier for the endpoint charge with an enlarged eligible family."""
import canon


def inspect_eligible(lines,eligible):
    r=canon.stats(lines,want_detail=True)
    assert not r['p'] and r['n']%2==0
    eligible=set(eligible);at=r['_at'];blocks=r['_blocks'];owners=r['_owner']
    missing=r['_segs']-set(owners)
    assert not any(host in eligible for host,ends in r['shared'])
    singles=set();odd=[];imperfect=[];multiple_flips=0;observed_defects=[]
    for i in eligible:
        assert (len(blocks[i])-1)%2==0
        assert all(len(at[v])==2 for v in (blocks[i][0],blocks[i][-1]))
        signs=[]
        for p,q in zip(blocks[i],blocks[i][1:]):
            edge=(i,frozenset((p,q)))
            if edge not in owners:
                signs.append(None);continue
            tri,=owners[edge]
            j,k=[j for j in tri if j!=i]
            x,y,z=r['_pts'][j,k]
            a,b,c=r['_L'][i]
            sign=a*x+b*y+c*z
            assert sign
            signs.append(1 if sign>0 else -1)
        for index,(a,b) in enumerate(zip(signs,signs[1:]),1):
            if a is None or b is None:
                continue
            v=blocks[i][index]
            if len(at[v])>2:
                assert a==-b,'eligible multiple vertex must be a flip'
                multiple_flips+=1
            else:
                j,=at[v]-{i}
                defect=any(host==j and v in ends for host,ends in r['shared'])
                assert (a==b)==defect
                if defect:
                    observed_defects.append(dict(line=i,vertex=v))
        if None in signs:
            imperfect.append(i);continue
        defects=sum(a==b for a,b in zip(signs,signs[1:]))
        if defects%2:
            odd.append(i)
        own=[]
        for v in (blocks[i][0],blocks[i][-1]):
            j,=at[v]-{i}
            if v not in (blocks[j][0],blocks[j][-1]):
                own.append(v)
                assert any(host==j and v in ends for host,ends in missing)
        assert own or defects%2
        singles.update(own)
    outside=sum(host not in eligible for host,ends in missing)
    R=sum(v not in singles for host,ends in missing for v in ends)
    rhs=len(eligible)-len(odd)+outside+R
    assert len(singles)>=len(eligible)-len(imperfect)-len(odd)
    assert 3*r['m']>=rhs
    return dict(eligible=sorted(eligible),odd=odd,imperfect=imperfect,
                outside_missing=outside,unchargeable_endpoints=R,
                multiple_flips_checked=multiple_flips,observed_simple_defects=observed_defects,
                rhs=rhs,lhs=3*r['m'])
