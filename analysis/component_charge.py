"""Exact local-charge audit for multiple-point incidence components."""
import json
import random
from pathlib import Path
import canon
from eligible_charge import inspect_eligible
from bicyclic_accounting import check as check_bicyclic
from tricyclic_accounting import check as check_tricyclic
from quad_accounting import check as check_quad
from penta_k4_accounting import check as check_penta_k4
from penta_one_core_accounting import check as check_penta_one_core
from three_spare_core_accounting import find as find_three_spare_core


def inspect_components(lines):
    if len(set(map(canon.norm,lines)))!=len(lines):
        return None
    r=canon.stats(lines,want_detail=True)
    if r['p']:
        return None
    at,blocks,owners=r['_at'],r['_blocks'],r['_owner']
    points={p for p,ls in at.items() if len(ls)>2}
    todo=set(points);components=[]
    while todo:
        group={todo.pop()};dirty=set.union(*(at[p] for p in group))
        while True:
            extra={p for p in todo if at[p]&dirty}
            if not extra:
                break
            group|=extra;todo-=extra;dirty|=set.union(*(at[p] for p in extra))
        components.append((group,dirty))
    all_dirty=set.union(*(dirty for group,dirty in components)) if components else set()
    eligible=set(range(r['n']))-all_dirty
    missing=r['_segs']-set(owners)
    rows=[]
    for group,dirty in components:
        shared=[s for s in r['shared'] if s[0] in dirty]
        connectors=[s for s in shared if s[1]<=group]
        external={p:[] for p in group};safe={p:[] for p in group};legs={p:[] for p in group}
        tails=set();partners=set()
        for host,ends in shared:
            if ends<=group:
                continue
            p,=ends&group;v,=ends-group;closing,=at[v]-{host}
            legs[p].append((host,ends))
            thirds=[]
            for tri in owners[host,ends]:
                vertices={r['_pts'][i,j] for i in tri for j in tri if i!=j}
                third,=vertices-ends;thirds.append(third)
                if third in group:
                    connector,=at[p]&at[third]
                    partners.add(connector)
            is_safe=all(len(at[q])==2 for q in thirds)
            if closing not in dirty:
                external[p].append((host,ends));assert is_safe
            if is_safe:
                safe[p].append((host,ends))
                a,b=blocks[host].index(p),blocks[host].index(v)
                beyond=2*b-a
                if 0<=beyond<len(blocks[host]):
                    tail=(host,frozenset((v,blocks[host][beyond])))
                    assert tail in missing
                    assert v not in (blocks[closing][0],blocks[closing][-1])
                    tails.add((tail,v))
        t=len(group);c=len(dirty);s=len(shared);a=sum(map(len,external.values()))
        all_triple=all(len(at[p])==3 for p in group)
        beta=2*t-c+1 if all_triple else None
        if all_triple and beta<=1:
            adjacency={p:[] for p in group}
            for host,ends in connectors:
                p,q=tuple(ends);adjacency[p].append((q,host));adjacency[q].append((p,host))
            assert all(len(edges)<=2 for edges in adjacency.values())
            if beta==0:
                assert all(len({host for q,host in edges})<=1 for edges in adjacency.values())
            unseen=set(group)
            while unseen:
                path={unseen.pop()}
                while True:
                    new={q for p in path for q,host in adjacency[p]}-path
                    if not new:
                        break
                    path|=new;unseen-=new
                edges=sum(len(adjacency[p]) for p in path)//2
                length=len(path)
                local_s=edges+sum(len(legs[p]) for p in path)
                local_a=sum(len(external[p]) for p in path)
                contribution=7*length-3*local_s-local_a
                if edges:
                    assert contribution>=1
                    bends=sum(len({host for q,host in adjacency[p]})==2 for p in path)
                    if edges==length:
                        assert beta==1 and length==3 and contribution>=3
                    else:
                        assert edges==length-1 and bends<=beta
                elif contribution<0:
                    assert length==1 and local_a==2 and contribution==-1
        exceptional=(all_triple and beta==0 and not connectors and s==2*t and a==t and
                     all(len(external[p])==len(safe[p])==1 for p in group))
        extra_eligible=[]
        bicyclic=check_bicyclic(r,group,dirty,connectors,legs,external,tails) if all_triple and beta==2 else None
        tricyclic=check_tricyclic(r,group,dirty,connectors,legs,external,tails) if all_triple and beta==3 else None
        quad=check_quad(r,group,dirty,connectors,legs,external,tails) if all_triple and beta==4 else None
        penta_k4=check_penta_k4(r,group,dirty,connectors,legs,external,tails) if all_triple and beta==5 else None
        penta_one_core=check_penta_one_core(r,group,dirty,connectors,legs,external,tails) if all_triple and beta==5 else None
        three_spare=find_three_spare_core(r,group,dirty,connectors,legs,external,tails) if all_triple and beta>=5 and t<=12 and c>9 and penta_k4 is None and penta_one_core is None else None
        if exceptional:
            candidates=[host for host in partners
                        if sum(host in at[p] for p in group)%2==0
                        and not any(i==host for i,ends in shared)]
            assert candidates
            extra_eligible=[min(candidates)];eligible.update(extra_eligible)
        A=sum(len(at[p])*(len(at[p])-2) for p in group)
        forced=len({s for s,v in tails})+len(tails)
        margin=3*A-c+len(extra_eligible)-a-3*s+forced
        coarse=sum(len(at[p])*(len(at[p])-5) for p in group)>=0
        covered=(t==1 or (all_triple and (t<=6 or c<=9 or beta<=4 or
                    (c==10 and t in (11,12)) or penta_k4 is not None or penta_one_core is not None or three_spare is not None)) or coarse)
        if covered:
            assert margin>=0,(t,c,s,a,margin,lines)
        rows.append(dict(points=t,multiplicities=sorted(len(at[p]) for p in group),dirty=c,cycle_rank=beta,
                         shared=s,connectors=len(connectors),external=a,forced_credit=forced,
                         extra_eligible=extra_eligible,margin=margin,covered=covered,bicyclic=bicyclic,tricyclic=tricyclic,quad=quad,penta_k4=penta_k4,penta_one_core=penta_one_core,three_spare=three_spare))
    charge=inspect_eligible(lines,eligible)
    assert len(charge['odd'])<=sum(row['external'] for row in rows)
    if all(row['covered'] for row in rows):
        assert 3*r['w']>=r['n']
    return dict(n=r['n'],T=r['T'],components=rows,charge=charge)


