"""Standalone exact certificate: 16 lines, 72 triangular faces, two linked triples.

Python standard library only. No floating point, geometry packages, search code,
or imports from the other project verifiers are used. Run this file directly.
Lines below mean a*x+b*y+c=0. Public line labels in the certificate are 1-based.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path
import json

LINES = [
    [1, 6, 24], [2, 5, -7], [6, 10, -5], [3, 3, -31],
    [3, 2, -13], [14, 6, -83], [33, 6, 23], [145, -6, -541],
    [88, -20, -185], [6, -3, -56], [15, -12, -62], [25, -30, -168],
    [3, -6, 20], [1, -4, -3], [5, -30, 48], [228, 1443, -18736],
]


def primitive(v):
    g = 0
    for x in v:
        g = gcd(g, abs(x))
    assert g
    v = tuple(x//g for x in v)
    return tuple(-x for x in v) if next(x for x in v if x) < 0 else v


def intersection(l, m):
    a,b,c = l
    d,e,f = m
    p = (b*f-c*e, c*d-a*f, a*e-b*d)
    assert p[2] != 0, 'Parallel or coincident lines are not allowed'
    g = gcd(gcd(abs(p[0]), abs(p[1])), abs(p[2]))
    p = tuple(x//g for x in p)
    return tuple(-x for x in p) if p[2] < 0 else p


def analyze(lines):
    n = len(lines)
    assert all(isinstance(x, int) for l in lines for x in l)
    assert len(set(map(primitive, lines))) == n
    points, incident = {}, defaultdict(set)
    for i,j in combinations(range(n),2):
        p = intersection(lines[i], lines[j])
        points[i,j] = points[j,i] = p
        incident[p].update((i,j))
    faces, owners = [], defaultdict(list)
    # Primary face test: no other line cuts the open interior of this triangle.
    # A linear form takes both signs on the vertices iff its line cuts the
    # interior. This tests every one of the C(n,3) possible supporting triples.
    for i,j,k in combinations(range(n),3):
        vs = (points[i,j], points[i,k], points[j,k])
        if len(set(vs)) != 3:
            continue
        for h, (a,b,c) in enumerate(lines):
            if h in (i,j,k):
                continue
            signs = [a*x+b*y+c*z for x,y,z in vs]
            if min(signs) < 0 < max(signs):
                break
        else:
            face = (i,j,k)
            faces.append(face)
            for host,u,v in ((i,vs[0],vs[1]),(j,vs[0],vs[2]),(k,vs[1],vs[2])):
                owners[host, frozenset((u,v))].append(face)
    segments, orders = set(), []
    for i,(a,b,c) in enumerate(lines):
        order = sorted((p for p,ls in incident.items() if i in ls),
                       key=lambda p: Fraction(-b*p[0]+a*p[1],p[2]))
        orders.append(order)
        segments.update((i,frozenset((u,v))) for u,v in zip(order,order[1:]))
    # Independent local check: every reported side is a whole elementary segment.
    assert set(owners) <= segments
    assert all(len(v) in (1,2) for v in owners.values())
    unused = segments-set(owners)
    shared = {s for s,fs in owners.items() if len(fs)==2}
    assert 3*len(faces) == len(segments)-len(unused)+len(shared)
    return dict(n=n,T=len(faces),S=len(segments),m=len(unused),sh=len(shared),
                faces=faces,points=points,incident=incident,unused=unused,
                shared=shared,owners=owners,orders=orders)


def segment_record(s, r):
    h,ends = s
    return dict(line=h+1, endpoints=[list(p) for p in sorted(ends)],
                faces=[[i+1 for i in f] for f in r['owners'].get(s,[])])


def main():
    r, base = analyze(LINES), analyze(LINES[:-1])
    multi = {p:ls for p,ls in r['incident'].items() if len(ls)>2}
    assert r['T']==72 and r['S']==218 and r['m']==6 and r['sh']==4
    assert len(multi)==2 and all(len(ls)==3 for ls in multi.values())
    assert multi == {(-85,364,27):{3,6,15}, (44,32,3):{9,12,15}}
    assert set.intersection(*multi.values()) == {15}
    assert base['T']==65 and all(len(ls)==2 for ls in base['incident'].values())
    lost = set(base['faces'])-set(r['faces'])
    added = [f for f in r['faces'] if 15 in f]
    assert len(lost)==4 and len(added)==11 and 65-4+11==72
    doc = dict(
        description='Exact 72-triangle counterexample to the linked-case bound 71',
        line_equation='a*x+b*y+c=0', line_labels='1-based',
        point_coordinates='[X,Y,Z] means (X/Z,Y/Z), Z positive',
        lines=LINES,
        statistics={k:r[k] for k in ('n','T','S','m','sh')},
        pairwise_intersections=120, distinct_vertices=len(r['incident']),
        simple_vertices=sum(len(ls)==2 for ls in r['incident'].values()),
        triple_points=[dict(point=list(p),lines=[i+1 for i in sorted(ls)])
                       for p,ls in sorted(multi.items())],
        triangles=[dict(lines=[i+1 for i in f],vertices=[list(r['points'][i,j])
                    for i,j in combinations(f,2)]) for f in r['faces']],
        shared_segments=[segment_record(s,r) for s in sorted(r['shared'],key=lambda s:(s[0],sorted(s[1])))],
        unused_segments=[segment_record(s,r) for s in sorted(r['unused'],key=lambda s:(s[0],sorted(s[1])))],
        vertex_orders=[[list(p) for p in o] for o in r['orders']],
        construction=dict(base_triangles=65,lost=[[i+1 for i in f] for f in sorted(lost)],
                          added=[[i+1 for i in f] for f in added],net_gain=7),
        verification='All 560 supporting triples checked using exact integer side predicates; all triangle edges checked against exact Fraction vertex orders',
    )
    out = Path(__file__).resolve().parent/'out/linked72-certificate.json'
    out.write_text(json.dumps(doc,indent=2))
    print(json.dumps(dict(verified=True,**doc['statistics'],
                         simple_vertices=doc['simple_vertices'],triple_points=doc['triple_points'],
                         base_triangles=65,lost=4,added=11,certificate=str(out))))


if __name__ == '__main__':
    main()
