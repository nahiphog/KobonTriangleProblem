# Three linked triple points: exact 71 constructions and local obstructions

Date: 2026-12-10. All coordinates below are integers; line equations are
`a*x+b*y+c=0`. The constructions are exact, not floating-point approximations.

## What this establishes

Each of the three connected incidence types (collinear, path, triangle) has a
16-line real affine arrangement with exactly three triple points and 71 bounded
triangular faces. There are no parallel lines or higher-multiplicity points.
Combined with `three_linked_triples_proof.md`, each type therefore has maximum
in **{71,72}**. No universal upper bound of 71 has been established.

Certificates, including every triangle's three line labels, are in
`analysis/out/three71-{collinear,path,triangle}-certificate.json`.
`analysis/simplify_three71.py` constructs and checks them using both the
standalone integer/rational verifier and the independent `canon.py` geometry.

Start with the sixteen lines in `analysis/verify_linked72_certificate.py`.
Using zero-based line indices, make these replacements:

| Type | Replacements |
|---|---|
| Path | line 0 = (12,1047,4591) |
| Triangle | line 0 = (12,1047,4591), line 15 = (56849,-38371,696267) |
| Collinear | line 0 = (1546,2992,12527), line 2 = (5,7,-5), line 4 = (5,3,-20) |

The collinear construction was obtained by exact one-line improvement on
Runpod, followed by rational coefficient simplification and two independent
checks. The large intermediate coefficients are unnecessary.

## Exact one-line obstruction for all three seeds

For each of the path, triangle, and simplified collinear seeds, every replacement
of one line that retains pairwise nonparallel lines and exactly three connected
triple points has at most 71 triangles. This is a statement about these fixed
fifteen-line complements, not about all arrangements of the same incidence type.

| Seed | Generic representatives | Multiple-point representatives | Maximum |
|---|---:|---:|---:|
| Path | 244566 | 25067 | 71 |
| Triangle | 271680 | 21750 | 71 |
| Collinear | 244512 | 29245 | 71 |

The generic representatives can repeat a dual cell; the totals are not counts
of distinct arrangements. The exhaustive coverage argument is as follows.

Remove a line through r original triple points. The fixed fifteen lines retain
3-r triple points, so a permissible replacement must create exactly r new
triple points at their simple vertices and avoid all existing triple points.
For r=0, the arrangement of dual lines corresponding to fixed finite vertices
and directions partitions line space into cells. Triangle counts are constant
on each open cell. The search visits every sector adjacent to every finite dual
vertex; the affine chart also covers any admissible vertical line by a nearby
line in the same cell. Parallelism boundaries are included. For r=1, enumerate
each permissible vertex pencil, split by every other vertex and every parallel
direction, and test one rational representative in every open interval. For
r>=2, enumerate the line through each pair of simple vertices, deduplicate, and
filter by the exact number of new triple points and connectedness. This covers
all permissible replacement lines.

`one_line_dual_cells.cpp` and `triple_line_moves.cpp` use arbitrary-precision
integer side predicates. Compiling with `-DSECOND_COUNTER` also checks **every
candidate's** triangle count independently using consecutive intersection orders
(`insertion_order_counter.hpp`). All six complete searches passed this check
on Runpod. `analysis/out/local-search-all-candidate-audit.json` preserves logs
and executed-source hashes. Independent Python coverage enumeration agrees with
all representative and pencil counts in
`analysis/out/local-search-independent-coverage.json`.
The collinear logs and matching independent coverage counts are in
`analysis/out/collinear-local-all-candidate-audit.json` and
`analysis/out/collinear-local-independent-coverage.json`.

The exact original search seeds and retained extrema are preserved in
`three-triple-line-moves-audit.json` and `three-type-local-searches.json` under
`analysis/out`. Coefficient simplification preserves the displayed construction,
but a local-search result should always be tied to its actual input coordinates.

## Projective changes of affine chart

For each of the same three fixed projective arrangements, **every admissible
affine chart also has at most 71 bounded triangles**. The projective arrangement
has 73 triangular faces in each case; every choice of infinity cuts at least
two of them. This is another obstruction for these particular arrangements,
not for all arrangements of their incidence types.

`projective_chart_search.cpp` enumerates cells of possible infinity lines,
cut by the constraints of passing through an arrangement vertex. It checked
29,804 representatives for the path seed and 29,798 each for the other seeds.
Every representative was independently transformed to affine coordinates and
recounted using consecutive intersection orders; all counts agreed. A separate
Python dual-incidence census matched the coverage counts. Logs, executed audit
source and coverage results are in `analysis/out/projective-chart-*.json`.

## What remains

These local maxima do not exclude a route through several simultaneous changes,
through a lower-triangle intermediate, or through a plateau of 71 arrangements.
The general collinear-72 determinant SAT query is also unresolved; a timeout or
an incomplete proof file is not an upper-bound certificate. The strongest next
steps are a checked UNSAT certificate for an exhaustive combinatorial encoding,
or an exact 72 construction followed by independent geometry verification.
