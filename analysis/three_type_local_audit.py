"""Verify retained path/triangle searches and prepare a collinear seed."""
import json
from pathlib import Path
from verify_linked72_certificate import analyze,LINES
P=Path(__file__).parent/'out';data=json.loads((P/'three-type-local-searches.json').read_text())
path=[list(x) for x in LINES];path[0]=[12,1047,4591]
earlier=json.loads((P/'three-triple-line-moves-audit.json').read_text())
triangle=next(r['lines'] for r in earlier['records'] if r['T']==71 and r['type']=='triangle')
rows=[];collinear=None
for source,result in data.items():
    base=path if source=='path-types' else triangle
    for text in result['records'].splitlines():
        rec=json.loads(text);lines=[list(x) for x in base];lines[rec['removed']]=rec['line']
        r=analyze(lines);assert r['T']==rec['T'];multiple=[set(x) for x in r['incident'].values() if len(x)>2]
        assert len(multiple)==3 and all(len(x)==3 for x in multiple)
        links=sum(bool(multiple[i]&multiple[j]) for i in range(3) for j in range(i+1,3));assert links>=2
        kind='collinear' if set.intersection(*multiple) else 'triangle' if links==3 else 'path'
        if 'type' in rec:assert kind==rec['type']
        row=dict(T=r['T'],kind=kind,source=source,lines=lines);rows.append(row)
        if kind=='collinear' and (collinear is None or row['T']>collinear['T']):collinear=row
assert collinear is not None
(P/'collinear-seed.txt').write_text('\n'.join(' '.join(map(str,l)) for l in collinear['lines'])+'\n')
(P/'three-type-local-audit.json').write_text(json.dumps(dict(all_assertions_passed=True,checked=len(rows),collinear_seed=collinear,records=rows),indent=2))
print(json.dumps(dict(checked=len(rows),collinear_seed_T=collinear['T'])))
