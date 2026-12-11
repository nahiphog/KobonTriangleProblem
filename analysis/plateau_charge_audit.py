"""Independent geometry and endpoint-charge audit of plateau seeds."""
import json
from collections import Counter
from pathlib import Path
from three_triple_checks import check
from verify_linked72_certificate import analyze
P=Path(__file__).parent/'out';data=json.loads((P/'plateau-search-runpod.json').read_text());rows=[]
for item in data['results']:
    lines=item['lines'];r=check(lines);independent=analyze(lines);assert r['T']==independent['T']==71
    rows.append(dict(index=item['index'],**r))
result=dict(all_assertions_passed=True,checked=len(rows),minimum_actual_margin=min(r['margin'] for r in rows),
            margins=dict(Counter(r['margin'] for r in rows)),types=dict(Counter(r['type'] for r in rows)),rows=rows)
(P/'plateau-charge-audit.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items() if k!='rows'}))
