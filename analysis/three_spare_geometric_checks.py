"""Exact-coordinate rank-six/seven examples for the three-spare-cycle lemma."""
import json,random
from collections import Counter
from pathlib import Path
import canon
from component_charge import inspect_components
from projective_geometry import cross
from verify_linked72_certificate import analyze
P=Path(__file__).parent/'out';rng=random.Random(20261231);counts=Counter();fixtures={};skipped=unsupported=checked=0
def edge(P,Q):
    x,y=P;u,v=Q;return [y-v,u-x,x*v-y*u]
for beta in (6,7):
    for trial in range(1200):
        lines=[[0,1,0],[1,-1,0],[1,1,0]]
        for repeat in range(2):
            nonzero=lambda:rng.choice((-1,1))*rng.randrange(1,101)
            O=(nonzero(),0);a=nonzero();b=nonzero();A=(a,a);B=(b,-b)
            lines.extend([edge(O,A),edge(O,B),edge(A,B)])
        if beta==7:
            x,y,z=cross(lines[0],lines[5]);a,b=rng.randrange(-100,101),rng.randrange(1,101)
            lines.append([a*z,b*z,-a*x-b*y])
        x=rng.randrange(1000,10000)
        for repeat in range(2):
            a,b=rng.randrange(1,10001),rng.randrange(-10000,10001);lines.append([a,b,-a*x])
        while len(lines)<16:lines.append([rng.randrange(1,10001),rng.randrange(-10000,10001),rng.choice((-1,1))*rng.randrange(100000000,1000000001)])
        if any(not any(l[:2]) for l in lines) or len(set(map(canon.norm,lines)))<16:skipped+=1;continue
        try:r=canon.stats(lines,want_detail=True)
        except AssertionError:
            (P/'three-spare-input-rejection.json').write_text(json.dumps(dict(beta=beta,trial=trial,lines=lines)));raise
        if r['p'] or r['t3']!=beta+2 or any(len(s)>3 for s in r['_at'].values()):skipped+=1;continue
        try:row=inspect_components(lines)
        except AssertionError:
            (P/'three-spare-geometric-failure.json').write_text(json.dumps(dict(beta=beta,lines=lines)));raise
        assert len(row['components'])==1 and row['components'][0]['cycle_rank']==beta
        detail=row['components'][0]['three_spare']
        if detail is None:unsupported+=1;continue
        checked+=1;key=str((beta,detail['core_points'],detail['core_lines'],detail['outside_cycle_cost']))
        counts[key]+=1;fixtures.setdefault(key,dict(lines=lines,result=row))
    print(json.dumps(dict(beta=beta,checked=checked,skipped=skipped,unsupported=unsupported)),flush=True)
for f in fixtures.values():assert analyze(f['lines'])['T']==f['result']['T']
result=dict(all_assertions_passed=True,checked=checked,skipped=skipped,unsupported=unsupported,methods=counts,independent_fixtures=len(fixtures),fixtures=fixtures)
(P/'three-spare-geometric-checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='fixtures'}))
