# Combining two bicyclic four-point cores

Status: written reduction lemma, with exact accounting checks. Not formalized
or independently peer reviewed.

Let a connected triple-point component have incidence cycle rank four. Suppose
it contains two four-point cores C1,C2, each of rank two on seven supporting
lines D1,D2, each internally supported by actual shared connectors. Assume
|C1 intersection C2|<=1 and their union has total cycle rank four, counting
disconnected components in the usual way. Then the full component has
nonnegative charge 9t-c-3s-a+K.

## 1. The incidence intersection is tightly constrained

If the cores have one common point P, their three lines through P belong to
both D1 and D2. Their intersection is precisely this pencil: another shared
line would be a disconnected component of the intersection, adding an extra
cycle to the union. Thus their union has seven points and eleven lines.

If their point sets are disjoint, they share at most one supporting line.
Their incidence union is either connected through that line or has two
components. In either case its total cycle space is the direct sum of the
two rank-two cycle spaces.

The full component has no additional cycles. Its cycle space is supported
entirely on the selected union, so an incidence triangle with outside edges
is impossible. A three-point incidence triangle contained in the union cannot
span both point sets either: a point exclusive to one core would have to lie
on two lines of the other core. Those lines would belong to D1 intersection D2,
which is at most one line, or the pencil whose only common intersection is P.

Longer simple cycles can span both cores by combining their cycle spaces;
the argument does not exclude those. It only excludes the three-point cycles
forced by nonopposite shared connectors. Consequently outside connector bends
are impossible, and an outside connector at a selected core point must be
opposite every internal connector of that core. If an intervening ray ends
multiply, its two forced triangles give the same contradiction. A shared leg
closing outside that core obeys the same local rule. Hence there is at most
one virtual object at each core point, destroying the usual four core sectors.

In the shared-point case, internal connectors from the two cores at P must
be opposite: a nonopposite pair would create a forbidden three-point incidence
triangle spanning both cores. There is exactly one from each core. Their two opposite connectors
exclude any further connector or leg at P.

## 2. Apply the two finite core inequalities

For i=1,2 let Ji be actual shared edges whose two faces use only Di, and let vi
count the virtual objects at Ci. The completed seven-line finite premise gives

    Bi = 29-3|Ji|-4vi >= 0.

The Ji sets are disjoint. In the shared-point case their line intersection is
only a pencil, which has no triangle; in the disjoint-point case it contains
at most one line. No shared edge can have both its faces supported in either
of those intersections.

A genuine shared leg at a selected point costs at most four, including its
externality penalty. It is paid by its virtual charge whenever it is not
already in a Ji. A connector between distinct selected cores is either already
in a Ji or is charged virtually at both ends; eight pays its actual sharing
cost three. Any additional virtual charge for an edge already in a Ji is a
nonnegative surplus.

If the cores share P, the two opposite connectors at P are each internal to
one core and virtual for the other. They therefore supply a surplus of eight.
This pays the six-unit loss in the constant term caused by counting P twice:

    (9*7-11) - 2*(9*4-7) = -6.

If the cores have disjoint point sets, the full rank-four constant term before
outside points is 7*8+3=59, compared with 29+29=58. Thus there is a surplus
of one, whether the selected incidence union is connected or has two components.

## 3. Outside points and attachments

Let r be the number of points outside the selected union. The full constant
term increases by 7r. Outside connector components are straight paths or
isolated points. A path with k attachments to selected core points has k<=2.
It receives four per attachment from the virtual core charges.

The straight-path estimates from `saturated_core_attachments.md` show that
this pays every attached path. A nontrivial unattached straight path has charge
at least one. An isolated point has nonnegative charge except when it has two
external shared legs; then its -1 is paid by the opposite-leg continuation
credit. No such credit was used by either finite core inequality.

The shared point P cannot be an attachment point because its two internal
connectors are opposite. Hence attachments are counted once, and the core
surplus of eight at P is not also used to pay an outside path.

Adding B1,B2, the overlap correction, all outside increments, and the
continuation credits proves the local inequality. The checker
`analysis/quad_accounting.py` verifies this equality edge by edge, including
the mandatory surplus at a common point.
