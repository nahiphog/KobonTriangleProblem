"""Exhaustive six-sector check of the local combinatorial proof steps.

Geometric premises: leg centers cannot be adjacent; with just two other
multiple vertices, at most two shared rays can be legs. This script enumerates
every sector mask and every assignment of the remaining shared rays to at most
two connectors. It does not replace those two geometric premises.
"""
from itertools import combinations, product
from collections import Counter
import json
from pathlib import Path

rows=[]
for bits in product((0,1),repeat=6):
    shared={i for i in range(6) if bits[i-1] and bits[i]}
    for h in range(3):
        for anchors in combinations(shared,h):
            anchors=set(anchors)
            legs=shared-anchors
            if len(legs)>2 or any((i+1)%6 in legs for i in legs):
                continue
            if h==0 and len(legs)==2:
                i,j=sorted(legs)
                assert j-i==3
                assert sum(bits)==4
            if h==1 and len(legs)==2:
                i,=anchors
                assert legs=={(i-1)%6,(i+1)%6}
            if h==2:
                i,j=sorted(anchors)
                dist=min(j-i,6-j+i)
                if dist==3:
                    assert not legs
                elif dist==1:
                    # Choose i so j is its clockwise neighbor.
                    if (j-i)%6!=1:
                        i,j=j,i
                    assert legs<={(i+2)%6,(i+5)%6}
            external=[i for i in legs if all((i-a)%6==3 for a in anchors)]
            assert len(external)<= (2 if h==0 else 1 if h==1 else 0)
            rows.append(dict(sectors=bits,connectors=sorted(anchors),legs=sorted(legs),external_candidates=external))
result=dict(checked=len(rows),all_assertions_passed=True,
            by_connector_count=dict(Counter(len(r['connectors']) for r in rows)),rows=rows)
(Path(__file__).resolve().parent/'out/three-triple-ray-masks.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='rows'}))
