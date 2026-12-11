# Triple-point components with three incidence cycles

Date: 2026-12-11 (Kuala Lumpur). Status: completed written computer-assisted
argument with exact structural audits. This is not formal verification or
independent peer review.

## Statement and finite premises

For a connected triple-point component with incidence cycle rank beta=3,
c=2t-2. The required local inequality is

    9t-c-3s-a+K = 7t+2-3s-a+K >= 0.                 (1)

All terminology and the global assembly are as in the tree-component note.
The finite premises used here are the completed four-point cores on six or
seven lines, and five-point cores on eight lines. In particular they imply

    9|C|-|D|-3J-4v >= 0                           (2)

for zero or one virtual external leg at each point of the selected core C,
where D is its supporting-line set. No opposite-pair credit is used in (2).

The cycle-saturated-core attachment lemma in `saturated_core_attachments.md`
will be used when C already has cycle rank three and every point of C has an
actual shared connector to another point of C.

## 1. Dense local configurations give saturated cores

Let G be the actual shared-connector graph. The six-sector rules give the
following configurations, with cycle counts justified as in the bicyclic note.

* A vertex with four connector rays and not all six rays shared has four
  consecutive shared rays. Its four multiple neighbors and three consecutive
  closing sides give a five-point core of cycle rank at least three.
* If all six rays are shared and at least four far vertices are multiple,
  suppressing the simple far vertices gives a closing cycle on at least four
  multiple vertices. Its cycle rank together with the central pencil is at
  least four. This cannot occur here.
* Three connectors with all six rays shared have alternating simple legs.
  Their three multiple neighbors surround the center and are noncollinear.
  The four points form the six-line K4 core of cycle rank three.

In the first case total rank three makes the five-point core's rank exactly
three, hence it has eight supporting lines. In both possible cases every core
point is joined to the center by an actual connector. The saturated-core lemma
and (2) therefore prove (1). This also excludes connector degree above four.

In the remaining discussion G has maximum degree three; every degree-three
point has at most one shared leg. Its center and three connector neighbors
form a connected four-point core of cycle rank at least two.

## 2. If G has maximum degree two

Add a chord across every noncollinear bend. Such a chord joins consecutive
multiple points on its supporting line: the intervening ray at the bend must
end simply, since otherwise connector degree would be three. Physical-line
edge classes are forests, so replacing them by incidence stars cannot lower
cycle rank. The augmented graph has cycle rank at most three.

A connector cycle of length at least five already contributes at least four
cycles after its bend chords, so is excluded. A four-cycle contributes three
and gives a four-point, six-line saturated core. A three-bend path on exactly
five points likewise contributes three and gives a five-point, eight-line
saturated core. All these core points have internal connectors, so (2) and the
attachment lemma apply.

Otherwise the connector components are paths and triangles. The sum of path
bends plus triangular cycles is at most three. For a component H put

    Q_H=7|H|-3s_H-a_H.

Straight and one-bend paths have Q_H>=1; triangular cycles have Q_H>=3.
Two-bend paths have Q_H>=-1, as proved in the bicyclic note. A remaining
three-bend path has at least six vertices. On six vertices, three of the four
internal vertices are bends, so at least one endpoint is adjacent to a bend.
Its leg penalty is at most four rather than six. Consequently

    Q_H >= 4*6+3-12-18+2 = -1.

With at least seven vertices the estimate 4|H|+3-12-18>=1 suffices. There
can be at most one path with two or more bends. Thus the final +2 in (1)
pays for every negative nontrivial connector component. Isolated points have
nonnegative charge except those with two external legs, whose -1 charges are
paid by their continuation credits. This proves (1) in this case.

## 3. Start from a degree-three four-point core

Let C consist of a degree-three center and its three connector neighbors.
If C has rank three, it is already covered by the saturated-core lemma.
Otherwise it has rank two, |C|=4, and |D|=7. There is only one incidence cycle
left outside this core. The graph obtained by contracting its connected
incidence subgraph has cycle rank one.

The following enlargement rule will be used repeatedly. If an outside point X
has an actual connector to C and lies on at least two D-lines, adjoining X to C
adds at least one cycle. Total rank three makes it exactly one: X lies on exactly
two D-lines and its third line is new. The enlarged core has five points and
eight lines, is cycle-saturated, and all its points have internal connectors.
It is therefore covered by (2) and the attachment lemma.

Assume no such enlargement is available.

### Outside connector degree is at most two

An outside degree-three vertex X and its three connector neighbors make another
rank-at-least-two four-point core. The all-six-shared case was already handled.
If this new core has rank three, it is itself a saturated core. Otherwise both
four-point incidence subgraphs have rank two. Their union has rank at most three,
so their intersection contains a cycle: for connected graphs A,B,

    beta(A union B)=beta(A)+beta(B)-beta(A intersection B)
                   +components(A intersection B)-1.

