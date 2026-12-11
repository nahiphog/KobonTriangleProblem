# Three connected triple points: a component charge proof

Date: 2026-12-10. Status: written mathematical argument with independent exact
regression checks; not formally verified or independently peer reviewed.
Computation is not a premise of the proof.

## Theorem and scope

An arrangement of sixteen distinct, pairwise nonparallel real affine lines has
at most 72 bounded triangular faces if its only multiple vertices are three
triple points P,Q,R and their supporting-line incidence is connected.

The connected types are: all three points on one line; two distinct connecting
lines forming a path; or three distinct connecting lines forming a triangle.
They have respectively 7,7,6 dirty lines (lines through a multiple point).
The proof below uses only this classification and the indicated local geometry.

This is not a claim about four or more multiple vertices, or about higher
multiplicity. Sharpness within the three-point subclass is a separate question.

## 1. Counting quantities

Let m be the number of unused bounded elementary segments and s the number of
segments shared by two triangular faces. A shared segment has a multiple
endpoint. Let c be the number of dirty lines, b the number of perfect clean
lines with an odd number of parity defects, m_D the unused dirty segments,
and R_0 the unused-segment endpoint incidences not chargeable to a single
endpoint of a perfect clean line. These are exactly the definitions used in
`parity_repair.md` (there R_0 is denoted R).

The audited endpoint-charge inequality and segment identity are

    3m >= 16-c-b+m_D+R_0,
    w = 224-3T = 9+m-s.

Consequently

    3w >= 16 + 27-c-b-3s+m_D+R_0.                 (1)

A connector is a shared segment with two multiple endpoints. A leg is a shared
segment with a simple endpoint. Let h count connectors. A leg is external if
the other line at its simple endpoint (its closing line) is clean. Write a
for the number of external legs. Only external legs can create defects on
clean lines, so b<=a. We prove

    27-c-b-3s+m_D+R_0 >= 0.                       (2)

Then 3w>=16. Since w is an integer congruent to 2 modulo 3, w>=8 and T<=72.

## 2. Local rules at a triple point

Label the six rays 0,...,5 cyclically. Opposite rays differ by three. A ray is
shared exactly when its two adjacent sectors are triangular faces.

For a shared leg centered on ray i, its closing line contains the nearest
vertices on rays i-1,i,i+1, with the middle vertex between the other two.
Two adjacent shared rays cannot both be legs: their closing lines coincide
at a simple endpoint, and would then meet a supporting line twice, on its
opposite rays. Thus leg centers are never adjacent.

There are at most two legs at any of P,Q,R. Three nonadjacent centers would
alternate around the six rays; their three closing triples overlap in three
different nearest vertices. Each overlap would have to be another multiple
point, requiring three other multiple points rather than the available two.

Let d be the number of connectors incident to the point.

* If d=0 and there are two legs, their centers are opposite. Otherwise their
  closing triples overlap at another multiple point, and the intervening ray
  is a connector (the two adjacent sectors are already triangular).
* If d=1 and there are two legs, they are the two neighbors of the connector.
  Two opposite legs plus one connector would fill five sectors and force
  another shared ray, inconsistent with exactly one connector and no adjacent
  leg centers. Both neighboring legs have closing lines through the other
  connector endpoint, and hence are internal.
* If d=2 and the connectors are opposite, there are no legs. Any additional
  triangular sector forces two adjacent leg centers among the other four rays.
* If d=2 and the connectors are adjacent, any legs lie on the third supporting
  line. The two possible centers are opposite. This follows directly by marking
  the three sectors forced by the two connectors and excluding adjacent leg
  centers.

An external leg can occur opposite a connector, but nowhere else relative to
that connector. Indeed its closing triple cannot contain the other multiple
endpoint, or either neighboring nearest vertex: those neighbors already lie
on dirty closing lines of the connector's triangles. At a simple neighbor,
uniqueness forces the closing line to be that dirty line; a multiple neighbor
cannot lie on a clean line at all. Thus an external leg's three-ray block must
be the complementary block. In particular the external-leg capacity is 2,1,0
for connector degree d=0,1,2 respectively.

These statements concern nearest vertices only when the required triangles
exist. They do not assume that every ray has a finite vertex.

## 3. At most six shared segments

There are at most three connectors. We split by h.

