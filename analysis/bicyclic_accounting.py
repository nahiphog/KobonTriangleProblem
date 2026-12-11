"""Exact structural audit of the bicyclic component proof."""
def check(r,group,dirty,connectors,legs,external,tails):
    at=r['_at'];shared=[s for s in r['shared'] if s[0] in dirty]
    adj={p:[] for p in group}
    for host,ends in connectors:
        p,q=tuple(ends);adj[p].append((q,host));adj[q].append((p,host))
    assert max(map(len,adj.values()))<=3
    branches=[p for p in group if len(adj[p])==3]
    forced=len({s for s,v in tails})+len(tails)
    if not branches:
        unseen=set(group);bend_total=cycles=negative=0;minimum=100
        while unseen:
            part={unseen.pop()}
            while True:
                extra={q for p in part for q,host in adj[p]}-part
                if not extra:break
                part|=extra;unseen-=extra
            e=sum(len(adj[p]) for p in part)//2
            bends=sum(len({host for q,host in adj[p]})==2 for p in part)
            a=sum(len(external[p]) for p in part)
            s=e+sum(len(legs[p]) for p in part)
            value=7*len(part)-3*s-a;minimum=min(minimum,value)
            if e==len(part):
                assert len(part)==3 and value>=3
                cycles+=1
            elif e:
                assert e==len(part)-1
                bend_total+=bends
                assert bends<=2
                assert value>=(-1 if bends==2 else 1)
            elif value<0:
                assert len(part)==1 and a==2 and value==-1;negative+=1
        assert bend_total+cycles<=2
        assert forced>=negative+(negative+1)//2
        return dict(method='paths',bends=bend_total,cycles=cycles,negative_isolated=negative,
                    min_connector_component=minimum)
    center=branches[0];C={center}|{q for q,host in adj[center]}
    D=set.union(*(at[p] for p in C));assert len(C)==4 and len(D)==7
    assert all(len(at[p]&D)<=1 for p in group-C)
    stubs={p:[] for p in C};J=0;leg_refund=0
    for host,ends in shared:
        if not ends&C:continue
        if ends<=C:
            J+=1;continue
        p,=ends&C;v,=ends-C
        if v in group:
            stubs[p].append(('path',v));continue
        closing,=at[v]-{host}
        if closing in D:
            J+=1
        else:
            stubs[p].append(('leg',v));leg_refund+=int(closing in dirty)
    assert all(len(items)<=1 for items in stubs.values())
    v=sum(map(len,stubs.values()));base=29-3*J-4*v
    assert base>=0,'seven-line core inequality with no opposite external pairs'
    unseen=group-C;contributions=[];negative=0;path_stubs=0
    while unseen:
        part={next(iter(unseen))};unseen-=part
        while True:
            extra={q for p in part for q,host in adj[p] if q not in C}-part
            if not extra:break
            part|=extra;unseen-=extra
        assert all(len(adj[p])<=2 and len({h for q,h in adj[p]})<=1 for p in part)
        attached=sum(q in C for p in part for q,host in adj[p]);assert attached<=1
        e=sum(q in part for p in part for q,host in adj[p])//2
        assert e==len(part)-1
        a=sum(len(external[p]) for p in part)
        value=7*len(part)-3*(e+attached+sum(len(legs[p]) for p in part))-a
        if attached:
            assert value>=-2;contributions.append(value+4);path_stubs+=1
        else:
            contributions.append(value)
            if e:
                assert value>=1
            elif value<0:
                assert value==-1 and a==2;negative+=1
    assert path_stubs==sum(kind=='path' for items in stubs.values() for kind,v in items)
    assert forced>=negative+(negative+1)//2
    total=9*len(group)-len(dirty)-3*len(shared)-sum(map(len,external.values()))+forced
    assert total==base+leg_refund+sum(contributions)+forced
    assert total>=0
    return dict(method='seven_line_core',core_shared=J,virtual_legs=v,core_margin=base,
                attached_paths=path_stubs,negative_isolated=negative)
