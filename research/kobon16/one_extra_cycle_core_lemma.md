# A verified core with one additional incidence cycle

Status: written reduction lemma with exact structural checks in the three- and
four-cycle audits; not formalized or independently peer reviewed.

Let C be a connected core of triple points, D its supporting lines, and suppose
every point of C has an actual shared connector to another point of C. Suppose
the full component has incidence cycle rank exactly one greater than C.
Assume the finite zero-or-one-virtual-leg inequality is verified for C and for
every possible one-point enlargement C+X with X on two D-lines. Then the full
component has nonnegative charge.

## 1. Enlarge whenever a directly connected outside point lies on two core lines

If an outside point X has a connector to C and lies on two D-lines, its third
line must be new: three D-lines would add two cycles, exceeding the available
one. Adjoining X therefore makes a cycle-saturated core. Its internal
connector supports X, and all old core points retain their internal connectors.
The saturated-core attachment lemma and the assumed finite premise apply.
Assume henceforth that no such X exists.

## 2. Outside connector degree is at most two

Any triple point with at least three connector neighbors contains a four-point
incidence subconfiguration of rank at least two, using the center and three
neighbors. For three or four consecutive shared rays, choose three successive
multiple anchors; the two closing sides give two cycles. When all six rays are
shared, consecutive multiple anchors are joined by a closing side, possibly
through one simple far vertex. Three successive anchors again give two cycles;
three alternating anchors give the full closing triangle and three cycles.
Adjacent simple far vertices cannot both be shared-leg endpoints, so no gap
has two simple anchors. Collinear mergers of consecutive closing sides preserve
these rank bounds, as in the bicyclic local-star argument.

Apply this at an outside center X. Its rank-at-least-two four-point core can
add at most one cycle to C, so its incidence intersection with C contains a
cycle. At least three point vertices are needed for an incidence cycle. As X
is outside, all three chosen neighbors must be in C. Their three connector
rays occupy at least two D-lines, giving the enlargement of section 1.
Thus no outside point has connector degree three or more.

## 3. Core attachments have the usual virtual form

An outside connector at P in C must be opposite every internal core connector.
For adjacent rays, the triangular closing side places its outside neighbor on
a second D-line. With a one-ray gap, a simple intervening endpoint gives the
same conclusion. An intervening core point again supplies an adjacent pair.

If the intervening endpoint is outside, P and the three connector neighbors
make a rank-two four-point subconfiguration meeting C in only P and the
internal neighbor. Its intersection with C is acyclic, so its union adds at
least two cycles, impossible. If another chosen neighbor is in C, an adjacent
core/outside pair instead gives the enlargement already handled.

An external-to-D shared leg obeys the same opposite-ray rule. Consequently
there is at most one virtual object at each core point, and it destroys the
usual four core sectors. This proves the premise needed to apply the finite
core inequality to the surviving actual internal edges.

## 4. The quotient has only one outside bend cycle

Contract the connected core incidence graph. The quotient is bipartite with
outside points on one side and outside lines plus the contracted root on the
other, and has cycle rank one. An outside bend supplies a three-point incidence
triangle. Its projection is a simple four- or six-cycle; a projection that
splits into two cycles would exceed the available rank.

All outside bends therefore use the same projected cycle and the same actual
triangle. Two bend centers force its three connector edges. If one vertex is
in C, that core point would have two outside connectors, excluded by section 3.
Otherwise it is an entirely outside triangular connector component. Thus there
is either at most one outside path bend, or one outside triangle and no path
bends. Longer outside connector cycles are impossible.

## 5. Charge accounting

If r points lie outside C, the constant term 9t-c is the core constant plus
7r+1. Apply the finite inequality to the core, charging four per virtual object.
Genuine legs cost at most four. Straight attached paths are paid as in the
saturated-core lemma. For a one-bend outside path, zero attachments give charge
at least one; one attachment gives at least -2; two attachments give at least
-5. One or two virtual charges of four pay the latter cases.

Outside triangles contribute at least three. Unattached isolated points have
nonnegative charge except the -1 from two external legs; their continuation
credits pay that deficit. The core premise used no opposite-pair credit.
The extra constant +1 remains nonnegative. Summing proves the assertion.
