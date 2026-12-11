"""Audit a cycle-space proof of the outside bend budget for any spare rank."""
import itertools as it,json,random
from collections import Counter
from pathlib import Path
from word_component import inputs
from quad_accounting import adjacency

def rank(edges):
    vertices={v for e in edges for v in e};parent={v:v for v in vertices}
    def root(v):
        while parent[v]!=v:parent[v]=parent[parent[v]];v=parent[v]
        return v
    for a,b in edges:
        a,b=root(a),root(b)
        if a!=b:parent[a]=b
    components=len({root(v) for v in vertices})
    return len(edges)-len(vertices)+components,components

def star_edges(points,at):return {frozenset((('p',p),('l',l))) for p in points for l in at[p]}

def audit(r,group,C,connectors):
    at=r['_at'];adj=adjacency(group,connectors)
    if not C or C==group:return None
    core=star_edges(C,at);core_rank,cc=rank(core)
    if cc!=1 or any(sum(q not in C for q,h in adj[p])>1 for p in C):return None
    if any(len(adj[p])>2 for p in group-C):return None
    total_rank,_=rank(star_edges(group,at));unseen=group-C;union=set(core);cost=0;rows=[]
    while unseen:
        part={unseen.pop()}
        while True:
            more={q for p in part for q,h in adj[p] if q not in C}-part
            if not more:break
            part|=more;unseen-=more
        physical={edge for edge in connectors if edge[1]&part};bends=[]
        internal=sum(ends<=part for h,ends in physical)
        attached=sum(bool(ends&C) for h,ends in physical)
        for p in part:
            if len(adj[p])!=2 or adj[p][0][1]==adj[p][1][1]:continue
            q,s=[v for v,h in adj[p]];common=at[q]&at[s];assert len(common)==1
            host,=common;multiple=[v for v in r['_blocks'][host] if v in group]
            assert abs(multiple.index(q)-multiple.index(s))==1
            physical.add((host,frozenset((q,s))));bends.append(p)
        vertices=set.union(*(set(ends) for h,ends in physical)) if physical else set(part)
        # Every line's physical edge class is a forest (consecutive vertices).
        for h in {h for h,ends in physical}:
            es={frozenset((('p',p),('p',q))) for host,ends in physical if host==h for p,q in [tuple(ends)]}
            assert rank(es)[0]==0
        augmented={frozenset((('p',p),('l',h))) for h,ends in physical for p in ends}
        ar,_=rank(augmented)
        if internal==len(part):
            assert not attached
            expected=1 if len(part)==3 else 3 if len(part)==4 else 1+len(bends)
            if len(part)==4:assert len(bends)==4
        else:
            assert internal==len(part)-1 and attached<=2
            expected=len(bends)
        assert ar>=expected
        intersection=union&augmented;assert rank(intersection)[0]==0
        before=rank(union)[0];union|=augmented
        assert rank(union)[0]>=before+ar
        cost+=expected;rows.append(dict(points=len(part),bends=len(bends),attachments=attached,cycles=expected,augmented_rank=ar))
    assert core_rank+cost<=rank(union)[0]<=total_rank
    return dict(core_points=len(C),spare_rank=total_rank-core_rank,cost=cost,parts=rows)

if __name__=='__main__':
    P=Path(__file__).parent/'out';rng=random.Random(7341);count=Counter();fixtures={};checked=words=0
    sources=[(10,7,'five-cycle-random-10.jsonl'),(12,8,'penta-random-12.jsonl'),(14,9,'penta-random-14.jsonl'),(16,10,'penta-random-16.jsonl')]
    for n,t,name in sources:
        for i,line in enumerate((P/name).open()):
            if i==5000:break
            word=json.loads(line);r,group,dirty,connectors,*_=inputs(n,word,t);words+=1
            points=sorted(group)
            for j in range(8):
                C=set(rng.sample(points,rng.randrange(1,len(points))))
                try:result=audit(r,group,C,connectors)
                except AssertionError:
                    (P/'outside-bend-budget-failure.json').write_text(json.dumps(dict(n=n,t=t,word=word,core=sorted(C))));raise
                if result is None:continue
                checked+=1;key=str((result['spare_rank'],result['cost']));count[key]+=1
                fixtures.setdefault(key,dict(n=n,t=t,word=word,core=sorted(C),result=result))
        print(json.dumps(dict(source=name,words=words,checked=checked)),flush=True)
    (P/'outside-bend-budget-checks.json').write_text(json.dumps(dict(all_assertions_passed=True,words=words,checked=checked,histogram=count,fixtures=fixtures),indent=2))
