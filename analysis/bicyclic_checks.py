"""Exact tests of both bicyclic proof branches, including attached trees."""
import json
import random
from collections import Counter
from pathlib import Path
import canon
from component_charge import inspect_components,transformed

p=Path(__file__).parent;rng=random.Random(20261214)
cloud=json.loads((p/'out/runpod-four-triple-20261210.json').read_text())
unique={};seeds=[]
for worker in cloud['results']:
    for rec in worker['by'].values():
        if rec['stats']['c']!=7:continue
        lines=[[int(x) for x in line] for line in rec['lines']]
        unique.setdefault(tuple(map(tuple,lines)),lines)
        if rec['stats']['h']>=3 and len(seeds)<40:
            seeds.append(lines[:7])
rows=[]
for lines in unique.values():
    result=inspect_components(lines);assert result is not None
    assert result['components'][0]['cycle_rank']==2
    rows.append(result)
base5=[[0,1,0],[2,-1,0],[2,1,-2],[4,-1,-4],[4,1,-8],
       [6,-2,-1],[5,-1,0],[6,-1,-12],[14,-2,-17]]
triangle=[[0,1,0],[4,-1,0],[1,1,-5],[1,-1,0],[2,-1,-10],[3,-1,1]]
base6=triangle+[[7*a,b,7*c-700*a] for a,b,c in triangle[1:]]
seeds += [base5,base6]
for index,seed in enumerate(seeds):
    before=canon.stats(seed,want_detail=True)
    initial=before['t3'];assert before['c']==len(seed) and 2*initial-len(seed)+1==2
    for target in range(initial,9):
        for repeat in range(8):
            lines=[line[:] for line in seed]
            host=rng.randrange(len(seed));a,b,c=seed[host]
            for j in range(target-initial):
                parameter=100000+10000*j+repeat
                if b:X,Y,Z=b*parameter,-a*parameter-c,b
                else:X,Y,Z=-b*parameter-c,a*parameter,a
                for k in range(2):
                    u,v=rng.randrange(1,10001),rng.randrange(-10000,10001)
                    lines.append([u*Z,v*Z,-u*X-v*Y])
            lines=transformed(lines,rng)
            while len(lines)<16:
                lines.append([rng.randrange(1,10001),rng.randrange(-10000,10001),rng.randrange(-1000000,1000001)])
            row=inspect_components(lines)
            if row is None:continue
            if len(row['components'])!=1 or row['components'][0]['points']!=target:continue
            assert row['components'][0]['cycle_rank']==2
            rows.append(row)
    if index%10==0:print(json.dumps(dict(seed=index,checked=len(rows))),flush=True)
methods=Counter(c['bicyclic']['method'] for row in rows for c in row['components'] if c['bicyclic'])
result=dict(checked=len(rows),cloud_unique=len(unique),all_assertions_passed=True,methods=dict(methods),
            max_component_points=max(c['points'] for row in rows for c in row['components']),rows=rows)
(p/'out/bicyclic-checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='rows'}))
