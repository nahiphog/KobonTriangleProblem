"""Structural regression audit, not an exhaustive proof of the reduction."""
import json,sys
from pathlib import Path
from collections import Counter
from word_component import inputs
from penta_one_core_accounting import check
P=Path(__file__).parent/'out';checked=skipped=0;counts=Counter();fixtures={}
sources=([(8,6,'penta-eight-six-complete.jsonl')] if '--dense' in sys.argv else
         [(10,7,'five-cycle-random-10.jsonl')]+[(n,(n+4)//2,f'penta-random-{n}.jsonl') for n in (12,14,16)])
for n,t,name in sources:
    if not (P/name).exists():continue
    for line in (P/name).open():
        word=json.loads(line)
        try:row=check(*inputs(n,word,t))
        except AssertionError:
            (P/'penta-one-core-failure.json').write_text(json.dumps(dict(n=n,t=t,word=word),indent=2));raise
        if row is None:skipped+=1;continue
        checked+=1
        kind=str((row['method'],row['extra_core_triples'],row['outside_cycle_cost'],
                  max((p['bends'] for p in row['parts']),default=0),
                  min((p['value']+4*p['attached'] for p in row['parts']),default=0)))
        counts[kind]+=1;fixtures.setdefault(kind,dict(n=n,t=t,word=word,result=row))
    print(json.dumps(dict(source=name,checked=checked,skipped=skipped)),flush=True)
result=dict(all_assertions_passed=True,checked=checked,outside_stated_hypotheses=skipped,
            methods=counts,fixtures=fixtures,exhaustive=False)
(P/('penta-one-core-dense-checks.json' if '--dense' in sys.argv else 'penta-one-core-checks.json')).write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='fixtures'}))
