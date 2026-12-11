# Two triple points on a common line: the 72 upper bound

**Sharpness established, 2026-12-10:** `linked72_counterexample.md` gives exact
integer coordinates attaining 72 in this subclass. The proposed stronger bound
of 71 is false. The upper-bound proof below remains unchanged.

Date: 2026-12-10. Status: a mathematical proof for the stated subclass,
with exact computational regression checks; not formally verified or independently
peer reviewed. Computation is not a premise of the proof.

## Theorem

Let n >= 6 be even. In an arrangement of n distinct, pairwise nonparallel real
affine lines, suppose there are exactly two multiple vertices P and Q, each of
multiplicity three, and one arrangement line M contains both. If T counts bounded
triangular faces and w = n(n-2)-3T, then

    3w >= n.

In particular, **T <= 72 when n=16**, and the follow-up construction attains it.
The theorem does not cover three or more linked triple points or higher multiplicity.

## Audit of the previous partial proof

The defect-aware parity and endpoint-counting argument in `parity_repair.md`
survives the audit. Its restrictions matter: perfect clean lines can have odd
parity defects, and a shared segment need not have a bounded continuation beyond
its simple endpoint. Neither of those false shortcuts is used here.

The older `.cluster/kobon-n16-proof/subagent_04.md` correctly identifies the useful
bound sh <= 4, but its use of "anchored" slides between a ray containing Q and a
shared segment ending at Q. The explicit ray case split below replaces that
part of the argument, including its briefly justified exclusion of local counts
(3,3). Nearest vertices are used only on rays required by an actual triangular
sector; no assumption that every ray contains a vertex is needed.

The missing global step is supplied by either unused dirty segments or by adding
M itself to the family of lines contributing endpoint charges.

## 1. Accounting and the inherited charge inequality

A bounded segment joins consecutive distinct vertices on an arrangement line.
Let m count unused segments and sh count segments belonging to two triangular
faces. A shared segment must have at least one multiple endpoint: two simple
endpoints determine its two other supporting lines and hence a unique triangle.

Exactly five lines are dirty (contain P or Q). All other lines are clean. The
segment and triangle-side counts give

    S = n(n-2)-6,    3T = S-m+sh,    w = 6+m-sh.       (1)

A line is perfect if all its bounded segments are used. For a perfect clean
line, two successive triangle-side signs fail to alternate exactly when the
crossing line has a shared segment ending at the intervening simple vertex.
Call this a defect. There are n-2 segments and n-3 transitions on a clean line.
Since n is even, a perfect clean line with an even number of defects has a
single endpoint: an extreme vertex of that line which is interior on the
crossing line. Indeed, two double endpoints force the first and last triangle
to lie on the same side, by intersecting the two endpoint-crossing lines.

Let b count perfect clean lines with odd numbers of defects. Let C be all
single endpoints of perfect clean lines, m_D the number of unused dirty
segments, and R the number of unused-segment endpoint incidences at vertices
outside C. The endpoint lemma says each vertex of C is incident to an unused
segment: otherwise the first segment of the perfect line would be shared.
Different single endpoints are different vertices and give distinct incidences.
If q counts imperfect clean lines, then

    |C| >= n-5-q-b,    q <= m-m_D,    |C| <= 2m-R.

Consequently

    3m >= n-5-b+m_D+R,
    3w >= n+13-b-3sh+m_D+R.                         (2)

Call a shared segment with one multiple and one simple endpoint a leg. Its
closing line is the other line through its simple endpoint. A leg is external
if that closing line is clean, internal otherwise. Only external legs can
cause defects on clean lines. If a is the number of external legs, then

    b <= a <= sh.                                  (3)

## 2. An explicit local sharing classification

At a triple point label the six rays cyclically 0,...,5; opposite rays differ
by three. If a shared leg is centered on ray i, its two triangular sectors
force a closing line through the nearest vertices on rays i-1,i,i+1. The
middle vertex lies between the other two on that closing line.

Two such closing lines cannot share a nearest vertex other than Q: it would
be a third multiple point. If they coincide, the union of their distinct
overlapping consecutive ray triples contains opposite rays of a line through
P, also impossible. Thus two distinct overlapping triples may overlap only
in the single ray whose nearest vertex is Q. Such an overlap necessarily has
centers on its two neighboring rays; the corresponding triangles on both
sides of PQ make PQ shared. Three leg triples cannot coexist: their only
allowed pairwise overlap is that same single ray, and three distinct
consecutive triples cannot have all pairwise intersections confined to it.

