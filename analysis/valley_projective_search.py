"""Restart the exact search from high-projective-face arrangements below 71.

Uses the existing bounded plateau engine after creating independently checked
starting charts. This remains heuristic across coordinate realizations.
"""
import json
from pathlib import Path
from projective_geometry import transform
from verify_linked72_certificate import analyze
P=Path('/tmp/kobon-sat')
data=json.loads((P/'projective-objective/results.json').read_text());seeds=[]
for row in data['results']:
    rec=max(row['records'],key=lambda r:r['T']);lines=transform(row['lines'],rec['infinity']);r=analyze(lines);assert r['T']==rec['T']
    groups=[s for s in r['incident'].values() if len(s)>2];assert len(groups)==3
    links=sum(bool(groups[i]&groups[j]) for i in range(3) for j in range(i+1,3))
    kind='collinear' if set.intersection(*groups) else 'triangle' if links==3 else 'path'
    seeds.append(dict(lines=lines,kind=kind,depth=0))
source=(P/'plateau_projective_search.py').read_text()
start=source.index('while True:\n    previous=');end=source.index("queue=[dict",start)
source=source[:start]+'seeds='+repr(seeds)+'\n'+source[end:]
source=source.replace("OUT=ROOT/'plateau-projective'","OUT=ROOT/'valley-projective'").replace('counter<1000','counter<300')
(P/'valley_projective_executed.py').write_text(source)
exec(compile(source,'valley_projective_executed.py','exec'))
