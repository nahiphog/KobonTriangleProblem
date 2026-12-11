"""Exercise the three-cycle reduction on exact point-graph arrangements."""
import json,random
from itertools import combinations
from pathlib import Path
from collections import Counter
import canon
from component_charge import inspect_components

p=Path(__file__).parent;rng=random.Random(20261215);rows=[];skipped=0
def attempt(lines,t):
    global skipped
    while len(lines)<16:
        lines.append([rng.randrange(1,10001),rng.randrange(-10000,10001),rng.randrange(-1000000,1000001)])
    if len(set(map(canon.norm,lines)))!=len(lines):skipped+=1;return
    r=canon.stats(lines,want_detail=True)
    if r['p'] or r['t3']!=t or any(len(a)>3 for a in r['_at'].values()):skipped+=1;return
    try:row=inspect_components(lines)
    except AssertionError:
        (p/'out/tricyclic-reduction-failure.json').write_text(json.dumps(dict(lines=lines,t=t),indent=2))
        raise
    if len(row['components'])!=1 or row['components'][0]['cycle_rank']!=3:skipped+=1;return
    rows.append(row)

cloud=json.loads((p/'out/runpod-four-triple-20261210.json').read_text());unique={}
for worker in cloud['results']:
    for rec in worker['by'].values():
        if rec['stats']['c']==6:
            lines=[[int(x) for x in line] for line in rec['lines']]
            unique.setdefault(tuple(map(tuple,lines)),lines)
for lines in unique.values():attempt(lines,4)
print(json.dumps(dict(cloud_checked=len(rows))),flush=True)

for t in range(5,10):
    pairs=list(combinations(range(t),2));accepted=0
    for trial in range(10000):
        edges=rng.sample(pairs,t+2);degree=Counter(v for edge in edges for v in edge)
        if max(degree.values())>3 or len(degree)<t:continue
        seen={0}
        while True:
            more={v for e in edges if set(e)&seen for v in e}-seen
            if not more:break
            seen|=more
        if len(seen)!=t:continue
        points=[(rng.randrange(-100,101),rng.randrange(-100,101)) for _ in range(t)]
        if len(set(points))!=t:continue
        lines=[]
        for i,j in edges:
            x,y=points[i];u,v=points[j]
            lines.append([y-v,u-x,x*v-y*u])
        for i,(x,y) in enumerate(points):
            for _ in range(3-degree[i]):
                a,b=rng.randrange(1,10001),rng.randrange(-10000,10001)
                lines.append([a,b,-a*x-b*y])
        attempt(lines,t);accepted+=1
        if accepted>=300:break
    print(json.dumps(dict(t=t,accepted=accepted,checked=len(rows))),flush=True)

methods=Counter(c['tricyclic']['method'] for row in rows for c in row['components'])
result=dict(all_assertions_passed=True,checked=len(rows),skipped=skipped,methods=dict(methods),
            max_points=max(c['points'] for row in rows for c in row['components']),rows=rows)
(p/'out/tricyclic-checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='rows'}))
