"""Audit every retained dense-core extremum using separate face and DP engines."""
import json,sys
from pathlib import Path
from math import prod
from four_core_relaxation import core,optimize
from four_core_audit import brute,module

p=Path(__file__).parent
source=Path(sys.argv[1]) if len(sys.argv)>1 else p/'out/runpod-dense-core-20261210.json'
cloud=json.loads(source.read_text())
seen=set();rows=[];cartesian=0
for worker in cloud['results']:
    assert worker['matches'] and worker['summary']['complete']
    n=worker['task']['n'];t=worker['task']['target']
    for rec in worker['worst']:
        key=(t,tuple(map(tuple,rec['word'])))
        if key in seen:continue
        seen.add(key);data=core(n,rec['word'],t)
        bounded,triangles=module.analyze(rec['word'],n)
        assert bounded==(n-1)*(n-2)//2-t and triangles==len(data['faces'])
        margin=optimize(data)['margin'];assert margin==rec['margin']
        choices=[]
        for sectors in data['raw_sectors'].values():
            opts={(0,0,0),(sum(sectors),2,1)}
            for ray in range(6):
                kill=0
                for delta in range(-2,2):kill|=sectors[(ray+delta)%6]
                opts.add((kill,1,0))
            choices.append(len(opts))
        size=prod(choices)
        if size<=200000:
            exact,count=brute(data);assert exact==margin;cartesian+=count
        rows.append(dict(n=n,t=t,margin=margin,cartesian_checked=size<=200000))
    print(json.dumps(dict(shard=worker['task'],checked=len(rows))),flush=True)
result=dict(all_assertions_passed=True,checked=len(rows),cartesian_cases=cartesian,rows=rows)
destination=source.with_suffix('.audit.json') if len(sys.argv)>1 else p/'out/dense-core-independent-audit.json'
destination.write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='rows'}))
