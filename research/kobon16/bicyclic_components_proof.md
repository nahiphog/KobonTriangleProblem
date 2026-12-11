# Triple-point components with two incidence cycles

Date: 2026-12-11 (Kuala Lumpur). Status: completed written computer-assisted
argument with exact regression checks; not formally verified or independently
peer reviewed. This uses the completed seven-line finite-core inequality.

## Target and terminology

Let a connected component have t triple points, c supporting lines, and
bipartite incidence cycle rank beta=2t-c+1=2. Thus c=2t-1, and its target is

    9t-c-3s-a+K = 7t+1-3s-a+K >= 0.             (1)

External means external to this whole component. K counts unused continuation
segments and unchargeable endpoint incidences, as in the tree-component proof.
Write G for the graph of shared connectors on its multiple points.

## 1. Local configurations consume incidence cycles

At a triple point, shared-ray counts can be 0,1,2,3,4,6. Two adjacent shared
rays cannot both have simple far endpoints. These follow from the six-sector
description and the simple-leg lemma.

Connector degree at least four requires incidence cycle rank at least three.
If there are four shared rays, they are consecutive, all are connectors, and
their three intervening triangular sectors join four multiple neighbors by
a three-edge path of closing lines. Together with the lines through the center,
this contributes three incidence cycles. Merging consecutive closing edges
onto one line preserves this count; a closing line cannot contain opposite
neighbors, since it would then pass through the center.

Otherwise all six rays are shared. Suppress each simple leg endpoint in the
cycle of six closing sides; its two closing sides lie on the same line. With
d>=4 multiple endpoints this leaves a cycle on d multiple neighbors. A closing
line cannot contain the entire cycle, since there is an opposite pair among
the neighbors. Each closing-line class is a forest, so joining these neighbors
to the center's pencil contributes at least d incidence cycles. In particular
beta>=3. Thus G has maximum degree three in the present case.

A degree-three point cannot have all six rays shared either: its three simple
legs would alternate with the connectors. The three multiple neighbors cannot
be collinear (their alternating rays are not in one open half-plane), and the
three closing lines form an incidence triangle around the center, of cycle
rank three. Consequently a degree-three point has at most one simple leg.

Its three connector rays are either consecutive, or include an opposite pair.
The forced triangular sectors then give a connected four-point configuration
of incidence cycle rank at least two: diamond incidence, or three collinear
points joined to a fourth by all three spokes. In the consecutive-ray case the
two closing lines may coincide, which gives the latter type. Including all
supporting lines of these four triple points gives exactly seven lines, since
the whole component has cycle rank only two. This four-point subconfiguration
already contains the entire cycle space of the component.

## 2. The case with no degree-three connector vertex

G is a disjoint union of paths, cycles, and isolated points. At a noncollinear
bend, the intervening nearest vertex must be simple: a multiple vertex would
give a third connector. The two neighbors of the bend are therefore joined
by a closing line, either directly across a triangular sector or through one
simple intermediate vertex. In either case no multiple point lies between
the two neighbors on that closing line.

Add this chord for each bend to the ordinary graph G. Connectors and these
chords join consecutive multiple points on their physical supporting lines.
Thus the edges assigned to any one physical line form a forest (a subset of
the linear order of its multiple points). Replacing each such forest component
by a line-vertex star preserves graph cycle rank. Identifying stars belonging
to the same physical line, and adding the remaining incidence graph, cannot
decrease it. Hence the augmented graph's cycle rank is at most beta=2.

A path with b bends adds b distinct chords, so it consumes b cycles. A
triangular connector cycle consumes one. A four-vertex connector cycle has at
least three bends and hence both diagonal chords, consuming at least three
cycles; a longer connector cycle has at least three distinct bend chords and
consumes at least four. Therefore every connector cycle is triangular, and

    sum_path b + number_of_triangular_cycles <= 2.             (2)

Allocate Q=7r-3s_H-a_H to each connected part H of G, including its legs.
Straight paths contribute at least 1, one-bend paths at least 1, and triangular
cycles at least 3, by the tree and unicyclic proofs. The triangular-cycle
leg exclusion still holds if an outer intersection is another multiple point:
the corresponding edges cannot be shared without increasing connector degree
to three, so they are absent from its leg candidates.

