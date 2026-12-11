"""Independent labeled incidence census and permutation-isomorphism audit."""
import itertools as it,json,time
from collections import Counter
from pathlib import Path
P=Path(__file__).parent/'out';started=time.time()
source=json.loads((P/'seven-point-incidence.json').read_text())
systems=[json.loads(line)['groups'] for line in source['words'].splitlines()]
perms=list(it.permutations(range(7)))
transforms=[[sum(1<<p[i] for i in range(7) if mask>>i&1) for mask in range(128)] for p in perms]
expected=Counter();keys=set()
for groups in systems:
    masks=tuple(sorted(sum(1<<i for i in g) for g in groups))
    assert len(masks)==10 and sum(m.bit_count() for m in masks)==21
    assert all(sum(bool(m>>i&1) for m in masks)==3 for i in range(7))
    assert all((a&b).bit_count()<=1 for a,b in it.combinations(masks,2))
    orbit={tuple(sorted(t[m] for m in masks)) for t in transforms}
    key=min(orbit);assert key not in keys;keys.add(key)
    expected[tuple(sorted((m.bit_count() for m in masks),reverse=True))]+=len(orbit)
print(json.dumps(dict(independent_isomorphism_types=len(keys),expected_labeled=sum(expected.values()))),flush=True)

high=[m for m in range(128) if m.bit_count()>=3]
pairs=[m for m in range(128) if m.bit_count()==2]
vertices={m:[i for i in range(7) if m>>i&1] for m in range(128)}
pair_bits={m:sum(1<<(a*7+b) for a,b in it.combinations(vertices[m],2)) for m in range(128)}
deg=[0]*7;groups=[];observed=Counter();high_states=0

def pair_search(available,start,left):
    if left==0:
        reached=1
        for _ in range(7):
            for m in groups:
                if m&reached:reached|=m
        if reached!=127:return
        profile=tuple(sorted([m.bit_count() for m in groups]+[1]*sum(3-d for d in deg),reverse=True))
        observed[profile]+=1
        return
    if len(available)-start<left or sum(3-d for d in deg)<2*left:return
    for j in range(start,len(available)):
        m=available[j];a,b=vertices[m]
        if deg[a]==3 or deg[b]==3:continue
        deg[a]+=1;deg[b]+=1;groups.append(m)
        pair_search(available,j+1,left-1)
        groups.pop();deg[a]-=1;deg[b]-=1

def high_search(start,cost,used):
    global high_states
    high_states+=1
    if groups:
        available=[m for m in pairs if not (pair_bits[m]&used)]
        pair_search(available,0,11-cost)
    for j in range(start,len(high)):
        m=high[j];next_cost=cost+m.bit_count()-1
        if next_cost>11 or pair_bits[m]&used or any(deg[i]==3 for i in vertices[m]):continue
        groups.append(m)
        for i in vertices[m]:deg[i]+=1
        high_search(j+1,next_cost,used|pair_bits[m])
        for i in vertices[m]:deg[i]-=1
        groups.pop()

high_search(0,0,0)
assert observed==expected,(observed,expected)
result=dict(all_assertions_passed=True,isomorphism_types=len(keys),labeled_systems=sum(observed.values()),
            labeled_high_states=high_states,seconds=time.time()-started,
            profiles=[dict(line_sizes=k,labeled_count=v) for k,v in sorted(observed.items())])
(P/'seven-incidence-independent.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result))
