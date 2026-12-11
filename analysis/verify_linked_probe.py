"""Independently verify every saved Runpod record with Fraction geometry."""
import json
from collections import Counter
from pathlib import Path
from linked_triples import check
import canon

p = Path(__file__).resolve().parent
data = json.loads((p/'out/runpod-linked-20261210.json').read_text())
assert data['complete'] and len(data['results']) == data['workers']
checked, counts, unique = 0, Counter(), set()
for worker in data['results']:
    assert not worker.get('obstruction'), worker.get('obstruction')
    for key, rec in worker['by'].items():
        lines = [[int(v) for v in l] for l in rec['lines']]
        row = check(lines)
        assert row is not None
        for field, val in rec['stats'].items():
            if field != 'fail':
                assert row[field] == val, (field, row, rec['stats'])
        # Independent interior-crossing test for every triangle reported by canon.
        r = canon.stats(lines, want_detail=True)
        for tri in r['tri']:
            a, b, c = tri
            vs = [r['_pts'][a,b], r['_pts'][a,c], r['_pts'][b,c]]
            for i, (aa,bb,cc) in enumerate(lines):
                if i in tri:
                    continue
                signs = [aa*x+bb*y+cc*z for x,y,z in vs]
                assert not (min(signs)<0<max(signs)), 'line crosses triangle interior'
        checked += 1
        counts[row['branch']] += 1
        unique.add(tuple(sorted(canon.norm(l) for l in lines)))
summary = dict(complete=True, evaluated=sum(w['count'] for w in data['results']),
               valid=sum(w['valid'] for w in data['results']),
               records_verified=checked, unique_records=len(unique),
               branches_in_saved_records=dict(counts), all_assertions_passed=True,
               largest_T16=max(w['best16'] for w in data['results']))
(p/'out/runpod-linked-verification.json').write_text(json.dumps(summary, indent=2))
print(json.dumps(summary))
