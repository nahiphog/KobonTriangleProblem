"""Construct and check the exceptional eligible-line case for four points."""
import json
from pathlib import Path
from four_triple_checks import check
import canon
from eligible_charge import inspect_eligible

lines=[[0,1,0],[2,-1,0],[6,-1,0],[2,1,-2],[6,1,-6],
       [3,-1,-30],[7,-1,-70],[3,1,-33],[7,1,-77],
       [10,10,1],[10,-10,-11],[5,10,-49],[5,-10,-56],
       [11,1,10000],[13,1,-12000],[17,1,15000]]
r=check(lines)
assert (r['c'],r['s'],r['h'],r['a'])==(9,8,0,4),r
assert r['external']==[1]*4 and r['safe']==[1]*4,r
data=canon.stats(lines,want_detail=True)
assert not any(host==0 for host,ends in data['shared'])
multiple=[p for p,ls in data['_at'].items() if len(ls)>2]
assert all(p in data['_blocks'][0][1:-1] for p in multiple)
result=dict(lines=lines,stats=r,eligible_line=0,multiple_points=multiple,
            charge=inspect_eligible(lines,{0,*range(9,16)}),
            purpose='Exact structural fixture, not a near-optimal triangle example')
(Path(__file__).parent/'out/four-tree-eligible-fixture.json').write_text(json.dumps(result,indent=2))
print(json.dumps(r))
