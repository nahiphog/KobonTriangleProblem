"""Exact audit of proposed four-cycle reductions; not a proof by sampling."""
from itertools import combinations
from tricyclic_accounting import connected

def adjacency(group,connectors):
    adj={p:[] for p in group}
    for host,ends in connectors:
        p,q=tuple(ends);adj[p].append((q,host));adj[q].append((p,host))
    return adj

def core_data(r,group,C,adj,shared):
    at=r['_at'];D=set.union(*(at[p] for p in C));J=set();virtual={}
    if any(not any(q in C for q,h in adj[p]) for p in C):return None
    extras={p for p in group-C if at[p]<=D}
    if extras:
        if len(C)!=4 or len(D)!=7 or len(extras)!=1:return None
        if not any(sum(q in C for q,h in adj[p])==3 for p in C):return None
        if any(q in C for p in extras for q,h in adj[p]):return None
    for edge in shared:
        host,ends=edge
        if not ends&C:continue
        if ends<=C:J.add(edge);continue
        p,=ends&C;v,=ends-C
        if v not in group and next(iter(at[v]-{host})) in D:J.add(edge);continue
        if p in virtual:return None
        for q,h in adj[p]:
            if q not in C:continue
            if h!=host:return None
            block=r['_blocks'][host];i=block.index(p)
            if (block.index(q)-i)*(block.index(v)-i)>=0:return None
        virtual[p]=edge
    base=9*len(C)-len(D)-3*len(J)-4*len(virtual)
    assert base>=0,'finite zero-or-one-virtual-leg premise'
    if extras:assert base>=4,'extra-core-triple finite repair'
    return dict(C=C,D=D,J=J,virtual=virtual,base=base,extra_core_triples=len(extras))

def outside_parts(group,C,adj,legs,external,max_cost):
    if any(len(adj[p])>2 for p in group-C):return None
    unseen=group-C;parts=[];cost=0;negative=0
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
            if len(part)!=3 or attached or value<3:return None
            cost+=1
        else:
            if edges!=len(part)-1 or attached>2:return None
            cost+=bends
            if attached:
                if value+4*attached<0:return None
            elif edges:
                if value<(-1 if bends==2 else 1):return None
            elif value<0:
                if value!=-1 or a!=2:return None
                negative+=1
        parts.append(dict(points=len(part),attached=attached,bends=bends,value=value))
    if cost>max_cost:return None
    return parts,negative,cost

def check(r,group,dirty,connectors,legs,external,tails):
    assert 2*len(group)-len(dirty)+1==4
    adj=adjacency(group,connectors);shared=[edge for edge in r['shared'] if edge[0] in dirty]
    forced=len({s for s,v in tails})+len(tails)
    total=9*len(group)-len(dirty)-3*len(shared)-sum(map(len,external.values()))+forced
    if max(map(len,adj.values()))<=2:
        unseen=set(group);parts=[];critical=False;cycle_cost=negative=0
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
            if edges==len(part):
                if len(part)==4:critical=True;cycle_cost+=3
                elif len(part)==3:assert value>=3;cycle_cost+=1
                else:assert bends==3 and value>=2;cycle_cost+=bends+1
            elif edges:
                assert edges==len(part)-1 and bends<=4
                cycle_cost+=bends
                if bends==4 and len(part)==6:critical=True
                else:assert value>=(-3 if bends>=3 else -1 if bends==2 else 1)
            elif value<0:assert value==-1 and a==2;negative+=1
            parts.append(dict(points=len(part),edges=edges,bends=bends,value=value))
        assert cycle_cost<=4
        if not critical:
            assert 3+sum(p['value'] for p in parts)+negative>=0
            assert forced>=negative+(negative+1)//2 and total>=0
            return dict(method='direct_paths',parts=parts,margin=total)
    stars=[]
    for p in group:
        if len(adj[p])==3:
            C={p}|{q for q,h in adj[p]};D=set.union(*(r['_at'][q] for q in C))
            if len(D)==7 and C not in stars:stars.append(C)
    candidates=[]
    for size in (4,5,6):
        for chosen in combinations(group,size):
            C=set(chosen);D=set.union(*(r['_at'][p] for p in C));beta=2*size-len(D)+1
            if not (2<=beta<=4 and len(D)<=9 and connected(C,r['_at'])):continue
            candidates.append((C,D,beta))
    for C,D,beta in candidates:
        spare=4-beta
        outside=outside_parts(group,C,adj,legs,external,spare)
        if outside is None:continue
        data=core_data(r,group,C,adj,shared)
        if data is None:continue
        parts,negative,cost=outside
        assert forced>=negative+(negative+1)//2
        refund=0;path_count=0
        for p,(host,ends) in data['virtual'].items():
            v,=ends-{p}
            if v in group:path_count+=1
            else:refund+=int(next(iter(r['_at'][v]-{host})) in dirty)
        assert path_count==sum(p['attached'] for p in parts)
        decomposition=data['base']+spare+refund+sum(p['value']+4*p['attached'] for p in parts)+forced
        assert total==decomposition
        if total<0:continue
        return dict(method='one_core',core_points=len(C),core_lines=len(D),spare_cycles=spare,
                    outside_cycle_cost=cost,base=data['base'],extra_core_triples=data['extra_core_triples'],parts=parts,margin=total)
    for C1,C2 in combinations(stars,2):
        common=C1&C2
        if len(common)>1:continue
        U=C1|C2
        outside=outside_parts(group,U,adj,legs,external,0)
        if outside is None:continue
        data=[core_data(r,group,C,adj,shared) for C in (C1,C2)]
        if any(d is None for d in data):continue
        first,second=data
        if first['J']&second['J']:continue
        # Rank-additivity is required, including disconnected selected cores.
        DU=first['D']|second['D'];components=1 if first['D']&second['D'] else 2
        if 2*len(U)-len(DU)+components!=4:continue
        parts,negative,cost=outside
        assert forced>=negative+(negative+1)//2
        virtual_counts={}
        for d in data:
            for edge in d['virtual'].values():virtual_counts[edge]=virtual_counts.get(edge,0)+1
        internal=first['J']|second['J'];refund=0;attachment_credit=0
        for edge in shared:
            host,ends=edge
            if not ends&U:continue
            count=virtual_counts.get(edge,0)
            if ends& (group-U):
                attachment_credit+=4*count;continue
            if edge in internal:refund+=4*count
            else:
                a=0
                if not ends<=group:
                    v,=ends-group;a=int(next(iter(r['_at'][v]-{host})) not in dirty)
                contribution=4*count-3-a
                assert contribution>=0
                refund+=contribution
        assert attachment_credit==4*sum(p['attached'] for p in parts)
        offset=7*len(U)+3-58
        if common:
            p,=common
            assert len(adj[p])==2 and refund>=8
        assert offset+refund>=0
        decomposition=sum(d['base'] for d in data)+offset+refund+sum(p['value'] for p in parts)+attachment_credit+forced
        assert total==decomposition and total>=0
        return dict(method='two_cores',common_points=len(common),offset=offset,refund=refund,
                    parts=parts,margin=total)
    raise AssertionError(('no four-cycle reduction',len(group),len(dirty),total,[len(x) for x in adj.values()]))
