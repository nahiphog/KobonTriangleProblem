"""Construct the exceptional extra-connector branch of the all-three proof."""
import json
import random
from pathlib import Path
from linked_triples import EIGHT
from three_triple_checks import check
import canon

rng=random.Random(20261211)
fixed=EIGHT+[[1,0,-10000],[100,1,-1011000],[101,-1,-999000],
             [1,1000,-11009000],[2,1001,-11032001]]
for attempt in range(1000):
    lines=fixed+[[rng.randrange(1,100),rng.randrange(-100,101),rng.randrange(10**7,10**8)] for _ in range(3)]
    r=canon.stats(lines)
    if r['p'] or r['t3']!=3 or r['tmulti']!=3:
        continue
    row=check(lines,allow_disconnected=True)
    if row['connector_extension']:
        path=Path(__file__).resolve().parent/'out/pair-isolated-connector-fixture.json'
        path.write_text(json.dumps(dict(lines=lines,stats=row),indent=2))
        print(json.dumps(row))
        break
else:
    raise RuntimeError('Failed to preserve target branch')
