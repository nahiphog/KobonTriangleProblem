"""Exact finite repair: four selected star points, plus an unselected triple."""
import json
from itertools import product,combinations
from pathlib import Path
from collections import Counter
from four_core_relaxation import core
from tricyclic_accounting import connected

p=Path(__file__).parent;hist=Counter();words=stars=feasible=choices_checked=0;minimum=100;worst=None
for line in (p/'out/five-core-7.jsonl').open():
    word=json.loads(line);data=core(7,word,5);at={i:set(e) for i,e in enumerate(data['events'])}
    owners={}
    for f,(tri,vertices) in enumerate(data['faces']):
        for host in tri:
            ends=frozenset(v for v in vertices if host in at[v])
            owners[host,ends]=owners.get((host,ends),0)|(1<<f)
    shared={edge:mask for edge,mask in owners.items() if mask.bit_count()==2}
    group=set(data['multi']);words+=1
    for Y in group:
        C=group-{Y};D=set.union(*(at[q] for q in C))
        if len(D)!=7 or not connected(C,at):continue
        for center in C:
            star=[edge for edge in shared if center in edge[1] and edge[1]<=C]
            if len(star)!=3:continue
            stars+=1;keep=0
            for edge in star:keep|=shared[edge]
            absent=[mask for (host,ends),mask in shared.items() if Y in ends and ends&C]
            initial={0}
            for mask in absent:
                bits=[1<<f for f in range(len(data['faces'])) if mask&(1<<f)]
                initial={old|bit for old in initial for bit in bits if not ((old|bit)&keep)}
            if not initial:continue
            local=[]
            for q in sorted(C):
                sectors=data['raw_sectors'][q];options={(0,0)}
                for ray in range(6):
                    kill=0
                    for delta in range(-2,2):kill|=sectors[(ray+delta)%6]
                    if not kill&keep:options.add((kill,1))
                local.append(sorted(options))
            eligible=[mask for (host,ends),mask in shared.items() if ends&C and Y not in ends]
            best=100;witness=None;count=0
            for initial_kill in initial:
                for choice in product(*local):
                    kill=initial_kill;v=0
                    for mask,a in choice:kill|=mask;v+=a
                    J=sum(not(mask&kill) for mask in eligible);value=29-3*J-4*v
                    count+=1
                    if value<best:best=value;witness=dict(initial_kill=initial_kill,choice=choice,J=J,v=v,kill=kill)
            feasible+=1;choices_checked+=count;hist[best]+=1
            if best<minimum:
                minimum=best;worst=dict(word=word,C=sorted(C),Y=Y,center=center,margin=best,witness=witness)
            if best<0:
                (p/'out/extra-core-triple-obstruction.json').write_text(json.dumps(worst,indent=2))
                raise AssertionError(worst)
result=dict(complete=True,words=words,star_choices=stars,feasible_star_choices=feasible,
            cartesian_choices=choices_checked,minimum=minimum,histogram=dict(hist),worst=worst)
(p/'out/extra-core-triple-check.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='worst'}))
