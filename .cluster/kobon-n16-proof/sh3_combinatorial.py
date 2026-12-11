"""Combinatorial test of the sh = 3 configuration.

Three lines A,B,C through P. Rays in cyclic order: A+, B+, C+, A-, B-, C-.
A shared segment on host ray h uses the two sectors adjacent to h; its two triangles
are (line(h), line(x), D_h) where x runs over the two neighbouring rays of h.

We enumerate the 8 choices of one host ray per line and check whether the six
triangles can be six distinct faces:

  - two entries in the same sector with different line pairs  -> contradiction
  - two entries in the same sector with the same line pair    -> same face, forces D equal
  - two entries with the same line pair and the same D but different sectors
                                                              -> same face in two sectors, contradiction
"""
import itertools

RAYS = ["A+", "B+", "C+", "A-", "B-", "C-"]
LINE = {r: r[0] for r in RAYS}
POS = {r: (r[0], r[1]) for r in RAYS}
IDX = {r: i for i, r in enumerate(RAYS)}


def sector(h, x):
    return frozenset((h, x))


def entries_for(hosts):
    """hosts: dict line -> ray. Returns list of (sector, pair, host_ray)."""
    out = []
    for L, h in hosts.items():
        i = IDX[h]
        for j in ((i - 1) % 6, (i + 1) % 6):
            x = RAYS[j]
            if x[0] == L:
                continue
            out.append((sector(h, x), frozenset((L, x[0])), h))
    return out


def check(hosts):
    E = entries_for(hosts)
    if len(E) != 6:
        return "shape", None
    # same sector
    for a in range(6):
        for b in range(a + 1, 6):
            if E[a][0] == E[b][0]:
                if E[a][1] != E[b][1]:
                    return "two faces in one sector", (E[a], E[b])
                # same face: force equal D
    # union-find on hosts by coincident faces
    parent = {h: h for h in hosts.values()}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for a in range(6):
        for b in range(a + 1, 6):
            if E[a][0] == E[b][0] and E[a][1] == E[b][1]:
                union(E[a][2], E[b][2])
    # same line pair, same D (same root), different sectors -> same face twice
    for a in range(6):
        for b in range(a + 1, 6):
            if E[a][1] == E[b][1] and find(E[a][2]) == find(E[b][2]) and E[a][0] != E[b][0]:
                return "same face in two sectors", (E[a], E[b])
    return "FEASIBLE", E


results = {}
for signs in itertools.product("+-", repeat=3):
    hosts = {"A": "A" + signs[0], "B": "B" + signs[1], "C": "C" + signs[2]}
    status, why = check(hosts)
    results["".join(signs)] = status
    print("".join(signs), status, why if status != "FEASIBLE" else "")

print()
print("feasible triples:", [k for k, v in results.items() if v == "FEASIBLE"])
