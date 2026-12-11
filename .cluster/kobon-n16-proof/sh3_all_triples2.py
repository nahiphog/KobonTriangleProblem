"""Combinatorial classification of sh = 3, with ray-consistency for merged D lines.

Fix to the previous version: when two hosts are forced to share the same line D,
D must cross the same ray of each of A, B, C in both entries. A line crosses each
of A, B, C exactly once, so the crossed rays must agree.
"""
import itertools

RAYS = ["A+", "B+", "C+", "A-", "B-", "C-"]
IDX = {r: i for i, r in enumerate(RAYS)}


def entries_for(hosts):
    out = []
    for h in hosts:
        L = h[0]
        i = IDX[h]
        cross = {}
        for j in ((i - 1) % 6, (i + 1) % 6):
            x = RAYS[j]
            if x[0] == L:
                continue
            cross[x[0]] = x
            out.append((frozenset((h, x)), frozenset((L, x[0])), h))
        # store the crossed-ray map on the host
        out.append(None)
        out[-1] = ("CROSS", h, cross)
    return out


def check(hosts):
    E = []
    CROSS = {}
    for h in hosts:
        L = h[0]
        i = IDX[h]
        cross = {}
        for j in ((i - 1) % 6, (i + 1) % 6):
            x = RAYS[j]
            if x[0] == L:
                continue
            cross[x[0]] = x
            E.append((frozenset((h, x)), frozenset((L, x[0])), h))
        CROSS[h] = cross
    if len(E) != 6:
        return "shape"
    for a in range(6):
        for b in range(a + 1, 6):
            if E[a][0] == E[b][0] and E[a][1] != E[b][1]:
                return "two faces in one sector"
    parent = {h: h for h in hosts}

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
    # ray consistency for merged hosts
    groups = {}
    for h in hosts:
        groups.setdefault(find(h), []).append(h)
    for root, hs in groups.items():
        merged = {}
        for h in hs:
            for L, ray in CROSS[h].items():
                if L in merged and merged[L] != ray:
                    return "inconsistent crossed rays"
                merged[L] = ray
    for a in range(6):
        for b in range(a + 1, 6):
            if E[a][1] == E[b][1] and find(E[a][2]) == find(E[b][2]) and E[a][0] != E[b][0]:
                return "same face in two sectors"
    return "FEASIBLE"


feas = []
for hosts in itertools.combinations(RAYS, 3):
    st = check(hosts)
    if st == "FEASIBLE":
        feas.append(hosts)
    print("".join(hosts), st)
print()
print("feasible:", feas)
