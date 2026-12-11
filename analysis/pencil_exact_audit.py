"""Independent integer-side and rational-order audit of pencil extrema."""
import json
from pathlib import Path
from verify_linked72_certificate import analyze,LINES
P=Path(__file__).parent/'out';data=json.loads((P/'third-triple-pencil-runpod.json').read_text());out=[]
for text in data['records'].splitlines():
    row=json.loads(text);lines=[list(x) for x in LINES];lines[row['removed']]=row['line']
    result=analyze(lines);assert result['T']==row['T']
    multiple=[sorted(x) for x in result['incident'].values() if len(x)>2]
    assert len(multiple)==3 and all(len(x)==3 for x in multiple)
    reached=set(multiple[0])
    for _ in range(3):
        for x in multiple:
            if reached&set(x):reached.update(x)
    assert reached==set().union(*map(set,multiple))
    out.append(dict(T=result['T'],triple_lines=multiple,lines=lines))
doc=dict(all_assertions_passed=True,checked=len(out),records=out)
(P/'third-triple-pencil-exact-audit.json').write_text(json.dumps(doc,indent=2))
print(json.dumps(dict(checked=len(out),maximum=max(r['T'] for r in out))))
