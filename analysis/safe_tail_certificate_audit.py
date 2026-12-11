"""Regression for the new structural certificate, including sharp fixtures."""
from pathlib import Path
from collections import Counter
import json,random
from safe_tail_bound import certificate
from verify_linked72_certificate import LINES

P=Path(__file__).resolve().parent/'out';arrangements=[]
def visit(x):
    if isinstance(x,dict):
        if isinstance(x.get('lines'),list) and x['lines'] and all(isinstance(l,list) and len(l)==3 for l in x['lines']):
            arrangements.append([[int(v) for v in l] for l in x['lines']])
        for k,v in x.items():
            if k!='lines':visit(v)
    elif isinstance(x,list):
        for v in x:visit(v)

for name in ['runpod-three-triple-20261210.json','plateau-search-runpod.json','penta-one-core-geometric-checks.json','penta-k4-geometric-checks.json','quad-geometric-checks.json','three-spare-geometric-checks.json']:
    visit(json.loads((P/name).read_text()))
rows=[certificate(x) for x in arrangements];fixtures={};rng=random.Random(20261210)
for kind in ('collinear','path','triangle','two_linked72'):
    lines=LINES if kind=='two_linked72' else json.loads((P/f'three71-{kind}-certificate.json').read_text())['lines']
    result=certificate(lines);expected=72 if kind=='two_linked72' else 71
    assert result['exact_triangles']==result['certified_upper']==expected
    keys=[k for k in result if k!='input_sha256']
    for _ in range(20):
        variant=[[v*(-1 if i%2 else 1) for v in l] for i,l in enumerate(lines)];rng.shuffle(variant)
        alternate=certificate(variant);assert all(alternate[k]==result[k] for k in keys)
    fixtures[kind]=result
result=dict(all_passed=True,arrangements=len(rows),supported=sum(r['supported'] for r in rows),
            unsupported=Counter(r.get('reason') for r in rows if not r['supported']),
            supported_triple_histogram=Counter(r['triple_points'] for r in rows if r['supported']),
            orientation_permutation_checks=80,sharp_fixtures=fixtures)
(P/'safe-tail-certificate-audit.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='sharp_fixtures'}))
