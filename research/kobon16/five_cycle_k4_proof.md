# Five-cycle components containing a supported K4 core

Status: completed written reduction with exact structural audits; not formally
verified or independently peer reviewed. This is not a claim about every
five-cycle component or the unrestricted sixteen-line problem.

Let a connected component of triple points have incidence cycle rank five.
Suppose it contains four points C on six supporting lines D, and every point
of C has an actual shared connector to another point of C. Then the component
has nonnegative charge

    9t-c-3s-a+K = 7t+4-3s-a+K >= 0.

Here s counts shared segments on component lines, a counts shared legs closing
outside the component, and K is the usual unused-continuation credit. The
eligible-line assembly and its qualifications are unchanged.

## 1. The selected core and its small enlargements

Four triple points on six lines form the complete quadrilateral incidence
pattern: each pair of points has its own supporting line. Its incidence rank
is three. There is no unselected triple on D. Each D-line already meets four
other D-lines at its two selected triple points, leaving only one other line
available; an additional triple would require two.

If an outside point X on at least two D-lines has a shared connector to C,
adjoin it. Two D-lines give a five-point core of rank four on seven lines.
The one-extra-cycle lemma applies: every one-point enlargement on two of its
lines has six points and eight lines, covered by the completed finite catalog.
Three D-lines would give a fifth triple on the original six lines, already
excluded. Every selected point in the enlargement remains internally supported.
Hence assume no such X exists.

## 2. An outside branch gives a second small core

At any triple point with at least three shared connectors, three connector
neighbors can be chosen so that the center and those neighbors form a
four-point incidence core of rank at least two. To see this, mark the six
triangular sectors. If not all six are present, three or more shared rays
belong to a consecutive run of three or four rays. Consecutive selected
connector neighbors are joined either by a triangular sector or by the closing
line of an intervening shared leg. These supply two closing links. If all six
sectors are present, suppress the simple leg endpoints in their closing
polygon and choose three successive multiple neighbors. Again two closing
links remain. The physical-line edge classes are forests, so replacing their
segments by line-vertex incidences preserves these two independent cycles.

Let C' be such a star at an outside branch point. A four-point triple core has
rank at most three. If C' meets C in at least three points, its outside center
has three connector neighbors in C and lies on at least two D-lines, handled
in section 1.

If the intersection has at most two points, its incidence graph is acyclic.
Rank additivity forces C' to have rank exactly two: rank three would give a
union of rank at least six. With two common points, the union is connected
and has rank five, six points, and eight supporting lines. This is a finite
saturated core, handled by the completed catalog and saturated-core lemma.

With at most one common point, the rank-three and rank-two cores together
exhaust all five cycles. The two-core argument of
`two_bicyclic_cores_lemma.md` applies with constants 30 and 29 instead of 29
and 29. Its incidence-intersection and no-spanning-triangle arguments depend
on saturation and the intersection pattern, not on equality of the two ranks.

For clarity, with a common point the line intersection is precisely its
three-line pencil. The two opposite internal connectors each give four units
of surplus when viewed virtually by the other core. This pays the overlap loss

    (7*7+4) - (30+29) = -6.

With disjoint point sets, the line intersection has at most one line. The
constant surplus is

    (7*8+4) - (30+29) = 1.

The internal shared-edge sets are disjoint, all remaining connector paths are
straight, and attachment charges and isolated-point continuation credits are
exactly those in the two-core lemma. Thus this case has nonnegative charge.
We may now assume every outside point has connector degree at most two.

## 3. Nonopposite attachments reduce to six finite points

Consider an outside connector PX at a core point P and an internal connector
PQ. If the rays are adjacent, the triangular sector puts X on the D-line QX,
so section 1 applies. If one ray intervenes and ends simply, its closing line
contains Q and X, with the same consequence.

If the intervening ray ends at another outside multiple point Y, the star
P,Q,X,Y has rank at least two and shares exactly P,Q with C. The preceding
rank argument makes their six-point union a saturated rank-five, eight-line
core. An intervening core point instead gives an adjacent core/outside pair
and section 1 applies.

Consequently every remaining outside connector is opposite every internal
connector at its core endpoint. A shared leg closing outside D obeys the same
opposite-ray rule by the local closing-line argument. Thus each core point has
at most one virtual object, deleting four core sectors.

The completed four-point/six-line finite premise gives

    30 - 3J - 4v >= 0,

where J counts actual shared edges supported entirely by D and v counts these
virtual objects. There is no extra-triple restriction issue, by section 1.

## 4. The two remaining cycles pay the outside paths

The hypotheses of `two_cycle_bend_lemma.md` now hold: outside connector degree
at most two, at most one outside connector at each core point, and no outside
point on two D-lines connected to C. The total outside path-bend/triangle cost
is at most two.

If r points lie outside C, the total constant is 30+7r+2. The outside-path
estimates in section 6 of `quadracyclic_components_proof.md` apply unchanged.
Two-bend paths without attachments have deficit at most one, paid by the extra
two units. One or two attachments provide four or eight virtual units and pay
their respective deficits. Triangles and other nontrivial unattached paths
are nonnegative. Isolated points with two external legs use their own unused
continuation credits, which the core inequality has not spent.

Adding these inequalities proves the claimed charge bound.

## Audit scope

`analysis/penta_k4_accounting.py` checks the exact charge decomposition and
all attachment directions on supplied arrangements. It tests finite saturated
cores, one-extra-cycle enlargements, the original K4 with two cycles remaining,
and the mixed-rank two-core case. `analysis/penta_k4_checks.py` applies it to
independently generated wiring words. These tests are regression evidence;
the general claim rests on the written reductions and finite premises above.

Among 50,000 independently generated words, 194 had a supported K4 and all
passed: 164 used the core with two remaining cycles, 25 used two cores sharing
one point, and five used disjoint point sets. A separate rational-coordinate
suite supplied 139 qualifying sixteen-line examples, including clean lines;
all passed the charge and eligible-line checks. The five retained branch
fixtures passed independent planar-face or integer-side verification.

The complete 86,080-word eight-line/six-triple catalog had no supported K4,
so that additional census supplies no positive structural test instances.
