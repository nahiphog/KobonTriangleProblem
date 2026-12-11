# Determinant-sign SAT experiment

This is an exact necessary-condition search, not a geometric existence test.
The current hard query asks for sixteen nonparallel lines, exactly seven triple
points, exactly ten lines incident with those points, no higher multiplicities,
and at least 73 triangular faces. Connectivity is not imposed, so the search
includes the connected case of interest.

## Why real arrangements satisfy the encoding

Choose affine coordinates so no line is vertical, orient each equation
`a*x+b*y+c=0` with b positive, and order a/b strictly decreasing. For the line
at infinity I=(0,0,1), determinants chi(i,j,I) are positive for i<j. Every
finite triple has one of positive, negative, or zero determinant signs.

For five distinct labels a,b,c,d,e, including the possible infinity label,
the determinant identity is

    chi(a,b,c)chi(a,d,e) - chi(a,b,d)chi(a,c,e)
      + chi(a,b,e)chi(a,c,d) = 0.

Consequently its three signed products either all vanish or include both
positive and negative terms. The CNF imposes this necessary sign condition
for every common label and every four other labels. No sufficiency theorem
for these sign constraints is assumed.

With no parallel pairs, zero determinants are precisely concurrent triples.
At most one zero triple within each four-element label set excludes higher
multiplicity. The exact zero count and the exact number of incident lines are
encoded by Boolean cardinality circuits.

For u<v, the affine homogeneous intersection `L_u cross L_v` has positive
last coordinate. Thus the sign of line l at that intersection is chi(u,v,l).
A nondegenerate triangle on i,j,k is a face exactly when no other line takes
both positive and negative values on its three vertices. Zeros are allowed:
a line may touch a vertex without cutting the triangle's interior. Each
selected face variable implies these conditions; at least 73 are selected.

Every actual arrangement in the queried class therefore induces a satisfying
assignment. A certified UNSAT result excludes the class. A SAT assignment
would require further validation and straight-line realizability analysis.

## Validation so far

The known exact linked 72-triangle arrangement satisfies every clause of its
matching query, including all auxiliary variables. Its encoded face count
equals the independently computed rational-coordinate count. This check covers
172,819 variables and 980,373 clauses.

Runpod's CaDiCaL 1.5.3 returned SAT for six simple lines with at least seven
triangles and UNSAT for at least eight. The latter DRAT certificate was checked
by the separate [DRAT-trim checker](https://github.com/marijnheule/drat-trim),
source commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`; the checker reported
VERIFIED. These small tests validate the pipeline, not the sixteen-line claim.

The hard query has 176,122 variables and 993,574 clauses, with DIMACS SHA256
`456c550d1b6b7688a5bf02a929124eb36c78c53b12a6139e744880018d5f5b28`.
Its first bounded Runpod pilot is in progress. A timeout proves nothing.

Sources: `analysis/determinant_sat.py`, `analysis/sat_model_audit.py`.
Small Runpod artifacts, including the proof bytes and checker source identity,
are preserved in `analysis/out/sat-small-runpod-artifacts.json`.
