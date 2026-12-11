"""Test the proposed two-remaining-cycle bend bound; no upper-bound claim."""
import json,sys
from pathlib import Path
from collections import Counter
from word_component import inputs
from tricyclic_accounting import connected

p=Path(__file__).parent;counts=Counter();examples={};processed=0
n=int(sys.argv[1]) if len(sys.argv)>1 else 9;t=(n+3)//2
source=p/'out'/{9:'six-core-nine-prefix.jsonl',11:'seven-core-eleven-prefix.jsonl',13:'eight-core-thirteen-prefix.jsonl',15:'nine-core-fifteen-prefix.jsonl'}[n]
for line in source.open():
    word=json.loads(line);r,group,dirty,connectors,legs,external,tails=inputs(n,word,t)
    if not connected(group,r['_at']):counts['disconnected_skipped']+=1;continue
    at=r['_at'];adj={x:[] for x in group}
    for host,ends in connectors:
        x,y=tuple(ends);adj[x].append((y,host));adj[y].append((x,host))
    for center in group:
        if len(adj[center])!=3:continue
        C={center}|{q for q,h in adj[center]};D=set.union(*(at[x] for x in C))
        if len(D)!=7:continue
        counts['rank_two_stars']+=1
        if any(len(adj[x])>=3 for x in group-C):counts['outside_branch']+=1;continue
        if any(len(at[x]&D)>=2 and any(q in C for q,h in adj[x]) for x in group-C):
            counts['enlargement']+=1;continue
        valid=True
        for x in C:
            for y,host in adj[x]:
                if y in C:continue
                for q,h in adj[x]:
                    if q not in C:continue
                    block=r['_blocks'][host];i=block.index(x)
                    if host!=h or (block.index(y)-i)*(block.index(q)-i)>=0:valid=False;break
        if not valid:counts['nonopposite_core_attachment']+=1;continue
        unseen=group-C;bends=cycles=0;parts=[]
        while unseen:
            part={unseen.pop()}
            while True:
                more={q for x in part for q,h in adj[x] if q not in C}-part
                if not more:break
                part|=more;unseen-=more
            edges=sum(q in part for x in part for q,h in adj[x])//2
            attached=sum(q in C for x in part for q,h in adj[x])
            b=sum(len({h for q,h in adj[x]})==2 for x in part)
            if edges==len(part):cycles+=1
            else:bends+=b
            parts.append(dict(points=sorted(part),edges=edges,attached=attached,bends=b))
        counts['eligible']+=1;counts[f'cycle_cost_{bends+cycles}']+=1
        if bends+cycles>2:
            failure=dict(n=n,t=t,word=word,C=sorted(C),D=sorted(D),parts=parts,
                         reason='outside bend/cycle cost exceeds two')
            (p/'out/quad-topology-obstruction.json').write_text(json.dumps(failure,indent=2))
            raise AssertionError(failure)
        examples.setdefault(str((bends,cycles)),dict(word=word,C=sorted(C),D=sorted(D),parts=parts))
    processed+=1
    if processed%10000==0:print(json.dumps(dict(processed=processed,counts=dict(counts))),flush=True)
result=dict(n=n,t=t,processed=processed,complete_input=True,exhaustive_all_cores=False,all_assertions_passed=True,
            counts=dict(counts),examples=examples)
(p/f'out/quad-topology-checks-{n}.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='examples'}))
