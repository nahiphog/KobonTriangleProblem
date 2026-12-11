"""Independent planar-face and Cartesian-choice audit of five-triple cores."""
import json
from pathlib import Path
from four_core_relaxation import core,optimize
from four_core_audit import brute,module

p=Path(__file__).parent
rows=[];combinations=0
def audit(n,word,expected=None):
    global combinations
    data=core(n,word,5)
    bounded,triangles=module.analyze(word,n)
    assert bounded==(n-1)*(n-2)//2-5 and triangles==len(data['faces'])
    exact,cases=brute(data);dp=optimize(data)['margin']
    assert exact==dp
    if expected is not None:assert exact==expected
    combinations+=cases
    return dict(n=n,margin=exact)

for n in (7,8):
    for i,line in enumerate((p/f'out/five-core-{n}.jsonl').open()):
        if n==8 and i%680:continue
        rows.append(audit(n,json.loads(line)))
    print(json.dumps(dict(n=n,checked=len(rows))),flush=True)
cloud=json.loads((p/'out/runpod-five-core-20261210.json').read_text())
seen=set()
for worker in cloud['results']:
    for record in worker['worst']:
        key=tuple(map(tuple,record['word']))
        if key in seen:continue
        seen.add(key);rows.append(audit(9,record['word'],record['margin']))
result=dict(all_assertions_passed=True,checked=len(rows),runpod_unique_worst_words=len(seen),
            cartesian_cases=combinations,rows=rows)
(p/'out/five-core-independent-audit.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='rows'}))
