"""Pinned determinant predicate versus independent exact point orders."""
import json
from pathlib import Path
from three_type_sat import encode
from triple_extreme_sat import extreme_variables
import canon
from safe_tail_fixtures import normalize
P=Path(__file__).resolve().parent/'out';fixtures=json.loads((P/'safe-tail-fixtures.json').read_text());checked=0
fixtures.append(dict(kind='collinear',lines=json.loads((P/'collinear71-symmetry-audit.json').read_text())['lines'],pins=json.loads((P/'collinear71-sat-pins.json').read_text())))
triangle,pins=normalize(json.loads((P/'three71-triangle-certificate.json').read_text())['lines'],'triangle')
fixtures.append(dict(kind='triangle',lines=triangle,pins=pins))
for fixture in fixtures:
    pins={tuple(r['labels']):r['sign'] for r in fixture['pins']}
    cnf,meta=encode(fixture['kind'],0,pins);rows=extreme_variables(cnf,meta)
    r=canon.stats(fixture['lines'],want_detail=True)
    for row in rows:
        tri={i for i,g in enumerate(meta['groups']) if row['point'] in g}
        p=next(p for p,ls in r['_at'].items() if ls==tri);block=r['_blocks'][row['host']]
        expected=p in (block[0],block[-1]);assert row['variable']==(1 if expected else -1);checked+=1
out=dict(all_passed=True,fixtures=len(fixtures),predicates_checked=checked,
         qualification='Pinned predicate semantics checked; the new equality cuts were added locally after cloud cleanup and were not solved on Runpod.')
(P/'triple-extreme-sat-audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
