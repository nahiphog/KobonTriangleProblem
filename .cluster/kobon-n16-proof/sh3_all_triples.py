"""Combinatorial classification of sh = 3 over ALL choices of three host rays.

A shared segment on host ray h uses the two sectors adjacent to h; its two triangles
are (line(h), line(x), D_h) for the two neighbouring rays x of h.

We enumerate all C(6,3) = 20 host triples and check whether the six entries can be
six distinct faces (entries may coincide only if they are the same face, which forces
equal D, and a face cannot occupy two sectors).
"""
import itertools

RAYS = ["A+", "B+", "C+", "A-", "B-", "C-"]
IDX = {r: i for i, r in enumerate(RAYS)}


def entries_for(hosts):
    out = []
    for h in hosts:
        L = h[0]
        i = IDX[h]
        for j in ((i - 1) % 6, (i + 1) % 6):
            x = RAYS[j]
            if x[0] == L:
                continue
            out.append((frozenset((h, x)), frozenset((L, x[0])), h))
    return out


def check(hosts):
    E = entries_for(hosts)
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
    for a in range(6):
        for b in range(a + 1, 6):
            if E[a][1] == E[b][1] and find(E[a][2]) == find(E[b][2]) and E[a][0] != E[b][0]:
                return "same face in two sectors"
    return "FEASIBLE"


feas = []
for hosts in itertools.combinations(RAYS, 3):
    st = check(hosts)
    print("".join(hosts), st)
    if st == "FEASIBLE":
        feas.append(hosts)
print()
print("feasible:", feas)
