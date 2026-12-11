"""Exact checks of defect-aware parity and the separated-triple-point bound.

This checks examples; the universal argument is in research/kobon16/parity_repair.md.
"""
import json
import random
from collections import Counter
from pathlib import Path
import canon


def inspect(lines):
    if len({canon.norm(l) for l in lines}) != len(lines):
        return {'skipped': 'coincident lines'}
    r = canon.stats(lines, want_detail=True)
    if r['p']:
        return {'skipped': 'parallel lines'}
    n, m, sh = r['n'], r['m'], r['sh']
    if n % 2:
        return {'skipped': 'odd n'}
    blocks, at, owner = r['_blocks'], r['_at'], r['_owner']
    L, pts = r['_L'], r['_pts']
    dirty = set(i for p, ls in at.items() if len(ls) > 2 for i in ls)
    clean = set(range(n)) - dirty
    missing = r['_segs'] - set(owner)
    imperfect = {i for i, _ in missing}
    q0 = len(clean & imperfect)
    perfect_clean = clean - imperfect
    singles, bad, odd, defect_count = set(), [], [], 0
    # A chargeable vertex is a single endpoint of a perfect clean line.
    for i in perfect_clean:
        signs = []
        for p, q in zip(blocks[i], blocks[i][1:]):
            tri, = owner[(i, frozenset((p, q)))]
            j, k = [j for j in tri if j != i]
            x, y, z = pts[j, k]
            v = L[i][0] * x + L[i][1] * y + L[i][2] * z
            assert v
            signs.append(1 if v > 0 else -1)
        defects = 0
        for k, (s, t) in enumerate(zip(signs, signs[1:]), 1):
            v = blocks[i][k]
            j, = at[v] - {i}
            transverse_shared = any(j == host and v in ends for host, ends in r['shared'])
            assert (s == t) == transverse_shared, 'local sign/defect equivalence'
            defects += s == t
        defect_count += defects
        assert signs[-1] == signs[0] * (-1) ** (n - 3 - defects)
        if defects % 2:
            odd.append(i)
        own_single = []
        for v in (blocks[i][0], blocks[i][-1]):
            j, = at[v] - {i}
            if v not in (blocks[j][0], blocks[j][-1]):
                own_single.append(v)
                assert any(host == j and v in ends for host, ends in missing), 'endpoint lemma'
        singles.update(own_single)
        if not own_single:
            bad.append(i)
            assert defects % 2 == 1, 'double endpoints require odd defects'
    assert defect_count <= sh
    b = len(odd)
    assert len(singles) >= n - len(dirty) - q0 - b
    # R counts incidences, so an unchargeable vertex of two missing segments counts twice.
    R = sum(v not in singles for _, ends in missing for v in ends)
    md = sum(host in dirty for host, _ in missing)
    assert len(singles) <= 2 * m - R
    assert 3 * m >= n - len(dirty) - b + md + R, 'repaired counting inequality'
    multiple = [ls for ls in at.values() if len(ls) > 2]
    separated = all(len(ls) == 3 for ls in multiple) and sum(map(len, multiple)) == len(dirty)
    n1 = n2 = forced = 0
    if separated:
        for p, data in r['per_point'].items():
            local = [(host, ends) for host, ends in r['shared'] if p in ends]
            assert len(local) <= 2
            n1 += len(local) == 1
            n2 += len(local) == 2
            if len(local) == 2:
                assert local[0][0] == local[1][0]
                host = local[0][0]
                ks = []
                for _, ends in local:
                    q, = ends - {p}
                    a, z = blocks[host].index(p), blocks[host].index(q)
                    step = z - a
                    assert abs(step) == 1
                    beyond = z + step
                    if 0 <= beyond < len(blocks[host]):
                        seg = (host, frozenset((q, blocks[host][beyond])))
                        assert seg in missing
                        assert q not in singles
                        ks.append(seg)
                assert ks, 'at least one bounded tail when n >= 6'
                forced += 1
        assert sh == n1 + 2 * n2
        assert md >= forced and R >= forced
        assert 3 * r['w'] >= n, 'separated-triple waste bound'
        if n == 16:
            assert r['T'] <= 72
    loss = sum(len(ls)*(len(ls)-2) for ls in multiple)
    return dict(n=n, T=r['T'], t3=r['t3'], sh=sh, m=m, c=len(dirty), loss=loss,
                q0=q0, b=b, bad=bad, single_count=len(singles), missing_dirty=md,
                unchargeable_missing_endpoints=R, separated=separated,
                one_shared_points=n1, two_shared_points=n2,
                counting_slack=3*m-(n-len(dirty)-b+md+R),
                sufficient_bound_margin=3*loss-len(dirty)-b-3*sh+md+R)


def random_case(rng, n, triples):
    lines = []
    for _ in range(triples):
        x, y = rng.randrange(-20, 21), rng.randrange(-20, 21)
        for _ in range(3):
            a, b = rng.randrange(1, 50), rng.randrange(-50, 51)
            lines.append([a, b, -a*x-b*y])
    while len(lines) < n:
        lines.append([rng.randrange(1, 50), rng.randrange(-50, 51), rng.randrange(-100, 101)])
    return lines


if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    cloud = json.loads((root/'out/runpod-probe-20261210.json').read_text())
    rows = []
    for worker in cloud['results']:
        for record in [worker['witness'], *worker['by'].values()]:
            rows.append(inspect([[int(x) for x in l] for l in record['lines']]))
    # Include the smallest parity counterexample. It has only one shared segment,
    # so the bounded-tail step (used for TWO shared segments, n >= 6) is not needed.
    rows.append(inspect([[0,1,0],[1,0,0],[1,-1,1],[1,1,-1]]))
    eight = inspect([[0,13478,-9805],[1,2,-27],[20217,13478,152180],
                     [47173,13478,40866],[17,-2,277],[26956,-13478,153053],
                     [13478,-13478,117795],[1,-2,-11]])
    assert eight['T'] == 15 and eight['sh'] == 4 and not eight['separated']
    rows.append(eight)
    rng = random.Random(20261210)
    for n in (6, 8, 10, 16):
        for t in range(min(n//3, 5)+1):
            for _ in range(30):
                rows.append(inspect(random_case(rng, n, t)))
    result = {'checked': sum('skipped' not in r for r in rows),
              'skipped': sum('skipped' in r for r in rows),
              'separated_checked': sum(r.get('separated', False) for r in rows),
              'all_assertions_passed': True, 'rows': rows}
    (root/'out/parity-repair-checks.json').write_text(json.dumps(result, indent=2))
    print(json.dumps({k:v for k,v in result.items() if k != 'rows'}))
