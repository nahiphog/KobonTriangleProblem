"""Exact regression checks for the linked-two-triple-point proof.

This is a counterexample detector, not an exhaustive certificate.
All geometry is integer/Fraction; random samples are reproducible.
"""
import json
import random
from collections import Counter
from pathlib import Path
import canon
from parity_repair import inspect


def check(lines):
    if len({canon.norm(l) for l in lines}) != len(lines):
        return None
    r = canon.stats(lines, want_detail=True)
    at, blocks, owners = r['_at'], r['_blocks'], r['_owner']
    multi = [p for p in at if len(at[p]) > 2]
    if r['p'] or len(multi) != 2 or any(len(at[p]) != 3 for p in multi):
        return None
    P, Q = multi
    common = at[P] & at[Q]
    if len(common) != 1 or r['n'] % 2 or r['n'] < 6:
        return None
    M, = common
    dirty = at[P] | at[Q]
    missing = r['_segs'] - set(owners)
    shared = set(r['shared'])
    pq = (M, frozenset((P, Q)))
    linked_shared = pq in shared
    local = {p: [s for s in shared if p in s[1]] for p in multi}
    assert r['sh'] <= 4
    assert all(len(s) <= 3 for s in local.values())
    base = inspect(lines)
    external = {p: [] for p in multi}
    tails = set()
    tail_inc = set()
    for p in multi:
        for host, ends in local[p]:
            v, = ends - {p}
            if v in multi:
                continue
            closing, = at[v] - {host}
            if closing not in dirty:
                external[p].append((host, ends))
                a, z = blocks[host].index(p), blocks[host].index(v)
                beyond = z + z - a
                if 0 <= beyond < len(blocks[host]):
                    tail = (host, frozenset((v, blocks[host][beyond])))
                    assert tail in missing, 'external shared leg forces unused bounded tail'
                    assert v not in (blocks[closing][0], blocks[closing][-1])
                    tails.add(tail)
                    tail_inc.add((tail, v))
    a = sum(map(len, external.values()))
    assert base['b'] <= a, 'only external shared legs can cause clean defects'
    branch = 'at_most_three'
    if linked_shared:
        for p in multi:
            if len(local[p]) == 3:
                assert not external[p], 'three local shares force two internal legs'
                assert len(local[Q if p == P else P]) <= 2
        if r['sh'] == 4:
            branch = 'shared_connector'
            assert a <= 1
    else:
        for p in multi:
            assert len(local[p]) <= 2
            if len(local[p]) == 2:
                (h, e), (h2, e2) = local[p]
                assert h == h2
                v, = e - {p}
                v2, = e2 - {p}
                assert (blocks[h].index(v)-blocks[h].index(p)) * (blocks[h].index(v2)-blocks[h].index(p)) == -1
        if r['sh'] == 4:
            assert all(1 <= len(external[p]) <= 2 for p in multi)
            assert a in (2, 4), 'an internal leg forces an internal leg at the other point'
            assert (a == 2) == (abs(blocks[M].index(P)-blocks[M].index(Q)) == 1)
            if a >= 3:
                branch = 'external_legs_' + str(a)
                assert len(tails) + len(tail_inc) >= a-1
                assert base['missing_dirty'] + base['unchargeable_missing_endpoints'] >= base['b']-1
            else:
                branch = 'extra_connector_charge'
                assert a == 2
                assert pq in owners and len(owners[pq]) == 1
                assert not any(host == M for host, _ in shared)
                assert len(blocks[M]) == r['n']-3
                assert P not in (blocks[M][0], blocks[M][-1])
                assert Q not in (blocks[M][0], blocks[M][-1])
                # Check every adjacent used pair, including BOTH triple vertices.
                signs = []
                for x, y in zip(blocks[M], blocks[M][1:]):
                    seg = (M, frozenset((x, y)))
                    if seg not in owners:
                        signs.append(None)
                        continue
                    tri, = owners[seg]
                    j, k = [i for i in tri if i != M]
                    xn, yn, d = r['_pts'][j, k]
                    aa, bb, cc = r['_L'][M]
                    val = aa*xn+bb*yn+cc*d
                    assert val
                    signs.append(1 if val > 0 else -1)
                assert all(s != t for s, t in zip(signs, signs[1:]) if s is not None and t is not None)
                if None not in signs:
                    single = []
                    for v in (blocks[M][0], blocks[M][-1]):
                        j, = at[v] - {M}
                        if v not in (blocks[j][0], blocks[j][-1]):
                            single.append(v)
                            assert any(host == j and v in ends for host, ends in missing)
                    assert single, 'perfect connector supplies a single endpoint'
                assert 3*r['m'] >= r['n']-6, 'extended eligible-family charge'
    assert 3*r['w'] >= r['n'], 'linked-two-triple waste bound'
    if r['n'] == 16:
        assert r['T'] <= 72
    return dict(n=r['n'], T=r['T'], sh=r['sh'], m=r['m'], b=base['b'],
                external=a, branch=branch, connector_shared=linked_shared,
                connector_perfect=not any(h == M for h, _ in missing),
                forced_tail_segments=len(tails), forced_tail_incidences=len(tail_inc),
                sufficient_margin=base['sufficient_bound_margin'])


EIGHT = [[0,13478,-9805],[1,2,-27],[20217,13478,152180],
         [47173,13478,40866],[17,-2,277],[26956,-13478,153053],
         [13478,-13478,117795],[1,-2,-11]]
SHARED = [[0,1,0],[1,-1,0],[1,1,0],[-3,-7,6],[3,-7,-6],
          [4,1,-99],[1,6,44],[-5,6,-30],[5,7,-198],[1,0,-31],
          [1,5,136],[2,1,-87],[-5,-4,179],[-1,6,196],[-3,4,128],[1,-2,-178]]


def census(count=1200):
    root = Path(__file__).resolve().parent
    rng = random.Random(20261210)
    seeds = [EIGHT, SHARED, json.loads((root.parent/'research/kobon16/v04_best_two_tp.json').read_text())['lines']]
    rows, witnesses = [], {}
    def add(lines):
        row = check(lines)
        if row:
            rows.append(row)
            key = str(row['n']) + ':' + row['branch']
            if key not in witnesses or row['T'] > witnesses[key]['stats']['T']:
                witnesses[key] = dict(lines=lines, stats=row)
    for lines in seeds:
        add(lines)
    for n in (6, 8, 10, 16):
        for it in range(count):
            # P=(0,0), Q=(2,0), and varying exact pencil directions.
            slopes = rng.sample(range(-25, 26), 4)
            lines = [[0,1,0],[slopes[0],1,0],[slopes[1],1,0],
                     [slopes[2],1,-2*slopes[2]],[slopes[3],1,-2*slopes[3]]]
            while len(lines) < n:
                a, b = rng.randrange(-30,31), rng.randrange(-30,31)
                if a or b:
                    lines.append([a,b,rng.choice([-1,1])*rng.randrange(1,501)])
            add(lines)
    result = dict(checked=len(rows), all_assertions_passed=True,
                  branches=dict(Counter(r['branch'] for r in rows)),
                  witnesses=witnesses, rows=rows)
    (root/'out/linked-triples-checks.json').write_text(json.dumps(result, indent=2))
    print(json.dumps({k:v for k,v in result.items() if k not in ('rows','witnesses')}))


if __name__ == '__main__':
    import sys
    census(int(sys.argv[1]) if len(sys.argv)>1 else 1200)