### h=0

Each point has at most two legs, giving s<=6.

### h=1

Suppose PQ is the connector. P and Q cannot both have two legs. If P has two,
the triangles on PQ are PQV and PQW; sharing PV and PW gives additional third
vertices X and Y with orders Q,V,X and Q,W,Y on Q's other two lines. Sharing QV
would require triangle QVY, but its side QY contains W. Sharing QW similarly
fails because QX contains V. Two legs at Q would require precisely QV and QW
by the d=1 rule. Thus P and Q contribute at most three legs in total; R at
most two. Adding PQ gives s<=6.

### h=2

Let PQ and QR be the connectors. If P,Q,R are collinear, Q has no legs,
and the two end points have at most two each: s<=2+4=6.

If the points are noncollinear, look at the two connector rays at Q. They
are either adjacent or separated by one ray, up to reversing cyclic order.
If adjacent, their sector is the triangle PQR, so PR is an arrangement line.
Neither P nor R can have two legs: the d=1 rule would require the ray toward
the other end point to be a leg, whereas its nearest vertex is multiple.

If separated by one ray, that middle ray is necessarily a shared leg QV.
Its closing line passes through P,V,R with V between P and R; again PR is an
arrangement line. Let W be the third vertex of the triangle on the other
side of PQ. At Q it lies on the ray of QR opposite R. If P had two legs,
they would be PV and PW. For PW to be shared its closing line QR would
have to contain Q,W,R with W between Q and R, contrary to W's ray. Hence P
has at most one leg, and the symmetric argument gives the same at R.

Thus a noncollinear two-connector configuration is of triangle incidence,
not path incidence. Q contributes at most two legs and P,R at most one each,
so s<=2+2+1+1=6.

### h=3

All three connecting segments are shared. PQR is a triangular face: its
three sides contain no intervening vertices. At each vertex the two
connector rays are adjacent. Write p,q,r for the third lines through P,Q,R.
Because they do not enter PQR, the outer triangles on its three sides have
third vertices A=p intersect q, B=q intersect r, C=r intersect p. In
particular A and C lie on opposite rays of p from P, and similarly at Q,R.

The only possible legs are PA,QA,QB,RB,RC,PC. Consider X=p intersect QR.
For QA to be shared, its other triangle must be QAX, so A must lie between
P and X on closing line p. For RC to be shared, its other triangle must be
RCX, so C must lie between P and X. Since A,C lie on opposite sides of P,
these two conditions cannot both hold. Thus at most one of QA,RC is shared.
Likewise at most one of PA,RB, and at most one of PC,QB, is shared. There
are at most three legs, and s<=3+3=6.

The bound s<=6 follows in all cases.

## 4. Safe legs and forced unused continuations

Call a leg PV safe if the third vertices X,Y of its two triangles PVX,PVY
are both simple. This is weaker than being external: the closing line may
be dirty elsewhere. Every external leg is safe.

If a bounded segment exists immediately beyond V on the host line, away
from P, it is unused. Otherwise its triangle would share VX or VY with
one of the existing triangles, impossible because those edges have two
simple endpoints. Also V is interior on both its lines, so this unused
endpoint incidence contributes to R_0, and its segment contributes to m_D.

If a point has two opposite safe legs, at least one such bounded continuation
exists. Its host has at least 12 distinct vertices (15 pair intersections,
with at most three mergers), not merely the three vertices consisting of
the point and the two leg endpoints.

For external legs from different triple points, the specified simple far
endpoints are distinct. If the hosts differ and meet at that vertex, the
closing line would itself be a dirty host, contrary to externality. If the
hosts coincide, the two legs would be PV and QV with V between P and Q.
On either ray of their common clean closing line, the triangles on PV and
QV would have the same nearest third vertex X. The lines PX,QX and the
closing line would be three distinct lines through X: PX and QX cannot
coincide, since their coincident line would be the host PQ. This contradicts
the closing line being clean. Thus k chosen external continuations give
k distinct unchargeable endpoint incidences and at least ceil(k/2) unused
segments, even when two chosen continuations happen to be the same segment.

## 5. An unsafe-leg pairing when h=0 and s=6

Here each triple point has two opposite legs and exactly four triangular
sectors, in two pairs. Every triangular sector at that point therefore
contains a shared leg.

