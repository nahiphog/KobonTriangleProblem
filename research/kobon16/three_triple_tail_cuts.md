# External continuations as necessary search cuts

Retain the hypotheses of the three-linked-triple-point theorem. Let a be the
number of external shared legs. Let K count those whose simple far endpoint
has a bounded continuation away from its triple point, and H the number of
distinct dirty host lines carrying those continuations.

Each continuation is unused. Its far-endpoint incidence is unchargeable by
the perfect-clean-line endpoint argument. Distinct external legs have distinct
simple endpoints, as proved in `three_linked_triples_proof.md`. Consequently

    R >= K,       m_D >= H,       m_D >= ceil(K/2).

Together with b<=a, the repaired endpoint inequality gives two universal
inequalities for this class:

    3m >= 16-c-a+K+H,
    3m >= 16-c-a+K+ceil(K/2).

If T>=72, then m<=s-1, so necessarily

    3s+a-K-H >= 19-c,
    6s+2a-3K >= 38-2c.

The second inequality is exactly the integer form of the ceiling constraint.
These cuts do not by themselves prove a stronger bound. They retain geometric
information lost when all continuation credits were discarded.

In the determinant model a leg is terminal when every other host intersection
is strictly on the triple point's side of its clean closing line. The tail bit
is the conjunction of shared-leg presence and failure of this terminal test.
`analysis/three_tail_sat.py` defines these bits equivalently and uses weighted
Boolean sums for the two inequalities. Only an independently verified complete
UNSAT certificate could turn such a search into a proof.

## Stronger version: all safe legs

The same inequalities hold when K and H include internal safe legs as well.
A safe leg has simple third vertices in both incident triangles.

Distinct safe legs have distinct simple far endpoints. If PV and QV had
different hosts through a common simple V, then Q, the nearest vertex on
the other host, would be a multiple third vertex of a face on PV. That leg
would be unsafe. If the hosts coincide, P and Q are on opposite sides of V.
Choose the nearest vertex X on either ray of V's other line. Sharing both
PV and QV forces triangles PVX and QVX. The three distinct lines PX,QX,VX
meet at X, contradicting its simplicity. The same leg cannot be counted twice
because its other endpoint is simple.

Every bounded continuation of a safe leg is unused, and V is interior on both
of its lines. Its incidence is therefore unchargeable, independently of whether
the closing line is clean. This proves R>=K and the same dirty-segment bounds
for the larger safe-leg set. The quantity a still counts only external legs.

The exact geometric audit checked 1,304 arrangements, 2,664 safe legs (including
259 internal safe legs), and 2,578 safe-tail incidences. Every distinctness and
credit check passed. In the SAT encoding, a leg is safe exactly when it is
shared and no incident triangular face has a multiple third vertex.

## Pairing unused continuations

Two safe legs at a triple point must have opposite centers. Otherwise their
three-ray blocks overlap. A simple overlapping vertex forces their closing
lines to coincide, which would meet a supporting line twice. A multiple
overlapping vertex would be a third vertex of a leg's face, contradicting safety.
Adjacent centers are excluded by the same closing-line argument. Thus there
are at most two safe legs at a point, and two have a common host.

If two safe-tail incidences use the same unused segment, their triple points
are distinct and lie on opposite sides of that segment on the common host.
Between the triple points the order is P,V,W,Q: the shared legs are PV and
WQ and the unused segment is VW. Associate this pairing to the edge PQ.
There is at most one such pairing for a given pair of points.

Two pairing edges sharing a triple point must be collinear there, since the
two safe legs have the same host. With three noncollinear triple points,
there can therefore be at most one pairing. With three collinear points,
only consecutive points can pair, so there are at most two pairings. Write
p_max=1 for path/triangle incidence and p_max=2 for collinear incidence.
Since every unused segment has two endpoints,

    m_D >= K-p_max,
    3s+a-2K >= 19-c-p_max             when T>=72.

This is an additional necessary inequality, stronger than the ceiling bound
in several high-sharing cases. In particular, if all shared segments are safe
legs and all have bounded continuations, then T<=71 when s<=4; for the
noncollinear types the same conditional bound holds when s=5. It does not
settle configurations with terminal legs, unsafe legs, or connectors, or the
remaining six-leg cases.

The three published 71 constructions each have exactly four shared segments,
all external safe legs with bounded continuations. They therefore attain this
conditional bound in all three incidence types. The exact check is saved in
`analysis/out/conditional71-sharpness.json`. This is a sharp result for the
specified subclass, not an upper bound of 71 for every three-linked arrangement.

The pairing argument extends to arbitrary numbers of triple points through
the supporting-line cover number; see `safe_tail_forest_lemma.md`.
