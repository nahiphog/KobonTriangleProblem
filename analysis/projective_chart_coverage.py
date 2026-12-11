"""Independent exact coverage counts for the projective chart searches."""
import itertools as it,json
from fractions import Fraction
from pathlib import Path
from local_search_coverage import cross,dual_vertices
P=Path(__file__).parent/'out';results={}
for kind,expected in [('path',(4901,29804)),('triangle',(4900,29798)),('collinear',(4900,29798))]:
    lines=json.loads((P/f'three71-{kind}-certificate.json').read_text())['lines']
    points=list({cross(a,b) for a,b in it.combinations(lines,2)})
    centers=dual_vertices(points);vertices=representatives=0
    for center,indices in centers.items():
        if center[1]==0:continue
        roots={Fraction(-points[i][0],points[i][2]) for i in indices if points[i][2]}
        assert roots;vertices+=1;representatives+=2*(len(roots)+1)
    actual=(vertices,representatives);assert actual==expected,(kind,actual,expected)
    results[kind]=dict(dual_vertices=vertices,representatives=representatives)
print(json.dumps(results))
(P/'projective-chart-independent-coverage.json').write_text(json.dumps(dict(all_assertions_passed=True,results=results),indent=2))
