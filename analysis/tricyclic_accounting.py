"""Structural charge audit for the proposed three-incidence-cycle reduction."""
from itertools import combinations


def connected(points,at):
    seen={next(iter(points))};lines=set.union(*(at[p] for p in seen))
    while True:
        more={p for p in points-seen if at[p]&lines}
        if not more:return seen==points
        seen|=more;lines|=set.union(*(at[p] for p in more))


def check(r,group,dirty,connectors,legs,external,tails):
    at=r['_at'];shared=[s for s in r['shared'] if s[0] in dirty]
    adj={p:[] for p in group}
    for host,ends in connectors:
        p,q=tuple(ends);adj[p].append((q,host));adj[q].append((p,host))
    assert 2*len(group)-len(dirty)+1==3
    forced=len({s for s,v in tails})+len(tails)
    # First try the direct path accounting; every inequality is checked.
    if max(map(len,adj.values()))<=2:
        unseen=set(group);bad=False;negative=0;total=2;cycle_cost=0
        parts=[]
        while unseen:
            part={unseen.pop()}
            while True:
                more={q for p in part for q,h in adj[p]}-part
                if not more:break
                part|=more;unseen-=more
            edges=sum(len(adj[p]) for p in part)//2
            bends=sum(len({h for q,h in adj[p]})==2 for p in part)
            a=sum(len(external[p]) for p in part)
            value=7*len(part)-3*(edges+sum(len(legs[p]) for p in part))-a
            if edges==len(part) and len(part)>3:bad=True
            if bends==3 and len(part)==5:bad=True
            if edges==len(part):cycle_cost+=1 if len(part)==3 else 3
            elif edges:cycle_cost+=bends
            if not edges and value<0:
                assert value==-1 and a==2;negative+=1
            total+=value
            parts.append(dict(points=len(part),edges=edges,bends=bends,value=value))
        if not bad:
            assert cycle_cost<=3
            for part in parts:
                if part['edges'] and part['edges']<part['points']:
                    assert part['bends']<=3
                    assert part['value']>=(-1 if part['bends']>=2 else 1)
            assert total+negative>=0
            assert forced>=negative+(negative+1)//2
            return dict(method='paths',parts=parts,margin=total+forced)
    # A small core either consumes all cycles, or leaves one cycle outside.
    candidates=[]
    for size in (4,5):
        for chosen in combinations(group,size):
            C=set(chosen);D=set.union(*(at[p] for p in C))
            beta=2*size-len(D)+1
            if beta not in (2,3) or not connected(C,at):continue
            if any(not any(q in C for q,h in adj[p]) for p in C):continue
            if beta==2 and size!=4:continue
            candidates.append((3-beta,C,D))
    for spare,C,D in sorted(candidates,key=lambda x:x[0]):
        # Every accepted reduction must satisfy all its premises, not just its
        # final numerical inequality. A rejected candidate is not a failure.
        if any(len(adj[p])>2 for p in group-C):continue
        stubs={p:[] for p in C};J=0;refund=0
        for host,ends in shared:
            if not ends&C:continue
            if ends<=C:J+=1;continue
            p,=ends&C;v,=ends-C
            if v in group:stubs[p].append(('path',v));continue
            closing,=at[v]-{host}
            if closing in D:J+=1
            else:stubs[p].append(('leg',v));refund+=int(closing in dirty)
        if any(len(items)>1 for items in stubs.values()):continue
        opposite=True
        for p,items in stubs.items():
            if not items:continue
            kind,v=items[0];host,=at[p]&at[v]
            for q,h in adj[p]:
                if q not in C:continue
                if h!=host:opposite=False;break
                block=r['_blocks'][host];i=block.index(p)
                if (block.index(q)-i)*(block.index(v)-i)>=0:opposite=False;break
        if not opposite:continue
        v=sum(map(len,stubs.values()));base=9*len(C)-len(D)-3*J-4*v
        assert base>=0,'audited finite core with no double virtual choices'
        unseen=group-C;parts=[];negative=0;path_stubs=0;bends_total=cycles=0;valid=True
        while unseen:
            part={unseen.pop()}
            while True:
                more={q for p in part for q,h in adj[p] if q not in C}-part
                if not more:break
                part|=more;unseen-=more
            attached=sum(q in C for p in part for q,h in adj[p])
            edges=sum(q in part for p in part for q,h in adj[p])//2
            bends=sum(len({h for q,h in adj[p]})==2 for p in part)
            a=sum(len(external[p]) for p in part)
            value=7*len(part)-3*(edges+attached+sum(len(legs[p]) for p in part))-a
            if edges==len(part):
                if len(part)!=3 or attached or value<3:valid=False;break
                cycles+=1
            else:
                if edges!=len(part)-1 or attached>2:valid=False;break
                bends_total+=bends
                if attached:
                    if value+4*attached<0:valid=False;break
                elif edges:
                    if value<1:valid=False;break
                elif value<0:
                    if value!=-1 or a!=2:valid=False;break
                    negative+=1
            path_stubs+=attached
            parts.append(dict(points=len(part),attached=attached,bends=bends,value=value))
        if not valid or bends_total+cycles>spare:continue
        assert path_stubs==sum(kind=='path' for items in stubs.values() for kind,q in items)
        assert forced>=negative+(negative+1)//2
        total=9*len(group)-len(dirty)-3*len(shared)-sum(map(len,external.values()))+forced
        decomposition=base+spare+refund+sum(p['value']+4*p['attached'] for p in parts)+forced
        assert total==decomposition and total>=0
        return dict(method='core',core_points=len(C),core_lines=len(D),spare_cycles=spare,
                    virtual_legs=v,base=base,parts=parts,margin=total)
    raise AssertionError(('no valid tricyclic reduction',len(group),len(dirty),[len(x) for x in adj.values()]))