It follows that **if PQ is not shared**, there are at most two shared legs at
each point. When there are two, their ray triples are disjoint and hence the
legs are opposite rays of one host line. This also applies if P and Q are not
consecutive on M.

Now suppose **PQ is shared** and label its ray at P as 0. The nearest vertices
on neighboring rays 1 and 5 lie on Q's two other lines. A leg centered on ray
2 would have a closing line through the nearest vertices on rays 1,2,3.
Because the vertex on ray 1 is simple, that closing line would be Q's line
through that vertex. But it would then meet M at both Q (ray 0) and the
vertex on ray 3, impossible. The same argument excludes center 4.
Thus the only possible leg centers are 1,3,5. Center 3 cannot coexist with
1 or 5, because their triples overlap at a simple nearest vertex (ray 2 or
4). Consequently there are at most three incident shared segments, and
three requires centers 0,1,5. Both legs are then internal.

For completeness, three at P prevents three at Q. Write B,C for P's other
lines and D,E for Q's, with sector triangles PQV and PQW, where V=B intersect D
and W=C intersect E. Sharing PV and PW adds triangles PVX and PWY, where
X=C intersect D and Y=B intersect E. The orders on D and E are respectively

    Q, V, X       and       Q, W, Y.

QV cannot be shared: the triangle on its other side would be QVY, but its
edge QY contains W. Similarly QW cannot be shared because QX contains V.
The just-proved classification says three shares at Q would require exactly
those two neighboring legs. Thus the local counts cannot be (3,3).

Every shared segment is incident to P or Q. If PQ is shared it is counted at
both; otherwise none is counted twice. We conclude

    sh <= 4.                                      (4)

## 3. Most cases close immediately

If sh <= 3, (2) and (3) yield 3w >= n+13-4sh >= n+1.

If sh=4 and PQ is shared, the local counts must be (3,2). The two legs at
the point with count three are internal. There is only one remaining leg,
so a <= 1 and b <= 1. Equation (2) yields 3w >= n.

It remains to consider sh=4 with PQ not shared. Each point has two opposite
shared legs on a host line. At most one of the two closing lines can pass
through the other multiple point: they cross M on opposite rays, or, if the
host is M, cannot have the other multiple point as a simple endpoint.
Thus each point has either one or two external legs. In fact a is 2 or 4:
an internal leg supplies a triangle with side PQ, so P and Q are consecutive
on M. At the other point the two opposite leg triples partition all six rays.
One contains the ray toward the first point, whose nearest vertex is that
point. Its closing line therefore passes through that point, making this
leg internal too. Conversely, if P and Q are not consecutive, no internal
leg is possible. Thus a=2 exactly when P and Q are consecutive; a=4 otherwise.

## 4. Bounded tails close the case a=4

An external leg PV has two triangles PVX and PVY, with X,V,Y consecutive
on its clean closing line. If the host has a bounded segment immediately
beyond V, away from P, that segment is unused. Otherwise its triangle would
share VX or VY with an original triangle; these edges have two simple
endpoints, which is impossible. Also V is interior on both its lines, so
V is outside C. Each such tail therefore contributes one dirty unused
segment and one unchargeable endpoint incidence.

If both legs at a point are external, at least one has a bounded tail.
Otherwise that host would have only three vertices. A host through one
triple point has n-2 vertices, and M has n-3. The only borderline possibility
for n>=6 is n=6 and host M, with three vertices. But two shared legs with
simple endpoints would require P,Q and both leg endpoints, at least four
distinct vertices. Thus that possibility is excluded too.

If a=4, choose a tail at each point. Their specified simple endpoints are
distinct: a common simple endpoint of two legs would have two dirty hosts,
so neither closing line could be clean (and two legs on the same host cannot
share that endpoint without an intervening multiple point). If the chosen
segments differ, m_D+R >= 4. If they coincide, m_D+R >= 3: one segment but
two distinct unchargeable endpoint incidences. In either event m_D+R >= b-1.
With sh=4, (2) therefore gives 3w >= n.

## 5. The remaining case a=2: use the connector line

There is one internal leg at each point. An internal leg PV has closing
line through Q, so one of its triangles is PQV. Similarly the internal
leg at Q supplies a triangle with side PQ. Since PQ is not shared these
are the same triangular face. Thus the two internal legs are PV and QV
with a common simple endpoint V. Their distinct host lines are PV and QV.

