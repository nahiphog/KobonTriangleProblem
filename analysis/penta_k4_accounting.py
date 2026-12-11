"""Exact audit for five-cycle components containing an internally supported K4."""
from itertools import combinations
from tricyclic_accounting import connected
from quad_accounting import adjacency,core_data,outside_parts

def check(r,group,dirty,connectors,legs,external,tails):
    assert 2*len(group)-len(dirty)+1==5
    adj=adjacency(group,connectors);shared=[edge for edge in r['shared'] if edge[0] in dirty]
    forced=len({s for s,v in tails})+len(tails)
    total=9*len(group)-len(dirty)-3*len(shared)-sum(map(len,external.values()))+forced
    k4=[]
    for chosen in combinations(group,4):
        C=set(chosen);D=set.union(*(r['_at'][p] for p in C))
        if len(D)==6 and all(any(q in C for q,h in adj[p]) for p in C):k4.append(C)
    if not k4:return None
    stars=[]
    for p in group:
        if len(adj[p])>=3:
            for neighbors in combinations([q for q,h in adj[p]],3):
                C={p}|set(neighbors);D=set.union(*(r['_at'][q] for q in C))
                if len(D)==7 and C not in stars:stars.append(C)
    candidates=[]
    for size in (4,5,6):
        for chosen in combinations(group,size):
            C=set(chosen);D=set.union(*(r['_at'][p] for p in C));beta=2*size-len(D)+1
            if not ((beta in (4,5) or (size==4 and len(D)==6)) and len(D)<=9 and connected(C,r['_at'])):continue
            candidates.append((C,D,beta))
    for C,D,beta in candidates:
        spare=5-beta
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
    for C1,C2 in ((a,b) for a in k4 for b in stars):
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
        if 2*len(U)-len(DU)+components!=5:continue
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
        offset=7*len(U)+4-sum(9*len(d['C'])-len(d['D']) for d in data)
        if common:
            p,=common
            assert len(adj[p])==2 and refund>=8
        assert offset+refund>=0
        decomposition=sum(d['base'] for d in data)+offset+refund+sum(p['value'] for p in parts)+attachment_credit+forced
        assert total==decomposition and total>=0
        return dict(method='two_cores',common_points=len(common),offset=offset,refund=refund,
                    parts=parts,margin=total)
    raise AssertionError(('no five-cycle K4 reduction',len(group),len(dirty),total,[len(x) for x in adj.values()]))
