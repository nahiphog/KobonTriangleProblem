# The linked-two-triple-point maximum is 72, not 71

Date: 2026-12-10. Result: an explicit exact counterexample to the proposed upper
bound of 71. Together with `linked_triples_proof.md`, it makes the upper bound
72 sharp for sixteen nonparallel lines with exactly two linked triple points
and no higher-multiplicity intersections. This does not settle unrestricted N(16).

## Explicit construction

Line i has equation a*x+b*y+c=0, with the following integer coefficients.
All labels in this report and in the certificate are **1-based**.

| i | a | b | c |
|---|---:|---:|---:|
| 1 | 1 | 6 | 24 |
| 2 | 2 | 5 | -7 |
| 3 | 6 | 10 | -5 |
| 4 | 3 | 3 | -31 |
| 5 | 3 | 2 | -13 |
| 6 | 14 | 6 | -83 |
| 7 | 33 | 6 | 23 |
| 8 | 145 | -6 | -541 |
| 9 | 88 | -20 | -185 |
| 10 | 6 | -3 | -56 |
| 11 | 15 | -12 | -62 |
| 12 | 25 | -30 | -168 |
| 13 | 3 | -6 | 20 |
| 14 | 1 | -4 | -3 |
| 15 | 5 | -30 | 48 |
| 16 | 228 | 1443 | -18736 |

The first fifteen lines come from the existing workspace's exact 65-triangle
configuration (`BASE.slice(0,15)` in `analysis/runpod_exact_probe.cjs`). The new
line is

    M: 228x + 1443y - 18736 = 0.

It passes through

    P = (-85/27, 364/27) = L4 intersect L7,
    Q = (44/3, 32/3)     = L10 intersect L13.

The only triple points are P on lines {4,7,16} and Q on {10,13,16}.
All other vertices are simple. No lines coincide or are parallel. In particular,
this is exactly the linked-two-triple-point subclass, not a nearby arrangement
with approximate concurrency or an unreported extra multiple point.

## Exact triangle count

The original fifteen-line arrangement has 65 triangular faces. Adding M destroys
exactly these four, listed by their supporting lines:

    (4,5,7), (4,6,7), (10,11,13), (10,12,13).

It creates exactly these eleven:

    (2,3,16), (4,5,16), (4,6,16), (5,7,16), (6,7,16),
    (8,9,16), (10,11,16), (10,12,16), (11,13,16),
    (12,13,16), (14,15,16).

Thus T = 65 - 4 + 11 = **72**. All 72 faces, their exact rational vertices,
all four shared segments, all six unused segments, and all linewise vertex orders
are listed in `analysis/out/linked72-certificate.json`.

The independent segment count agrees:

    S = 16*14 - 2*3 = 218,
    m = 6,   sh = 4,
    3T = S - m + sh = 218 - 6 + 4 = 216.

There are 116 distinct vertices: 114 simple and two triple. Their pair incidences
account for all 120 pairs of lines: 114 + 2*3 = 120.

## What happened to the three remaining cases?

The preceding proof reduced a putative T=72 linked arrangement to
(sh,m)=(2,4),(3,5),(4,6). The **third case is realizable**, as the construction
above proves. Therefore a universal linked-case upper bound of 71 is false.
The other two cases are not globally ruled out by this work; deciding whether
they are realizable is a further classification question, unnecessary for
determining the maximum in this subclass.

This example belongs to the four-external-leg branch. At each triple point,
two opposite shared legs lie on M. All four closing lines are clean, and
P and Q are not consecutive on M. The repaired charge quantities are

    c=5, q0=1, b=4, |C|=6, m_D=5, R=6.

The eleven clean lines include one imperfect line and four perfect lines with
odd defects and no single endpoint. In 1-based labels those four exceptions
are lines 5,6,11,12. The clean-line charge inequality is attained exactly:

    3m = 18 = 16-c-b+m_D+R = 16-5-4+5+6.

Both endpoint estimates are also equalities:

    |C| = 16-c-q0-b = 6 = 2m-R.

Thus merely strengthening one of those counts without an additional hypothesis
would be incorrect. The obstruction is explicit geometry, not a relaxation
that may fail to be realizable. The earlier bound of 72 is consistent with,
and attained by, this example.

## How it was found

Take the 105 pairwise intersection vertices of the simple fifteen-line seed.
For every unordered pair of vertices, add their joining line and count exactly.
This tests 5,460 pairs; 4,095 candidates have exactly two triple points, a common
line, no parallel pair, and no higher intersection. Four candidates have 72
triangles, all with (sh,m)=(4,6). Their added-line coefficient triples are

    (-5295, 10275, 161629),
    (2535, -1272, 25129),
    (3387, 3504, 44849),
    (-228, -1443, 18736).

The displayed certificate uses the last line with its sign reversed. These are
four coordinate constructions; no assertion of combinatorial inequivalence
is made. The enumeration is exhaustive for adding a line through two vertices
of this fixed fifteen-line seed, not for arbitrary sixteen-line arrangements.

Earlier searches started from 71-triangle linked arrangements or mostly sampled
low-triangle configurations to test structural lemmas. They did not exhaust
this simple insertion family. Their failure to find 72 was never an upper bound.

No Runpod resource was created for this work. New Runpod spending: **$0**.

## Reproduce the certificate without third-party dependencies

From the repository root, with Python 3:

```text
python analysis/verify_linked72_certificate.py
```

The verifier contains the integer coefficients directly and uses only the Python
standard library. It examines every one of the 560 triples of lines. For each
nonconcurrent triple, it tests every other line's exact integer signs at the three
vertices: both signs occur if and only if that line cuts the triangle interior.
A triple is a triangular face exactly when none does. All homogeneous point
denominators are positive, so sign tests require no numerical tolerances.

It separately checks that every reported side joins consecutive vertices using
Fraction order comparisons. It verifies the multiplicities and the entire
segment balance, and generates the JSON certificate. All four constructions
were also checked by the older independent `v04_engine.py`; the selected one
passes `canon.py` and the defect-aware linked-case verifier as well.

Other artifacts:

- `analysis/add_linked_line.cjs`: exact BigInt enumeration.
- `analysis/build_linked_search.py` and `analysis/add_linked_line_tail.cjs`:
  reproducible assembly using the preserved original geometry core.
- `analysis/out/add-linked-line.json`: enumeration totals and all four optima.
- `analysis/out/linked72-crosschecks.json`: cross-check results and charge values.

This is an exact finite geometric certificate. No claim of novelty or Lean
formalization is made. The stronger bound 71 is refuted independently of any
upper-bound argument; the statement that the subclass maximum is exactly 72
additionally uses the preceding written upper-bound proof.
