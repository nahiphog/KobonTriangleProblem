"""Independently trace faces for every retained four-cycle branch fixture."""
import json
from pathlib import Path
from four_core_relaxation import core
from four_core_audit import module
from word_component import inputs
from quad_accounting import check

p=Path(__file__).parent
d=json.loads((p/'out/quad-random-word-checks.json').read_text());rows=[]
for name,f in d['fixtures'].items():
    n,t,word=f['n'],f['t'],f['word'];data=core(n,word,t)
    bounded,triangles=module.analyze(word,n)
    assert bounded==(n-1)*(n-2)//2-t and triangles==len(data['faces'])
    result=check(*inputs(n,word,t));assert result==f['result']
    rows.append(dict(branch=name,n=n,t=t,bounded=bounded,triangles=triangles,margin=result['margin']))
result=dict(all_assertions_passed=True,checked=len(rows),rows=rows)
(p/'out/quad-fixture-independent-audit.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result))