def transformed(lines,rng):
    while True:
        a,b,c,d=[rng.randrange(-20,21) for _ in range(4)]
        det=a*d-b*c
        if det:
            break
    tx,ty=rng.randrange(-100,101),rng.randrange(-100,101)
    result=[]
    for u,v,w in lines:
        x,y=u*d-v*c,-u*b+v*a
        result.append([x,y,w*det-x*tx-y*ty])
    return result


if __name__=='__main__':
    cores={1:[[1,0,0],[0,1,0],[1,1,0]],
           2:[[0,1,0],[2,-1,0],[6,-1,0],[2,1,-2],[6,1,-6]],
           3:[[0,1,0],[4,-1,0],[1,1,-5],[1,-1,0],[2,-1,-10],[3,-1,1]],
           4:[[0,1,0],[5,-1,0],[3,-2,0],[-1,-1,6],[-3,5,18],[11,-5,14]],
           'quad':[[1,0,0],[0,1,0],[1,1,0],[2,1,0]],
           'five':[[1,0,0],[0,1,0],[1,1,0],[2,1,0],[3,1,0]]}
    profiles=[[4,4],[4,3],[3,3],[2,2,2],[4,2,1],[3,3,1],[4,4,1],
              [4,'quad'],[3,'quad','five'],[2,2,'five'],[1,'quad','five']]
    rng=random.Random(20261212);rows=[];skipped=0
    for profile in profiles:
        for _ in range(100):
            lines=[]
            for typ in profile:
                lines+=transformed(cores[typ],rng)
            while len(lines)<16:
                lines.append([rng.randrange(1,101),rng.randrange(-100,101),rng.randrange(-10000,10001)])
            row=inspect_components(lines)
            if row is None:
                skipped+=1
            else:
                rows.append(row)
    fixture=json.loads((Path(__file__).parent/'out/four-tree-eligible-fixture.json').read_text())
    rows.append(inspect_components(fixture['lines']))
    result=dict(checked=len(rows),skipped=skipped,all_assertions_passed=True,
                max_multiple_points=max(sum(c['points'] for c in row['components']) for row in rows),rows=rows)
    (Path(__file__).parent/'out/component-charge-checks.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k!='rows'}))
