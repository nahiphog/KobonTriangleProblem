# Bend cycles outside a core with two cycles remaining

Status: completed written lemma used in the four-cycle argument, with exact
structural checks. Not formalized or independently peer reviewed.

Let C be a connected set of triple points, D all their supporting lines, and
suppose the full component has incidence cycle rank exactly two larger than
the C,D incidence subgraph. Assume:

* Every outside point has connector degree at most two.
* Every core point has at most one connector to an outside point.
* No outside point on two D-lines has an actual connector to a core point.

Then the outside connector components are paths and triangles, and

    sum of bends in the outside paths + number of outside triangles <= 2.

An outside path's bends are counted using its full connector degree, including
its connectors to C. Thus an endpoint of the outside path can be a bend if it
also attaches to C.

## 1. Contracting the core preserves a bipartite quotient

Contract the connected C,D incidence subgraph to a root R and discard its
internal loops. The resulting connected multigraph H has cycle rank two.
Every edge leaving the contracted core came from a D-line to an outside point,
because all lines through C already belong to D. Consequently H is bipartite:
outside points form one part, and outside line vertices together with R form
the other. Distinct D-lines through an outside point give parallel root edges.
Keep those edges distinct.

At an outside connector bend, the intervening shared ray ends simply, since
another multiple endpoint would give connector degree three. The bend and its
two neighbors therefore form a three-point incidence triangle. Its three
sides join consecutive multiple points on their respective supporting lines.
This last condition includes the closing side and will be essential below.

Such a triangle cannot have two core point vertices: its outside center would
lie on two D-lines and have a core connector, contradicting the third premise.
If it has one core point, it becomes a simple four-cycle in H unless its
closing line is also in D. That exception again puts its outside bend center
on two D-lines with a core connector, so is excluded.

If all three point vertices are outside, and at most one of its line vertices
belongs to D, it becomes a simple six-cycle in H. If two line vertices belong
to D, they meet at an outside point X. The projected six-edge closed trail is
the union of a root-X two-cycle and a four-cycle through the other two outside
points. These two cycles exhaust H's cycle rank. If all three lines belong to
D, three independent two-cycles result, which is impossible.

## 2. The nonsimple projected triangle is harmless

Suppose a bend triangle projects to the two-cycle plus four-cycle just
described. No other cycle can use an edge outside this pair, since their cycle
rank already equals that of H. A projected bend triangle cannot be the
two-cycle alone. It cannot be the four-cycle alone either: lifting that cycle
to a three-point triangle with one core point would require a core intersection
of the two D-lines, whereas their intersection is the outside point X.

Thus any further bend triangle is the same actual three-point triangle.
If two outside points are its bend centers, all three of its connector edges
are present, giving an outside triangular connector component. Otherwise it
accounts for just one path bend. In both cases the claimed cost is one.

## 3. Three distinct simple projected bend cycles are impossible

It remains to consider projected bend triangles that are simple cycles of
length four or six. A cycle-rank-two multigraph has at most three distinct
simple cycles. If there are three, their union is a theta graph: three
internally disjoint paths between two branch vertices. Let their lengths be
a<=b<=c. For all three cycles to have length four or six, the possible triples
are exactly

    (2,2,2), (2,2,4), (1,3,3), (3,3,3).

Every four-cycle must contain R; without R it would say that two distinct
outside points lie on two distinct actual lines. The four possibilities are
excluded as follows.

### Path lengths (2,2,2)

All three cycles have length four, so R must be a common branch vertex, not an
internal vertex of one path. The other branch vertex is a line L, and the
three paths have outside point vertices A,B,E. Thus A,B,E all lie on L.
The three lifted incidence triangles require all three pairs AB,AE,BE to be
consecutive multiple points on L, which is impossible in a linear order.

### Path lengths (2,2,4)

The four-cycle made by the short paths contains R. If R is a line-type branch
vertex, write the short paths R-A-L and R-B-L and the long path R-X-M-Y-L.
For the two six-cycles to lift to actual triangles AXY and BXY, the D-lines
through A and X must coincide, and those through B and X must coincide.
Then A and B lie on both that D-line and L, impossible.

The other possibility is that R is internal to a short path between point-type
branch vertices A,B. The other short path goes through a genuine line L, and
the long path goes through a third outside point X. The six-cycle using R
requires A and B to lie on one D-line. The other short path already places
them on L, again impossible. R cannot be internal to the long path because
the four-cycle would then omit R.

### Path lengths (1,3,3)

Both four-cycles must contain R, so the direct edge joins an outside point X
to R. Write the longer paths X-M-A-R and X-N-B-R. The six-cycle requires A
and B to lie on the same D-line L. The two four-cycles lift to triangles XAP
and XBQ, with P,Q core intersections of L and the D-line through X. Thus
P=Q. The three triangles require all pairs PA,PB,AB to be consecutive multiple
points on L, impossible.

### Path lengths (3,3,3)

Write the branch vertices X (point-type) and L (line-type), with paths
X-M_i-A_i-L. If L is an actual line, all three A_i lie on it. If L=R, lifting
all three six-cycles requires their D-lines to coincide, so the A_i again lie
on one actual line. If R is one of the M_i, the lifted six-cycles simply require
the corresponding spoke X,A_i to lie on its actual D-line. In every case the
three triangles require all three pairs among A_1,A_2,A_3 to be consecutive
multiple points on their common line. This is impossible.

Hence H contains at most two distinct projected bend triangles.

## 4. Distinct cycles count paths and triangular components

Two outside bend centers giving the same actual incidence triangle force all
three connector edges of that triangle. If its third point were in C, that
core point would have two outside connectors, contrary to the second premise.
Thus repeated bend centers form one entirely outside triangular component.
Otherwise each path bend corresponds to a distinct triangle.

A longer outside connector cycle has at least three noncollinear bends. Their
consecutive-neighbor triples are distinct, so it would supply at least three
distinct projected bend triangles, already excluded. This proves the asserted
path/triangle structure and cost bound.

The argument is combinatorial except for the linear order of multiple points
on a supporting line. It applies to the exact wiring-word tests as well as
straight-line arrangements. It does not assume that every incidence cycle is
visible in the shared-connector graph.