At P the external leg is opposite PV; at Q it is opposite QV. The two
closing triples are opposite at each point. Therefore the triangles from
these external legs use the M-segment immediately before P (away from Q)
and the M-segment immediately after Q (away from P), respectively. Both
triangles lie on the opposite side of M to PQV. In particular P and Q
are interior vertices of M, and the used-segment signs on M flip at both.

None of the four shared legs lies on M, and no simple endpoint of a leg
lies on M: its host meets M only at P or Q. Thus at every other interior
vertex of M, two consecutive used segments also have opposite signs, by
the simple-vertex defect lemma. If M is perfect, its n-4 segments have
n-5 (odd) transitions. Its first and last signs are opposite. Its extreme
vertices are simple, so the same double-endpoint argument proves that M
has a single endpoint. The endpoint lemma applies there as well, because
M has no shared segment.

Now use the eligible family consisting of M and the n-5 clean lines, a
total of n-4 lines. Every perfect member contributes a single endpoint,
except possibly b <= 2 clean members. Each imperfect member costs at least
one unused segment, so there are at most m of them. All eligible single
endpoints are simple vertices and are distinct between lines. Charging
them to endpoints of unused segments gives

    n-4-m-b <= 2m,    hence 3m >= n-6.

By (1), sh=4 gives w=2+m, and therefore 3w >= n. This completes all cases.

## 6. Specialization and limits

For n=16, 3w >= 16 implies w >= 6. Since w=224-3T is congruent to 2 modulo
3, actually w >= 8. Hence T <= 72.

As in `parity_repair.md`, parallel classes of size at most two can be handled
by moving the projective line at infinity slightly while avoiding every
original bounded triangular face and all vertices. Parallel pairs become
simple finite vertices; the linked triple structure is unchanged; the old
bounded triangles survive. Larger parallel classes require separate analysis.

Combined with the separated-point theorem, this establishes T <= 72 for
nonparallel sixteen-line arrangements with at most two multiple vertices,
provided each is triple. It does not establish the unrestricted N(16) upper
bound, or exclude 72 in this linked subclass.

For the investigation of a sharper bound, equation (1) says a putative T=72
arrangement must have m=sh+2. Equations (2)-(3) exclude sh=0 and sh=1:
they would require 24=3w >= 29-4sh. Together with sh<=4, the remaining
numerical pairs are exactly (sh,m)=(2,4),(3,5),(4,6). These are necessary
conditions. The follow-up `linked72_counterexample.md` realizes (4,6), so they
cannot all be eliminated: 72 is attained and a universal bound of 71 is false.

The next useful target is a connected component of three triple points.
The reusable tools are: count only external legs as parity defects; retain
both dirty-segment and unchargeable-endpoint credits; and allow a dirty
connector to contribute a charge when its local sign transitions are proved.
An obstruction to these tools would be a specific realizable component
violating the required charge inequality, not merely a failed search for
73 triangles.

## Exact checks

`analysis/linked_triples.py` independently checks the classification, external
tails, extra connector parity (including transitions at P and Q), and the
resulting inequalities using integer coordinates and Fraction order predicates.
Its deterministic local census checked 3,736 valid arrangements: 15 in the
extra-connector branch, 30 with shared connector and sh=4, 16 with four external
legs, and 3,675 with at most three shares. Invalid hypotheses are filtered out.

`analysis/runpod_linked_probe.cjs` is built from the archived BigInt geometry
core and `analysis/linked_probe_tail.cjs`, preserving the old experiment source.
The cloud experiment is a falsification test, not an exhaustive proof. It made
12,522,104 candidate evaluations, of which 11,152,483 satisfied the linked-two-triple
hypotheses. All eight workers completed without an assertion obstruction. The
independent Python verifier passed all 515 saved records (372 distinct normalized
arrangements), including 138 records from the extra-connector branch, 88 from
the four-external-leg branch, and 78 from the shared-connector branch. It also
checked that no other line crosses any reported triangle's interior.

The full run included 3,754 sixteen-line extra-connector cases and 683,931
sixteen-line four-external-leg cases. Samples may repeat and are not an exhaustive
enumeration. The cloud search targeted sharing structures, not maximum triangle
count: its largest sixteen-line count was 59. The preexisting 71-triangle linked
certificate was checked separately in the local census. No claim about the
nonexistence of 72 follows from these searches.

Artifacts: `analysis/out/runpod-linked-20261210.json` (raw search results),
`analysis/out/runpod-linked-verification.json` (independent verification summary),
`analysis/verify_linked_probe.py` (verifier), and
`analysis/out/runpod-linked-experiment.json` (resource/cost provenance).
