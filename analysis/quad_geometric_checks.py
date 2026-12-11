"""Target two bicyclic incidence cores sharing a triple point."""
import json,random
from pathlib import Path
from collections import Counter
import canon
from component_charge import inspect_components

p=Path(__file__).parent;rng=random.Random(20261217);rows=[];skipped=0;fixtures={}
def edge(P,Q):
    x,y=P;u,v=Q;return [y-v,u-x,x*v-y*u]
for trial in range(3000):
    lines=[[0,1,0],[1,-1,0],[1,1,0]]
    for sign in (1,-1):
        x=sign*rng.randrange(11,51);a=sign*rng.randrange(1,11);b=sign*rng.randrange(1,11)
        O=(x,0);A=(a,a);B=(b,-b)
        lines.extend([edge(O,A),edge(O,B)])
        for P in (A,B):
            u,v=rng.randrange(-100,101),rng.randrange(1,101)
            lines.append([u,v,-u*P[0]-v*P[1]])
    while len(lines)<16:lines.append([rng.randrange(1,10001),rng.randrange(-10000,10001),rng.randrange(-100000,100001)])
    if len(set(map(canon.norm,lines)))<16:skipped+=1;continue
    r=canon.stats(lines,want_detail=True)
    if r['p'] or r['t3']!=7 or any(len(ls)>3 for ls in r['_at'].values()):skipped+=1;continue
    try:row=inspect_components(lines)
    except AssertionError:
        (p/'out/quad-geometric-failure.json').write_text(json.dumps(dict(lines=lines),indent=2));raise
    if len(row['components'])!=1 or row['components'][0]['cycle_rank']!=4:skipped+=1;continue
    rows.append(row);detail=row['components'][0]['quad'];typ=str((detail['method'],detail.get('spare_cycles'),detail.get('common_points')))
    fixtures.setdefault(typ,dict(lines=lines,result=row))
    if len(rows)%200==0:print(json.dumps(dict(checked=len(rows),methods=list(fixtures))),flush=True)
counts=Counter(str((r['components'][0]['quad']['method'],r['components'][0]['quad'].get('spare_cycles'),r['components'][0]['quad'].get('common_points'))) for r in rows)
result=dict(all_assertions_passed=True,checked=len(rows),skipped=skipped,methods=dict(counts),fixtures=fixtures,rows=rows)
(p/'out/quad-geometric-checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k not in ('rows','fixtures')}))
