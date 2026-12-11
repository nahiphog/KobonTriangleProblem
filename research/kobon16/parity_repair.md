# A defect-aware parity argument for sixteen lines

Follow-up (2026-12-10): `linked_triples_proof.md` extends the 72 upper bound to
exactly two triple points on a common line. The separated-point proof below is
unchanged; its former linked-case limitation is now partially resolved.

Date: 2026-12-10. Status: mathematical proof for the stated subclass, with exact
computational regression checks; not a Lean formalization and not a proof of the
unrestricted Kobon conjecture.

## Result and scope

**Theorem.** An arrangement of 16 distinct real affine lines has at most 72 bounded
triangular faces if:

1. no two lines are parallel;
2. every intersection of multiplicity greater than two has multiplicity three;
3. no arrangement line contains two triple points.

In particular, this proves the upper bound for exactly one triple point and all
other intersections simple. It also allows several triple points, up to five,
provided their sets of supporting lines are disjoint. The simple case is included.

The restriction on parallel lines can be relaxed to parallel classes of size at
most two; see the projective-chart argument below. Cases with linked triple points,
quadruple or higher intersections, and unrestricted parallel classes are not closed
by this theorem. No claim of novelty or independent peer review is made.

The main correction is that a perfect line avoiding multiple points can have
non-alternating adjacent triangle signs. The non-flip is caused by a shared segment
on the crossing line. The Runpod results include exact 72-triangle examples of this.
The previous claim that avoiding multiple points repairs parity is withdrawn.

## Definitions and bookkeeping

A segment is the bounded portion of an arrangement line between consecutive
distinct vertices. It is used by zero, one, or two triangular faces. Let:

- T be the number of bounded triangular faces;
- m be the number of unused segments;
- sh be the number of segments used by two triangular faces;
- t be the number of triple points, when there are no higher intersections;
- w = 224 - 3T.

A line is perfect if all its bounded segments are used. A line is clean if it
contains no multiple point, and dirty otherwise. Write c for the number of dirty
lines. A single endpoint of a clean line L is an extreme vertex on L which is not
extreme on the other line through that vertex.

For nonparallel lines with only triple points, double counting gives

    S = 224 - 3t,
    3T = S - m + sh,
    w = 3t + m - sh.

These count face sides, not all triangles formed by arbitrary triples of lines.

## 1. Local parity with defects

A shared segment must have a multiple endpoint. Otherwise both its endpoints are
simple, which determines the same three supporting lines for both alleged
triangles, so the two faces could not be distinct. Thus every segment on a clean
line is used by at most one triangle.

Assign each used segment on a clean line L the sign of the half-plane containing
its triangle. Let v be a simple vertex at which two consecutive segments of L are
used, and let M be the crossing line. Both triangles use an edge of M starting at
v. If those edges use opposite rays of M, their signs relative to L differ. If
they use the same ray, both edges end at its nearest vertex, so they are the same
segment of M, shared by the two triangles; the signs agree. Conversely, a shared
M-segment with endpoint v has precisely these two faces on its sides and causes
the non-flip.

Call this non-flip a defect. For a perfect clean line L, let d_L count its defects.
Since L has 14 bounded segments and 13 intervening vertices,

    last_sign = first_sign * (-1)^(13 - d_L).

If both extreme vertices of L are double endpoints, its first and last signs
agree. Indeed, let A and B be the crossing lines at those extremes. The bounded
parts of A and B point toward their intersection A intersect B; hence the two
extreme triangles lie on the same side of L. The point A intersect B is finite
and not on L, by the no-parallel and clean hypotheses.

Consequently a perfect clean line with even d_L has at least one single endpoint.
A perfect clean line with no single endpoint must have odd d_L.

Let b be the number of perfect clean lines with odd d_L. Each defect corresponds
to the simple endpoint of a shared segment. A shared segment has at least one
multiple endpoint and therefore at most one simple endpoint; at that simple
endpoint it affects only the other crossing line. It follows that

    b <= sum d_L <= sh.