A point-line incidence cycle needs at least three point vertices, since two
distinct points cannot share two lines. The new center X is outside C; hence
all three of its neighbors must belong to C. Its three connector rays occupy
at least two supporting lines, both in D. The enlargement rule applies,
contradiction. Higher outside degree was handled in section 1. Thus outside
connector degree is at most two.

### Each core point has at most one outside object

Every point P in C has an internal core connector. Suppose it also has an
outside connector not opposite an internal one. Adjacent connector rays give
a closing line joining their far neighbors, putting an outside neighbor onto
a second D-line. For a one-ray gap, the intervening ray is shared. A simple
far vertex gives the same closing-line conclusion. If that vertex is another
core point, an adjacent pair again gives the conclusion.

The remaining possibility is a third connector to a second outside point.
The four-point star at P then meets the original core in only P and the chosen
internal neighbor (or else already has an adjacent core/outside pair). Two
rank-two stars with an acyclic intersection would have union rank at least four,
which is impossible. A rank-three star is handled directly. Thus either the
enlargement rule applies or the outside connector is opposite every internal
core connector.

A shared leg closing outside D obeys the same opposite-ray rule: the local
closing-line argument forbids a nonopposite internal connector. Hence at each
core point there is at most one virtual outside object, either an external-to-D
leg or the initial connector of an outside path. Opposite connectors exclude
any further legs. The four-sector deletion premise for (2) therefore holds.

### Outside paths have at most one bend in total, or form one triangle

Each outside bend has degree two. Its two connector neighbors and its closing
line give a simple three-point incidence cycle. After contracting the core,
this cycle uses outside edges and is the unique cycle in the rank-one quotient.
Thus any two outside bends have the same outside point vertices in their
incidence triangles.

If that common set has one point, it is joined to two core points on two
D-lines and the enlargement rule applies. If it has two points X,Y, two bend
centers force the connector triangle PXY with P in C. The common incidence
lines determine the same P in both triangles (distinct D-lines have a unique
intersection). But P would then have two outside connectors, contrary to the
previous paragraph. If it has three points, two bend centers close the same
three-edge connector triangle entirely outside C. These vertices have degree
two and cannot attach elsewhere in G.

Therefore either all outside paths together have at most one bend, or there
is one outside triangular connector component and all other outside paths
are straight. No longer outside connector cycle is possible in the rank-one
quotient. This reasoning concerns actual shared connectors; unused incidence
cycles do not have to appear in G.

## 4. Charge the outside parts

Use (2) for the four-point seven-line core. If r points are outside, then
c=7+2r-1, so the full constant term is the core constant plus 7r+1.
Each genuine virtual leg is paid by its cost four exactly as in the saturated
attachment lemma. For an outside path H with r_H vertices and k attachments
to C, its increment is

    Q_H=7r_H-3(r_H-1+k+l_H)-a_H.

There are k virtual costs of four already paid in (2). Straight paths obey the
attachment lemma. For a path with one bend:

* k=0: Q_H>=1 by the one-bend path lemma.
* k=1: r_H>=2. The bend and free endpoint cost at most twelve in leg penalties,
  so Q_H>=4r_H-12. When r_H=2 the free endpoint is adjacent to the bend and
  its penalty drops by two, giving Q_H>=-2. For r_H>=3 the bound is nonnegative.
* k=2: there are no free endpoint leg penalties; the bend costs at most six,
  giving Q_H>=4r_H-9>=-5. The two virtual charges supply eight.

Thus every attached path is paid. An outside triangular connector component
has Q_H>=3. Unattached isolated points are handled by the usual opposite-leg
continuation credit; none of that credit was used in (2). The extra constant
+1 is nonnegative. Summing proves (1).

## Audit status and scope

The proof was tested by `tricyclic_accounting.py`. It checks the selected
core, virtual-object counts and directions, outside path structure, and exact
charge decomposition. It does not infer validity merely from T<=72.
The finite premises remain the exhaustive four/five-point computations.
The separate ten-line six-point Runpod enumeration is a further test of this
argument, not a premise for the reduction above.

The audit passed all 680,688 eight-line/five-point words and 95 distinct
retained ten-line/six-point extrema. Of the 680,783 words, 581,534 used direct
path accounting, 31,242 used a five-point saturated core, 1,351 used a four-point
saturated core, and 66,656 used the four-point core with one remaining cycle.
The stricter audit verifies virtual-ray directions as well as the decomposition.

Separately, 1,786 exact geometric examples passed, with components up to nine
points. A targeted attachment test passed 3,704 further examples; 3,439 used
the one-remaining-cycle branch. These tests support the implementation and
expose proof premises to checks; the universal statement rests on the argument
above and its exhaustive finite premises.

Component assembly therefore extends the written bound T<=72 to components of
cycle rank three, including ones with more than five triple points. It does not
address arbitrary larger cycle rank or arbitrary linked mixtures of
higher-multiplicity points.
