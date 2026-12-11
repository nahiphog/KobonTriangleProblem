"""Convert an exact wiring word to local charge inputs, without coordinates."""
from four_core_relaxation import core

def inputs(n,word,t):
    data=core(n,word,t);at={p:set(e) for p,e in enumerate(data['events'])}
    blocks=data['along'];owner={};segments=set()
    for host,points in enumerate(blocks):
        segments.update((host,frozenset((a,b))) for a,b in zip(points,points[1:]))
    for tri,vertices in data['faces']:
        for host in tri:
            ends=frozenset(p for p in vertices if host in at[p])
            assert len(ends)==2
            owner.setdefault((host,ends),[]).append((tri,vertices))
    shared=[edge for edge,faces in owner.items() if len(faces)==2]
    group=set(data['multi']);dirty=set(range(n));missing=segments-set(owner)
    connectors=[edge for edge in shared if edge[1]<=group]
    legs={p:[] for p in group};external={p:[] for p in group};tails=set()
    for host,ends in shared:
        if ends<=group:continue
        p,=ends&group;v,=ends-group
        legs[p].append((host,ends))
        if all(len(at[next(iter(set(vertices)-ends))])==2 for tri,vertices in owner[host,ends]):
            a,b=blocks[host].index(p),blocks[host].index(v);beyond=2*b-a
            if 0<=beyond<len(blocks[host]):
                tail=host,frozenset((v,blocks[host][beyond]))
                assert tail in missing;tails.add((tail,v))
    r=dict(_at=at,_blocks=blocks,shared=shared)
    return r,group,dirty,connectors,legs,external,tails
