"""Target a bicyclic core with an attached incidence triangle and tree points."""
import json,random
from pathlib import Path
from collections import Counter
import canon
from component_charge import inspect_components

p=Path(__file__).parent;rng=random.Random(20261216);seeds=[];seen=set()
cloud=json.loads((p/'out/runpod-four-triple-20261210.json').read_text())
for worker in cloud['results']:
    for rec in worker['by'].values():
        if rec['stats']['c']!=7:continue
        lines=[[int(v) for v in line] for line in rec['lines'][:7]]
        key=tuple(map(tuple,lines))
        if key in seen:continue
        seen.add(key);r=canon.stats(lines,want_detail=True)
        group={point for point,ls in r['_at'].items() if len(ls)==3}
        degrees=Counter(point for host,ends in r['shared'] if ends<=group for point in ends)
        if max(degrees.values(),default=0)>=3:seeds.append(lines)
        if len(seeds)>=80:break
    if len(seeds)>=80:break

def through(P,Q):
    x,y,z=P;u,v,w=Q
    return [y*w-z*v,z*u-x*w,x*v-y*u]
def private(P):
    x,y,z=P;a,b=rng.randrange(1,10001),rng.randrange(-10000,10001)
    return [a*z,b*z,-a*x-b*y]

rows=[];skipped=0;fixtures={}
for index,seed in enumerate(seeds):
    for repeat in range(50):
        host=rng.randrange(7);a,b,c=seed[host]
        # Rational points A,B on the selected core line, with a nearby C off it.
        u=rng.randrange(-1000,1001);step=rng.randrange(1,31)
        if b:
            A=(b*u,-a*u-c,b);B=(b*(u+step),-a*(u+step)-c,b)
        else:
            A=(-b*u-c,a*u,a);B=(-b*(u+step)-c,a*(u+step),a)
        C=(A[0]+rng.randrange(-30,31)*A[2],A[1]+rng.randrange(-30,31)*A[2],A[2])
        if a*C[0]+b*C[1]+c*C[2]==0:continue
        lines=[line[:] for line in seed]+[through(A,C),through(B,C),private(A),private(B),private(C)]
        t=7
        for j in range(repeat%3):
            parameter=u+10000*(j+1)
            P=(b*parameter,-a*parameter-c,b) if b else (-c,a*parameter,a)
            lines.extend([private(P),private(P)]);t+=1
        while len(lines)<16:lines.append([rng.randrange(1,10001),rng.randrange(-10000,10001),rng.randrange(-1000000,1000001)])
        if len(set(map(canon.norm,lines)))<16:skipped+=1;continue
        r=canon.stats(lines,want_detail=True)
        if r['p'] or r['t3']!=t or any(len(ls)>3 for ls in r['_at'].values()):skipped+=1;continue
        try:row=inspect_components(lines)
        except AssertionError:
            (p/'out/tricyclic-attachment-failure.json').write_text(json.dumps(dict(lines=lines),indent=2));raise
        if len(row['components'])!=1 or row['components'][0]['cycle_rank']!=3:skipped+=1;continue
        rows.append(row);detail=row['components'][0]['tricyclic']
        typ=str((detail['method'],detail.get('core_points'),detail.get('spare_cycles')))
        fixtures.setdefault(typ,dict(lines=lines,result=row))
    if index%10==0:print(json.dumps(dict(seed=index,checked=len(rows))),flush=True)
counts=Counter(str((r['components'][0]['tricyclic']['method'],r['components'][0]['tricyclic'].get('core_points'),r['components'][0]['tricyclic'].get('spare_cycles'))) for r in rows)
result=dict(all_assertions_passed=True,checked=len(rows),skipped=skipped,seeds=len(seeds),methods=dict(counts),fixtures=fixtures,rows=rows)
(p/'out/tricyclic-attachment-checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k not in ('rows','fixtures')}))