A two-bend path has r>=4. For r=4 both endpoints are adjacent to a bend and
have at most one leg each. The two bends have at most two internal legs each,
so s_H<=9,a_H<=2 and Q>=28-27-2=-1. For r>=5, endpoint penalties 3l+a are at
most 6 each and bend penalties at most 6 each, giving

    Q >= 7r-3(r-1)-24 = 4r-21 >= -1.

By (2), at most one such path occurs. Isolated points have nonnegative Q except
those with two external legs, which contribute -1 each. Their opposite-leg
continuations provide at least one credit each (indeed d+ceil(d/2) in total).
The final +1 in (1) offsets the possible two-bend path. This proves (1) here.

## 3. A degree-three vertex reduces the problem to a seven-line core

Choose such a vertex O and its three multiple connector neighbors. Let C be
these four points and D their seven supporting lines. Restricting the arrangement
to D gives a core with exactly these four triple points. There is no other
multiple point on two D-lines, since that would add a cycle to the already
bicyclic core. The rest of the incidence component consists of trees attached
to core line-vertices.

An outside point cannot be a noncollinear bend or have connector degree three:
the corresponding local incidence cycle would pass outside the core. Likewise
an outside connector at a core point must be opposite every connector from that
point to another core point. Since the chosen star spans C, such a connector
is possible only at a core leaf, opposite its connector toward O. Its continuation
away from the core is a straight connector path with r>=1 outside vertices.
It cannot return to another core point: on its line the other core connector
endpoints lie toward O, not beyond that leaf away from O.

At each core point record at most one **virtual external leg**:

* a genuine shared leg whose closing line lies outside D; or
* the first connector of an outside straight path attached there.

These occur opposite the existing core connector. The first alternative is
bounded by the usual closing-line rule. For the second, its two triangular
faces use the two new lines at the outside triple point. Together they cut the
three core rays centered on that connector before their first core vertices.
Thus both alternatives destroy the same four core triangular sectors as a
single external leg in the finite-core relaxation.

No point has two virtual legs. Two outside connectors would have to be opposite
the same core connector, impossible. An outside connector together with the
core connector leaves no legs, since they are opposite. Two outside-closing
legs would force an additional outside connector or contradict the same local
closing-line rule.

Let v be the number of virtual legs and J the number of actual shared edges
whose two faces use only D-lines. Such edges are surviving core shared edges.
The audited seven-line finite check, restricted to zero or one external choice
at each point, has no double-leg continuation term and gives

    36-7-3J-4v >= 0.                            (3)

## 4. Paying for the outside parts

A genuine leg represented virtually costs at most 4 in the full charge: 3 for
sharing and at most 1 for externality to the whole component. Its virtual cost
in (3) is exactly 4, so the replacement is conservative.

A straight attached path with r outside vertices has r new connectors, no legs
at its internal vertices, and endpoint penalty at most 6. Its entire additional
contribution to 7t-3s-a is at least

    7r-3r-6 = 4r-6 >= -2.

The virtual cost -4 therefore pays for it with at least two units to spare.
Other outside connector paths are unattached and contribute at least 1. Outside
isolated points contribute at least zero except those with two external legs;
their unused continuations offset their -1 contributions. These credits are
not needed in (3), which used no opposite external pair.

Combining (3) with these outside contributions proves (1). No auxiliary
eligible line is required for a bicyclic component. Its credits are supported
outside the eligible family chosen for other components, so the global assembly
from the tree proof applies.

## Scope and exact checks

The finite premise is the completed c=7 four-triple core check, not the random
Runpod search. The nine-line/five-triple exhaustive Runpod experiment supplies
an additional check on a larger bicyclic subclass: all 330,113,934 connected
nine-line/five-triple cores passed, with independent coverage counts on every
shard. `analysis/bicyclic_checks.py` also passed 3,109 exact geometric examples,
including components with eight triple points. Of these, 2,462 used the path
argument and 647 used the seven-line core with outside attachments. The checker
verifies the virtual-leg count and the exact charge decomposition, not merely
the final triangle inequality.
