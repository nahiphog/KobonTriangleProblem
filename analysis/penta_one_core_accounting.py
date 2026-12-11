"""Five-cycle charge certificate with a rank-two star and degree-two exterior."""
from quad_accounting import adjacency,core_data
from outside_bend_budget import audit

def check(r,group,dirty,connectors,legs,external,tails):
    assert 2*len(group)-len(dirty)+1==5
    adj=adjacency(group,connectors);shared=[e for e in r['shared'] if e[0] in dirty]
    forced=len({s for s,v in tails})+len(tails)
    total=9*len(group)-len(dirty)-3*len(shared)-sum(map(len,external.values()))+forced
    for center in group:
        if len(adj[center])!=3:continue
        C={center}|{q for q,h in adj[center]};D=set.union(*(r['_at'][p] for p in C))
        if len(C)!=4 or len(D)!=7:continue
        if any(len(adj[p])>2 for p in group-C):continue
        data=core_data(r,group,C,adj,shared)
        if data is None:continue
        budget=audit(r,group,C,connectors);assert budget is not None and budget['spare_rank']==3
        unseen=group-C;parts=[];isolated=0
        while unseen:
            part={unseen.pop()}
            while True:
                more={q for p in part for q,h in adj[p] if q not in C}-part
                if not more:break
                part|=more;unseen-=more
            edges=sum(q in part for p in part for q,h in adj[p])//2
            attached=sum(q in C for p in part for q,h in adj[p])
            bends=sum(len({h for q,h in adj[p]})==2 for p in part)
            a=sum(len(external[p]) for p in part)
            value=7*len(part)-3*(edges+attached+sum(len(legs[p]) for p in part))-a
            if edges==len(part):
                if len(part)==4:
                    D4=set.union(*(r['_at'][p] for p in part));assert len(D4)==6
                    finite=core_data(r,group,part,adj,shared)
                    assert finite is not None and not finite['virtual'] and a==0
                    assert value==finite['base']-2 and value>=-2
                else:assert len(part)==3 and value>=3
            elif not edges and not attached and value<0:
                assert value==-1 and a==2;isolated+=1
            else:
                bound=-(3-attached) if bends==3 else -1 if bends==2 and attached==0 else 0
                assert value+4*attached>=bound
            parts.append(dict(points=len(part),attached=attached,bends=bends,value=value))
        assert sum(p['value']+4*p['attached'] for p in parts)+isolated>=-3
        assert forced>=isolated+(isolated+1)//2
        refund=0;attachments=0
        for p,(host,ends) in data['virtual'].items():
            v,=ends-{p}
            if v in group:attachments+=1
            else:refund+=int(next(iter(r['_at'][v]-{host})) in dirty)
        assert attachments==sum(p['attached'] for p in parts)
        decomposition=data['base']+3+refund+sum(p['value']+4*p['attached'] for p in parts)+forced
        assert total==decomposition and total>=0
        return dict(method='rank_two_core_three_spare',core=sorted(C),parts=parts,base=data['base'],
                    extra_core_triples=data['extra_core_triples'],outside_cycle_cost=budget['cost'],margin=total)
    return None
