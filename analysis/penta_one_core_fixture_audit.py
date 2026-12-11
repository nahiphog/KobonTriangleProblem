"""Independent planar-face and integer-coordinate checks of retained branches."""
import json
from pathlib import Path
from four_core_relaxation import core
from four_core_audit import module
from word_component import inputs
from penta_one_core_accounting import check
from verify_linked72_certificate import analyze
P=Path(__file__).parent/'out';rows=[]
data=json.loads((P/'penta-one-core-checks.json').read_text())
for name,f in data['fixtures'].items():
    n,t,word=f['n'],f['t'],f['word'];d=core(n,word,t);bounded,triangles=module.analyze(word,n)
    assert bounded==(n-1)*(n-2)//2-t and triangles==len(d['faces'])
    result=check(*inputs(n,word,t));assert result is not None and result['margin']>=0
    rows.append(dict(source='wiring',branch=name,n=n,t=t,triangles=triangles,margin=result['margin']))
data=json.loads((P/'penta-one-core-geometric-checks.json').read_text())
for name,f in data['fixtures'].items():
    r=analyze(f['lines']);assert r['T']==f['result']['T']
    rows.append(dict(source='coordinates',branch=name,n=r['n'],triangles=r['T']))
result=dict(all_assertions_passed=True,checked=len(rows),rows=rows)
(P/'penta-one-core-fixture-independent-audit.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result))
