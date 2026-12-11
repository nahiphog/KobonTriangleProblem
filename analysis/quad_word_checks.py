"""Check proposed four-cycle charge reductions on saved exploratory words."""
import json,sys
from pathlib import Path
from collections import Counter
from word_component import inputs
from tricyclic_accounting import connected
from quad_accounting import check

p=Path(__file__).parent;rows=[];skipped=0;fixtures={};random_mode=len(sys.argv)>1
sources=([(n,(n+3)//2,f'quad-random-{n}.jsonl') for n in (11,13,15)] if random_mode else
         [(9,6,'six-core-nine-prefix.jsonl'),(11,7,'seven-core-eleven-prefix.jsonl'),(13,8,'eight-core-thirteen-prefix.jsonl')])
for n,t,name in sources:
    for i,line in enumerate((p/'out'/name).open()):
        word=json.loads(line);data=inputs(n,word,t)
        if not connected(data[1],data[0]['_at']):skipped+=1;continue
        try:row=check(*data)
        except AssertionError:
            (p/'out/quad-word-failure.json').write_text(json.dumps(dict(n=n,t=t,word=word),indent=2));raise
        rows.append(dict(n=n,t=t,**row))
        typ=str((row['method'],row.get('core_points'),row.get('spare_cycles'),row.get('common_points')))
        fixtures.setdefault(typ,dict(n=n,t=t,word=word,result=row))
        if len(rows)%10000==0:print(json.dumps(dict(checked=len(rows))),flush=True)
counts=Counter(str((r['method'],r.get('core_points'),r.get('spare_cycles'),r.get('common_points'))) for r in rows)
result=dict(all_assertions_passed=True,checked=len(rows),skipped=skipped,exhaustive=False,methods=dict(counts),fixtures=fixtures,rows=rows)
(p/('out/quad-random-word-checks.json' if random_mode else 'out/quad-word-checks.json')).write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k not in ('rows','fixtures')}))