This replaces the false assertion that every perfect clean line has a single
endpoint. It is valid even when dirty lines contain several multiple points.

## 2. Endpoint charges and the repaired inequality

**Endpoint lemma.** A single endpoint v of a perfect clean line L is an endpoint of
an unused segment on its crossing line M.

Proof. The first L-segment at v belongs to one triangular face and uses one of the
two bounded M-segments incident to v. If the other M-segment were also used, its
triangle would have to use that same first L-segment: the opposite ray of L is
unbounded. That would make a clean-line segment shared, which is impossible. Thus
the other M-segment is unused.

Let C be the set of all single endpoints of perfect clean lines, and q0 the number
of imperfect clean lines. At a simple vertex only one line can have a single
endpoint, so different lines contribute different vertices. Section 1 gives

    |C| >= 16 - c - q0 - b.

Let m_D be the number of unused segments on dirty lines. Since each imperfect
clean line has at least one unused segment,

    q0 <= m - m_D.

Let R count unused-segment endpoint incidences whose vertex is not in C. Endpoints
are counted with their segment: if two unused segments meet at an unchargeable
vertex, that contributes two. The endpoint lemma gives an injection from C into
the remaining endpoint incidences, and hence

    |C| <= 2m - R.

Combining these inequalities yields the general repair

    3m >= 16 - c - b + m_D + R.                     (1)

Discarding m_D and R loses useful information. In particular, just replacing the
old estimate by 3m + sh >= 16 - c leaves a false appearance of an unavoidable gap.

## 3. Sharing at a separated triple point

Assume now that all multiple points are triple and no line contains two of them.
Fix a triple point P and label its six rays cyclically by 0,...,5. Every other
vertex on these three lines is simple.

A shared segment incident to P lies on a ray i and runs to its nearest vertex u_i.
Its two faces occupy the two sectors adjacent to that ray. Their remaining vertices
are the nearest vertices u_(i-1) and u_(i+1) on the adjacent rays. Since u_i is
simple, the two closing sides lie on the same arrangement line D_i. Thus

    D_i contains u_(i-1), u_i, u_(i+1).

These three vertices are distinct, and u_i lies between the other two on D_i.

If two shared rays i and j have overlapping triples of ray indices, their closing
lines pass through the same simple nearest vertex. They must be the same line D.
But D can meet each of the three lines through P only once. The union of two
distinct overlapping consecutive triples of six rays includes both rays of some
line through P, forcing D to meet that line twice. This is impossible.

The consecutive triples must therefore be disjoint. At most two fit, and two fit
only when their middle rays are opposite. Hence the number s(P) of shared segments
incident to P is 0, 1, or 2; when it is 2, both lie on one host line on opposite
sides of P.

This argument does not require P to be the globally unique triple point: it
requires only that all other vertices on its three supporting lines be simple.

Let t1 and t2 count the triple points with respectively one and two incident shared
segments. No shared segment has two multiple endpoints under the separation
hypothesis. Therefore

    c = 3t,    sh = t1 + 2t2,    t1 + t2 <= t.       (2)

## 4. Two shared segments force an unchargeable unused segment

Consider a shared segment [P,Q] on host line A. Its two triangles have other
vertices R0 and S0, with R0,Q,S0 collinear on the closing line D. Suppose the
segment of A immediately beyond Q, away from P, is bounded.

That segment must be unused. Otherwise its triangular face at Q uses [Q,R0] or
[Q,S0], because those are the nearest vertices on D. This would share an edge with
one of the original two triangles. Both endpoints of that D-edge are simple
(they lie on supporting lines of P and are different from P), contradicting
Section 1's shared-segment observation.

Moreover, Q is interior on A because the bounded beyond-segment exists, and is
interior on D because R0 and S0 lie on opposite sides. Q is therefore not an
endpoint of any clean line, so this unused-segment endpoint is not in C.

