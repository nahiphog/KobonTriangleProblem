"""Targeted exact checks for tree and unicyclic component charges."""
import json
import random
from pathlib import Path
from component_charge import inspect_components,transformed

p=Path(__file__).parent; rng=random.Random(20261213)
cloud=json.loads((p/'out/runpod-four-triple-20261210.json').read_text())
unique={};cycle_seed=None
for worker in cloud['results']:
    for rec in worker['by'].values():
        if rec['stats']['c']>=8:
            lines=[[int(x) for x in line] for line in rec['lines']]
            unique.setdefault(tuple(map(tuple,lines)),lines)
            if cycle_seed is None and rec['stats']['type']=='cycle':
                cycle_seed=lines[:8]
rows=[]
for i,lines in enumerate(unique.values(),1):
    row=inspect_components(lines);assert row is not None
    assert len(row['components'])==1 and row['components'][0]['cycle_rank'] in (0,1)
    rows.append(row)
    if i%1000==0:
        print(json.dumps(dict(cloud_checked=i)),flush=True)
for mode in ('tree','triangle','cycle'):
    for target in range(5,9 if mode!='tree' else 8):
        for _ in range(50):
            if mode=='tree':
                lines=[[0,1,0]]; initial=0
            elif mode=='triangle':
                lines=[[0,1,0],[4,-1,0],[1,1,-5],[1,-1,0],[2,-1,-10],[3,-1,1]];initial=3
            else:
                lines=[line[:] for line in cycle_seed];initial=4
            # Choose points on the first supporting line, avoiding its old vertices.
            a,b,c=lines[0]
            for j in range(target-initial):
                if b:
                    parameter=1000+100*j
                    X,Y,Z=b*parameter,-a*parameter-c,b
                else:
                    parameter=1000+100*j
                    X,Y,Z=-b*parameter-c,a*parameter,a
                for k in range(2):
                    u,v=rng.randrange(1,1001),rng.randrange(-1000,1001)
                    lines.append([u*Z,v*Z,-u*X-v*Y])
            lines=transformed(lines,rng)
            while len(lines)<16:
                lines.append([rng.randrange(1,1001),rng.randrange(-1000,1001),rng.randrange(-100000,100001)])
            row=inspect_components(lines)
            if row is None:
                continue
            # Accidental extra incidences are retained only if in the intended class.
            if len(row['components'])!=1 or row['components'][0]['points']!=target:
                continue
            assert row['components'][0]['cycle_rank']==(0 if mode=='tree' else 1)
            rows.append(row)
result=dict(checked=len(rows),cloud_unique=len(unique),all_assertions_passed=True,
            max_component_points=max(c['points'] for row in rows for c in row['components']),rows=rows)
(p/'out/incidence-forest-checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='rows'}))
