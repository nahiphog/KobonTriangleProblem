"""Target a K4 and a rank-two star sharing a triple point, plus clean lines."""
import json,random
from collections import Counter
from pathlib import Path
import canon
from component_charge import inspect_components
P=Path(__file__).parent/'out';rng=random.Random(20261223);checked=skipped=unsupported=0;counts=Counter();fixtures={}
def edge(P,Q):
    x,y=P;u,v=Q;return [y-v,u-x,x*v-y*u]
for trial in range(4000):
    lines=[[0,1,0],[1,-1,0],[1,1,0]]
    for sign in (1,-1):
        nonzero=lambda:rng.choice((-1,1))*rng.randrange(1,51)
        O=(nonzero(),0);a=nonzero();b=nonzero();A=(a,a);B=(b,-b)
        lines.extend([edge(O,A),edge(O,B)])
        if sign==1:lines.append(edge(A,B))
        else:
            for x,y in (A,B):
                a,b=rng.randrange(-100,101),rng.randrange(1,101);lines.append([a,b,-a*x-b*y])
    while len(lines)<16:lines.append([rng.randrange(1,10001),rng.randrange(-10000,10001),rng.choice((-1,1))*rng.randrange(100000000,1000000001)])
    if len(set(map(canon.norm,lines)))<16:skipped+=1;continue
    r=canon.stats(lines,want_detail=True)
    if r['p'] or r['t3']!=7 or any(len(x)>3 for x in r['_at'].values()):skipped+=1;continue
    try:row=inspect_components(lines)
    except AssertionError:
        (P/'penta-one-core-geometric-failure.json').write_text(json.dumps(dict(lines=lines),indent=2));raise
    assert len(row['components'])==1 and row['components'][0]['cycle_rank']==5
    detail=row['components'][0]['penta_one_core']
    if detail is None:unsupported+=1;continue
    checked+=1;kind=str((detail['method'],detail.get('spare_cycles'),detail.get('common_points')))
    counts[kind]+=1;fixtures.setdefault(kind,dict(lines=lines,result=row))
    if checked%200==0:print(json.dumps(dict(checked=checked,methods=counts)),flush=True)
result=dict(all_assertions_passed=True,checked=checked,skipped=skipped,unsupported=unsupported,methods=counts,fixtures=fixtures)
(P/'penta-one-core-geometric-checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='fixtures'}))
