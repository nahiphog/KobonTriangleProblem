"""Bounded exact chart probe for limitations of the sufficient certificate."""
from pathlib import Path
import json,random,time,argparse
from safe_tail_bound import certificate
from verify_linked72_certificate import primitive,analyze
from line_cell_simplify import cross
P=Path(__file__).resolve().parent/'out';rng=random.Random(2026121022)
parser=argparse.ArgumentParser();parser.add_argument('--connected-only',action='store_true');args=parser.parse_args()
names=['four-tree-eligible-fixture.json','pair-isolated-connector-fixture.json','component-eligible-defect-fixture.json']
if args.connected_only:names=['four-tree-eligible-fixture.json']
seeds=[(name,json.loads((P/name).read_text())['lines']) for name in names]
start=time.monotonic();checked=skipped=0;best=None;witness=None
for trial in range(10000):
    if time.monotonic()-start>180:break
    name,lines=seeds[trial%len(seeds)];w=[rng.randrange(-100,101),rng.randrange(-100,101),rng.randrange(-10000,10001)]
    if not any(w):continue
    k=next(i for i,x in enumerate(w) if x);u=[0]*3;v=[0]*3;u[(k+1)%3]=1;v[(k+2)%3]=1
    columns=[cross(v,w),cross(w,u),cross(u,v)]
    new=[list(primitive(tuple(sum(a*b for a,b in zip(l,c)) for c in columns))) for l in lines]
    result=certificate(new)
    if not result['supported']:skipped+=1;continue
    checked+=1
    if best is None or result['structural_margin']<best['result']['structural_margin']:
        best=dict(origin=name,infinity=w,lines=new,result=result)
    if result['structural_margin']<0:
        assert analyze(new)['T']==result['exact_triangles'];witness=best;break
out=dict(checked=checked,skipped=skipped,seconds=time.monotonic()-start,best=best,witness=witness,
         qualification='Bounded chart sampling, not an exhaustive search. A negative margin obstructs only this sufficient criterion.')
(P/('safe-tail-chart-connected-probe.json' if args.connected_only else 'safe-tail-chart-probe.json')).write_text(json.dumps(out,indent=2))
print(json.dumps(dict(checked=checked,skipped=skipped,seconds=out['seconds'],minimum=best['result']['structural_margin'] if best else None,obstruction_found=witness is not None)))