When s(P)=2, both shared segments are on opposite rays of the same A. At least one
has a bounded segment beyond its far endpoint: A has 14 distinct vertices (one
triple point merging two of its 15 pairwise intersections). If neither beyond
segment existed, A would have only the three vertices Q-,P,Q+.

Choose one forced unused segment for each such P. Chosen segments for different
triple points lie on different dirty host lines. Thus they are distinct, and each
provides an unchargeable endpoint incidence. Consequently

    m_D >= t2,    R >= t2.                          (3)

The bounded-tail qualification is essential. One cannot assume every shared
segment has a bounded segment beyond it. We need only one of the two opposite
shared rays, which the 14-vertex count guarantees.

## 5. Closing the bound

Using (1), (2), (3), and b <= sh,

    3m >= 16 - 3t - sh + 2t2.

Since w = 3t + m - sh,

    3w >= 16 + 6t - 4sh + 2t2
        = 16 + 6t - 4t1 - 6t2
        = 16 + 6(t - t1 - t2) + 2t1
        >= 16.

Thus w >= 6. Also w = 224 - 3T is congruent to 2 modulo 3, so w >= 8. Therefore

    T <= (224 - 8)/3 = 72.

This is a counting proof; the random search is not a premise.

## 6. Parallel pairs and limits of the reduction

If each parallel class has at most two lines, the theorem still holds under the
same assumptions on finite multiple points. View the arrangement projectively.
Its original bounded triangular faces form a finite compact union disjoint from
the original line at infinity. Choose a generic projective line sufficiently
close to the old line at infinity to avoid that union and every intersection
vertex. Use it as the new line at infinity.

All pairs now intersect at finite points. Old parallel pairs become simple
vertices, so they introduce no multiple points. Existing multiplicities and the
separation of triple-point supporting lines are preserved. Every originally
bounded triangle remains a bounded triangle in the new chart; other triangles
may be gained. Applying the theorem there bounds the original count by 72 too.

This reasoning must not be applied blindly to larger parallel classes: they
become multiple points in the new chart and must satisfy the theorem's hypotheses.

For a general nonparallel arrangement, let

    A = sum_v k_v(k_v - 2)

over multiple vertices. The same repaired inequality (1) and the segment identity
w = A + m - sh give

    3w >= 16 + 3A - c - b - 3sh + m_D + R.         (4)

One sufficient route to a general bound is therefore to prove

    3A - c - b - 3sh + m_D + R >= 0.              (5)

Equation (4) is proved; (5) is NOT proved for arbitrary arrangements. Linked
multiple points invalidate the simple closing-vertex and forced-tail arguments
used in Sections 3 and 4. They need a component-wise charging argument or a
different bound. The theorem does not exclude 73 or 74 in those remaining cases.

## Verification and artifacts

- `analysis/runpod_exact_probe.cjs`: original exact-integer Runpod search.
- `analysis/out/runpod-probe-20261210.json`: 64 saved records, including eight
  72-triangle parity witnesses (not necessarily distinct).
- `analysis/verify_runpod_probe.py`: independent Fraction-based triangle and
  parity-witness checks, all 64 passed.
- `analysis/parity_repair.py`: exact checks of sign/non-flip equivalence, parity,
  endpoint charges, (1), separated sharing structure, forced tails, and the final
  waste bound. It checks the 64 saved records, the four-line parity counterexample,
  the known eight-line 15-triangle example with linked triple points, and
  deterministic random arrangements at n=6,8,10,16.
- `analysis/out/parity-repair-checks.json`: 516 valid checks, 453 satisfying the
  separated-triple hypotheses; 30 samples skipped for parallel or coincident lines.

The code tests the corresponding even-n waste estimate 3w >= n for n >= 6;
the small four-line regression has only one shared segment and does not invoke
the two-tail step. These tests support implementation correctness and catch
misstated hypotheses; they are not exhaustive geometric certification.

No additional Runpod resource was created for this repair. The prior search's
budget remains otherwise unused. Historical reports are retained with notices;
their former parity conclusions must not be imported as premises.
