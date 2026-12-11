# Seven triple points on ten supporting lines

The abstract incidence classification has 167 isomorphism types, independently
checked against all 600,810 labeled systems. This does not classify line orders,
orientations, faces, or geometric realizability; it is a necessary finite list
for the next charge-bound experiment.

Use seven vertices for the triple points and ten groups for the supporting
lines. Each vertex occurs in exactly three groups, every group is nonempty,
and two groups share at most one vertex. The incidence graph is connected.
Singleton groups are distinct lines through just one of the selected points.

There are 21 incidences. If all groups had size at most two, ten groups could
hold at most twenty incidences. Thus some group has size at least three.
For the groups of size at least two,

    sum (size - 1) = 21 - 10 = 11.

The C++ search enumerates compatible groups of size at least three, deduplicates
their partial incidence graphs by exact graph isomorphism, and then enumerates
all two-point groups under the residual degree and cost constraints. Singleton
groups fill each vertex's remaining degree to three. Every extension is tried
before partial-state isomorphism pruning, so no label-dependent order restriction
can remove a needed extension. Complete connected systems are deduplicated.

The separate Python program uses increasing labeled high-group subsets with
no isomorphism pruning, and enumerates their pair completions independently.
It also computes the full orbit of each C++ representative under all 7! vertex
permutations, verifies distinctness, and compares labeled counts by profile.
Both counts agree exactly.

| Sizes of the ten line groups | Types | Labeled systems |
|---|---:|---:|
| 3,2,2,2,2,2,2,2,2,2 | 5 | 7,980 |
| 3,3,2,2,2,2,2,2,2,1 | 29 | 102,690 |
| 3,3,3,2,2,2,2,2,1,1 | 58 | 233,100 |
| 3,3,3,3,2,2,2,1,1,1 | 31 | 106,260 |
| 3,3,3,3,3,2,1,1,1,1 | 3 | 6,300 |
| 4,2,2,2,2,2,2,2,2,1 | 3 | 6,300 |
| 4,3,2,2,2,2,2,2,1,1 | 17 | 58,170 |
| 4,3,3,2,2,2,2,1,1,1 | 16 | 66,780 |
| 4,3,3,3,2,2,1,1,1,1 | 3 | 10,080 |
| 4,4,2,2,2,2,2,1,1,1 | 2 | 3,150 |

No group of size five or more survives these combinatorial constraints.

The C++ calculation ran on Runpod; the independent Python census ran locally.
Sources: `analysis/seven_point_incidence.cpp` and
`analysis/seven_incidence_independent.py`. Results and representatives:
`analysis/out/seven-point-incidence.json` and
`analysis/out/seven-incidence-independent.json`.
