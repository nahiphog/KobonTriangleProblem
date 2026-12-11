"""Audit all retained extrema and classify the exact three-triple topology."""
import json
from pathlib import Path
from verify_linked72_certificate import analyze,LINES
P=Path(__file__).parent/'out';rows=[];seeds=[]
data=json.loads((P/'vertex-insertion-and-dual-runpod.json').read_text())
base=[list(x) for x in LINES];base[0]=[12,1047,4591]
for text in data['dualRecords'].splitlines():
    row=json.loads(text);lines=[list(x) for x in base];lines[row['removed']]=row['line'];seeds.append((row,lines,'generic'))
data=json.loads((P/'three-triple-line-moves-runpod.json').read_text())
for text in data['records'].splitlines():
    row=json.loads(text);lines=[list(x) for x in base];lines[row['removed']]=row['line'];seeds.append((row,lines,'multiple'))
for row,lines,source in seeds:
    r=analyze(lines);assert r['T']==row['T'];multiple=[set(ls) for ls in r['incident'].values() if len(ls)>2]
    assert len(multiple)==3 and all(len(x)==3 for x in multiple)
    common=set.intersection(*multiple);links=sum(bool(multiple[i]&multiple[j]) for i in range(3) for j in range(i+1,3))
    assert links>=2;kind='collinear' if common else 'triangle' if links==3 else 'path'
    rows.append(dict(T=r['T'],type=kind,source=source,lines=lines,triple_lines=[sorted(x) for x in multiple]))
result=dict(all_assertions_passed=True,checked=len(rows),records=rows)
(P/'three-triple-line-moves-audit.json').write_text(json.dumps(result,indent=2))
print(json.dumps(dict(checked=len(rows),best_by_type={typ:max(r['T'] for r in rows if r['type']==typ) for typ in {r['type'] for r in rows}})))
