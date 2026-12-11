"""Regression and independent retained-fixture checks for finite-core extension."""
import json
from pathlib import Path
from collections import Counter
from word_component import inputs
from three_spare_core_accounting import find
from four_core_relaxation import core
from four_core_audit import module
P=Path(__file__).parent/'out';counts=Counter();fixtures={};checked=words=0
sources=[(11,8),(13,9),(15,10),(12,9),(14,10),(16,11)]
for n,t in sources:
    path=P/f'three-spare-random-{n}-{t}.jsonl'
    for i,line in enumerate(path.open()):
        if i==2000:break
        word=json.loads(line);args=inputs(n,word,t);words+=1
        try:result=find(*args)
        except AssertionError:
            (P/'three-spare-core-failure.json').write_text(json.dumps(dict(n=n,t=t,word=word)));raise
        if result is None:continue
        checked+=1;key=str((2*t-n+1,result['core_points'],result['core_lines'],result['extra_core_triples'],result['outside_cycle_cost']))
        counts[key]+=1;fixtures.setdefault(key,dict(n=n,t=t,word=word,result=result))
    print(json.dumps(dict(n=n,t=t,words=words,checked=checked)),flush=True)
for f in fixtures.values():
    d=core(f['n'],f['word'],f['t']);bounded,triangles=module.analyze(f['word'],f['n'])
    assert bounded==(f['n']-1)*(f['n']-2)//2-f['t'] and triangles==len(d['faces'])
result=dict(all_assertions_passed=True,exhaustive=False,words=words,checked=checked,methods=counts,independent_fixtures=len(fixtures),fixtures=fixtures)
(P/'three-spare-core-checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='fixtures'}))
