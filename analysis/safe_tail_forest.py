"""Exact safe-tail pairing forest and supporting-line cover bound."""
from collections import defaultdict,Counter
from functools import lru_cache
from pathlib import Path
import json,canon

def check(lines):
    r=canon.stats(lines,want_detail=True);at=r['_at'];points=[p for p in at if len(at[p])>2]
    assert all(len(at[p])==3 for p in points)
    t=len(points);dirty={h for p in points for h in at[p]};masks={h:sum(1<<i for i,p in enumerate(points) if h in at[p]) for h in dirty}
    full=(1<<t)-1
    @lru_cache(None)
    def cover(mask):
        if mask==full:return 0
        bit=(full^mask)&-(full^mask)
        return 1+min(cover(mask|x) for x in masks.values() if x&bit)
    tau=cover(0);tailowners=defaultdict(list);safe_at=defaultdict(list)
    for host,ends in r['shared']:
        multi=[p for p in ends if len(at[p])>2];simple=[p for p in ends if len(at[p])==2]
        if len(multi)!=1 or len(simple)!=1:continue
        p,v=multi[0],simple[0]
        thirds=[]
        for tri in r['_owner'][host,ends]:
            vertices={r['_pts'][a,b] for a in tri for b in tri if a!=b};q,=vertices-ends;thirds.append(q)
        if any(len(at[q])>2 for q in thirds):continue
        block=r['_blocks'][host];i,j=block.index(p),block.index(v);safe_at[p].append((host,j-i))
        k=2*j-i
        if 0<=k<len(block):
            tail=host,frozenset((v,block[k]));assert tail not in r['_owner'];tailowners[tail].append((p,v))
    for entries in safe_at.values():
        assert len(entries)<=2
        if len(entries)==2:assert entries[0][0]==entries[1][0] and entries[0][1]*entries[1][1]==-1
    parent={p:p for p in points};paired=0
    def root(p):
        while parent[p]!=p:p=parent[p]
        return p
    for tail,owners in tailowners.items():
        assert len(owners)<=2
        if len(owners)==2:
            p,q=[x[0] for x in owners];assert root(p)!=root(q);parent[root(p)]=root(q);paired+=1
    K=sum(map(len,tailowners.values()));md=sum(h in dirty for h,ends in r['_segs']-set(r['_owner']))
    assert paired==K-len(tailowners) and paired<=t-tau
    assert md>=K-t+tau
    return dict(t=t,cover=tau,safe_tails=K,pairings=paired,dirty_unused=md)

if __name__=='__main__':
    P=Path(__file__).resolve().parent/'out';arrangements=[]
    def visit(x):
        if isinstance(x,dict):
            if isinstance(x.get('lines'),list) and x['lines'] and all(isinstance(l,list) and len(l)==3 for l in x['lines']):
                arrangements.append([[int(v) for v in l] for l in x['lines']])
            for k,v in x.items():
                if k!='lines':visit(v)
        elif isinstance(x,list):
            for v in x:visit(v)
    for name in ['runpod-three-triple-20261210.json','plateau-search-runpod.json','penta-one-core-geometric-checks.json','penta-k4-geometric-checks.json','quad-geometric-checks.json','three-spare-geometric-checks.json']:
        visit(json.loads((P/name).read_text()))
    rows=[check(x) for x in arrangements]
    result=dict(all_passed=True,arrangements=len(rows),triple_count_histogram=dict(Counter(r['t'] for r in rows)),
                safe_tails=sum(r['safe_tails'] for r in rows),pairings=sum(r['pairings'] for r in rows))
    (P/'safe-tail-forest-audit.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
