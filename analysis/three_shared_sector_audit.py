"""Exhaustive six-sector audit for the three-shared equality branch."""
import itertools as it,json
from pathlib import Path
states=[]
for bits in it.product((0,1),repeat=6):
    shared={i for i in range(6) if bits[(i-1)%6] and bits[i]}
    if shared!={0}:continue
    used={i for i in range(6) if bits[(i-1)%6] or bits[i]}
    if 3 not in used:continue
    missing=set(range(6))-used
    assert len(missing)==1 and next(iter(missing)) in (2,4)
    assert sum(bits)==3
    states.append(dict(sectors=bits,unbounded_ray=next(iter(missing))))
assert len(states)==2
out=dict(all_passed=True,states=states,qualification='The geometric premises force host ray 3 bounded and used, and every other bounded ray used. Missing rays must therefore be unbounded.')
(Path(__file__).resolve().parent/'out/three-shared-sector-audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
