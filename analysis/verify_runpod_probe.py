"""Independently verify saved Runpod witnesses using the existing Fraction counter."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'research' / 'kobon16'))
from stats_exact import stats_exact, inter
from itertools import combinations

data = json.loads(Path(sys.argv[1]).read_text())
checked = 0
for worker in data['results']:
    for record in [worker.get('witness'), *worker['by'].values()]:
        if record is None:
            continue
        lines = [[int(x) for x in line] for line in record['lines']]
        result = stats_exact(lines)
        expected = record['stats']
        for existing, new in [('T', 'T'), ('E', 'E'), ('u', 'm'), ('d', 'sh'), ('t3', 't3')]:
            assert result[existing] == expected[new], (existing, result, expected)
        # Independently check the claimed offending lines: simple intersections,
        # both endpoints extreme on the crossing lines, all segments triangular.
        at = {}
        for i, j in combinations(range(16), 2):
            p = inter(lines[i], lines[j])
            if p is not None:
                at.setdefault(p, set()).update((i, j))
        ordered = [sorted(p for p, ls in at.items() if i in ls) for i in range(16)]
        for i in expected['bad']:
            assert all(len(at[p]) == 2 for p in ordered[i])
            for p in (ordered[i][0], ordered[i][-1]):
                j = next(j for j in at[p] if j != i)
                assert p in (ordered[j][0], ordered[j][-1])
            for p, q in zip(ordered[i], ordered[i][1:]):
                j = next(j for j in at[p] if j != i)
                k = next(k for k in at[q] if k != i)
                v = inter(lines[j], lines[k])
                assert v is not None and v != p and v != q
                for line in lines:
                    signs = [line[0]*x+line[1]*y+line[2] for x,y in (p,q,v)]
                    assert not (min(signs) < 0 < max(signs))
        checked += 1
print(json.dumps({'verified_records': checked, 'method': 'independent Python Fraction counter', 'passed': True}))
