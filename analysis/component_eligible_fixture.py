"""Two exceptional pair components; one creates a defect on the other's M."""
import json
from pathlib import Path
from component_charge import inspect_components

lines=[[0,1,0],[2,-1,0],[6,-1,0],[2,1,-2],[6,1,-6],
       [-3,2,10],[9,-2,-70],[17,-2,-150],[3,2,-56],[11,2,-144],
       [10,10,1],[40,-10,-41],[600,-20,-6372],
       [11,1,10000],[13,1,-12000],[17,1,15000]]
result=inspect_components(lines)
assert [c['points'] for c in result['components']]==[2,2]
assert sorted(c['extra_eligible'][0] for c in result['components'])==[0,5]
assert any(d['line']==0 for d in result['charge']['observed_simple_defects'])
(Path(__file__).parent/'out/component-eligible-defect-fixture.json').write_text(json.dumps(dict(lines=lines,result=result),indent=2))
print(json.dumps(result))