An unsafe leg PV has at least one other multiple vertex Q among the third
vertices of its two triangles. Thus PQV is a triangular face. At Q this
face contains a shared leg; PQ is not a connector, so QV must be that leg.
It is also unsafe, since P is its third vertex.

The other face on PV cannot have R as its third vertex as well. Otherwise
the same argument makes RV shared. At the simple point V, Q,V,R lie on the
closing line of PV with V between Q and R. The faces opposite P on QV and
RV then have the same third vertex U, the nearest vertex on the other ray
of line PV. The lines QU, RU, and PV are three distinct lines through U.
U is different from P,Q,R, so this would be a fourth multiple point.

Hence every unsafe leg has exactly one such partner, and the pairing is
an involution without fixed points. The number of unsafe legs is even.
This assertion does not say that all internal legs pair: an internal leg
can be safe when its closing line's multiple point lies elsewhere.

## 6. Completing the charge estimate

If s<=5, then c<=7 and b<=a<=s give

    27-c-b-3s+m_D+R_0 >= 27-7-4s >= 0.

Suppose s=6. It suffices to obtain m_D+R_0 >= c+b-9.

If h=0, use the slightly stronger requirement m_D+R_0 >= a-2, since c<=7
and b<=a. For a<=2 this is automatic. For a=4, some point has two external
legs; a forced continuation gives credit at least 2. For a=5, two points
have two external legs; two distinct endpoint incidences give credit at
least 3, allowing a coincident chosen segment. For a=6, all three points
have two external legs; three incidences and at least two segments give
credit at least 5, exceeding the required 4.

For a=3, if a point has two external legs, one continuation gives enough
credit. Otherwise each point has one external leg and one internal leg.
The three internal legs cannot all be unsafe, by the pairing lemma. A point
with a safe internal leg then has two opposite safe legs, so again a forced
continuation gives credit at least 2, more than the required 1.

If h=1, attaining s=6 requires five legs: two at one connector endpoint,
one at the other, and two at the third point. The first two are internal,
so a<=3. If a<=2 there is nothing to prove. If a=3, the third point has two
external legs, forcing credit at least 2, sufficient even when c=7.

If h=2 and the points are collinear, s=6 requires two internal legs at
each end point and no leg at the middle: a=0, c=7. If noncollinear, the
incidence is triangular, c=6, and the external capacity rule gives a<=2.
In either case 27-c-a-18>=0 without any continuation credit.

If h=3, c=6 and a=0, so the same inequality is immediate.

This establishes (2) in every case and therefore the claimed upper bound.

## Audit and computational artifacts

The argument deliberately distinguishes internal legs from unsafe legs; treating
them as the same would be false for the path incidence pattern.

The cloud search retained an exact path configuration for which the weaker
external-only charge expression is -1. It is saved as
`analysis/out/three-triple-external-only-obstruction.json`. It is an obstruction
to that weaker proposed inequality, not a counterexample to the triangle bound.
The safe internal leg supplies the missing continuation credit in the proof.

`analysis/three_triple_checks.py` checks the sharing bound, local degree rules,
safe-leg continuations, unsafe-leg pairing in the stated case, and final charge
inequality independently with Fraction geometry. The initial local census's
131 saved records (128 distinct arrangements) all passed. The Runpod experiment
evaluated 45,084,777 candidates, with 39,155,364 valid connected-three-triple
arrangements. All eight ten-minute workers completed without a reported
73-triangle obstruction. All 1,154 retained records (1,044 distinct arrangements)
passed the independent checker, including the unsafe-leg pairing lemma and the
component charge inequality. An additional exact six-sector enumeration checked
all 144 admissible local states under the stated geometric premises.

Separately, 47,520 exact perturbations of the four two-triple 72 constructions
gave 46,598 valid connected-three-triple arrangements. The best counts in this
restricted family were 71 for the path and collinear types and 70 for the
triangle type. This is not evidence of an upper bound of 71.

The Runpod pod `5x7mtm15y2pp93` was deleted after result retrieval; a subsequent
get returned 404. The results are saved in
`analysis/out/runpod-three-triple-20261210.json`, with the independent verification
summary in the adjacent `.verified.json` file. These checks are nonexhaustive
and do not replace the geometric arguments above.
