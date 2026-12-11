"""Target the core-reduction branches on exact pseudoline core words."""
import json,sys
from pathlib import Path
from collections import Counter
from word_component import inputs
from tricyclic_accounting import check

p=Path(__file__).parent;rows=[];seen=set();stride=int(sys.argv[1]) if len(sys.argv)>1 else 10
def audit(n,t,word):
    key=(n,tuple(map(tuple,word)))
    if key in seen:return
    seen.add(key)
    try:row=check(*inputs(n,word,t))
    except AssertionError:
        (p/'out/tricyclic-word-failure.json').write_text(json.dumps(dict(n=n,t=t,word=word),indent=2));raise
    rows.append(row)
for record in json.loads((p/'out/ten-core-partial-extrema.json').read_text()):audit(10,6,record['word'])
for i,line in enumerate((p/'out/five-core-8.jsonl').open()):
    if i%stride:continue
    audit(8,5,json.loads(line))
    if len(rows)%10000==0:print(json.dumps(dict(checked=len(rows))),flush=True)
counts=Counter((r['method'],r.get('core_points'),r.get('core_lines'),r.get('spare_cycles')) for r in rows)
result=dict(all_assertions_passed=True,checked=len(rows),stride=stride,methods={str(k):v for k,v in counts.items()},rows=rows)
(p/'out/tricyclic-word-checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='rows'}))
