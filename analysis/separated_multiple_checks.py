"""Exact regression checks for separated multiple points of arbitrary order."""
import json
import random
from pathlib import Path
from collections import Counter
import canon
from parity_repair import inspect


def run_masks(k):
    best = -1; valid = 0
    N = 2*k
    for mask in range(1 << N):
        shared = [bool(mask & (1 << i) and mask & (1 << ((i-1)%N))) for i in range(N)]
        if all(shared):
            continue
        starts = [i for i in range(N) if shared[i] and not shared[(i-1)%N]]
        lengths = []
        for i in starts:
            length=1
            while shared[(i+length)%N]:
                length+=1
            lengths.append(length)
        # Geometric premise: one line cannot meet both rays of a supporting line.
        if any(length > k-2 for length in lengths):
            continue
        count=sum(shared); valid+=1; best=max(best,count)
        assert count<=2*k-4
        if k==3 and count==2:
            i,j=[i for i,x in enumerate(shared) if x]
            assert j-i==3
    assert best==2*k-4
    return dict(k=k,admissible_sector_masks=valid,max_shared=best)


def check(lines):
    if len(set(map(canon.norm,lines)))!=len(lines):
        return None
    r=canon.stats(lines,want_detail=True)
    if r['p']:
        return None
    points={p:ls for p,ls in r['_at'].items() if len(ls)>2}
    dirty=set().union(*points.values()) if points else set()
    if sum(map(len,points.values()))!=len(dirty):
        return None
    t2=0; local=[]
    for p,ls in points.items():
        shared=[s for s in r['shared'] if p in s[1]]
        assert len(shared)<=2*len(ls)-4
        t2+=len(ls)==3 and len(shared)==2
        local.append((len(ls),len(shared)))
    base=inspect(lines)
    assert base['missing_dirty']>=t2
    assert base['unchargeable_missing_endpoints']>=t2
    assert 3*r['w']>=r['n']
    if r['n']==16:
        assert r['T']<=72
    return dict(n=r['n'],T=r['T'],local=local,margin=base['sufficient_bound_margin'])


if __name__=='__main__':
    rng=random.Random(20261211)
    rows=[]; rejected=0
    profiles=[[],[3],[4],[5],[6],[7],[8],[3,4],[4,4],[3,3,4],[3,4,5],[4,5,6],[3,3,3,4],[8,8],[5,5,5]]
    for profile in profiles:
        for repeat in range(100):
            lines=[]
            for k in profile:
                x,y=rng.randrange(-30,31),rng.randrange(-30,31)
                for _ in range(k):
                    a,b=rng.randrange(1,101),rng.randrange(-100,101)
                    lines.append([a,b,-a*x-b*y])
            while len(lines)<16:
                lines.append([rng.randrange(1,101),rng.randrange(-100,101),rng.randrange(-500,501)])
            row=check(lines)
            if row is None:
                rejected+=1
            else:
                rows.append(row)
    masks=[run_masks(k) for k in range(3,9)]
    result=dict(checked=len(rows),rejected_nonmatching=rejected,all_assertions_passed=True,masks=masks,
                multiplicities=dict(Counter(k for row in rows for k,s in row['local'])),rows=rows)
    (Path(__file__).parent/'out/separated-multiple-checks.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k!='rows'}))
