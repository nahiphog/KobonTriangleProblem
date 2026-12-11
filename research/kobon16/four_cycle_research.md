# Four-cycle components: active follow-up

Status: historical plan. The follow-up is now written in
`quadracyclic_components_proof.md`, including the two-cycle bend lemma, two-core
accounting, and the separately checked unselected-triple repair. The provisional
issues below are retained as research history rather than current open gaps.
The completed three-cycle result is in `tricyclic_components_proof.md`.

For beta=4 the component target is 7t+3-3s-a+K>=0. Finite cores with c<=9
already pass; in particular five-point/seven-line and six-point/nine-line cores
are available as premises. The remaining cases can have seven or more points.

## Proposed one-additional-cycle extension

The one-remaining-cycle argument in the tricyclic proof appears to generalize
to any internally connector-supported core C of rank b, when the full rank is
b+1 and both C and every enlargement C+X (X on two core lines) have verified
zero-or-one-virtual-leg inequalities.

The key rank argument is independent of |C|. An outside vertex with at least
three connectors supplies a rank-at-least-two star on itself and three multiple
neighbors. For the union to add only one cycle, that star must intersect the
core in an incidence cycle. This needs three common point vertices, so all
three neighbors are core points. The center lies on at least two core lines,
and the enlargement applies. The same closing-line argument makes every
outside connector at a core point opposite its internal core connectors.
The quotient then allows only one outside bend or one outside triangle.

This needs a careful treatment of selecting three neighbors when the outside
vertex has four or more connectors; consecutive multiple anchors around the
six-sector circle should supply the requisite rank-two substar. It must not
be assumed without checking the all-six-shared configurations.

If established, this handles a rank-three four- or five-point core inside a
rank-four component, since its one-point enlargements have at most six points
and at most nine lines, already covered by the finite catalog.

## Proposed two-core reduction

Start from a four-point rank-two star C. If an outside degree-three vertex
supplies another rank-two star C', their union has rank at most four.

* A cyclic intersection gives an enlargement of the first core.
* Two common point vertices give a six-point rank-four union, hence a verified
  nine-line saturated core.
* One common point P gives a seven-point, eleven-line union. Its intersection
  contains exactly P and its three lines; an additional common line would add
  a fifth cycle. Internal connectors from the two cores at P must be opposite,
  one from each core. Each becomes a virtual leg for the other core. The two
  virtual costs contribute eight, potentially paying the six-unit loss from
  double-counting P: (9*7-11)-2*(9*4-7)=-6.
* Disjoint point sets share at most one line. Their constant terms have a
  nonnegative overlap bonus. Cross-core connectors receive two virtual charges
  of four, while their actual sharing cost is only three.

To turn this into a proof, verify that every virtual choice is legitimate and
that no shared edge is wrongly counted twice. Two rank-two cores meeting only
at P share only its pencil, which contains no triangle; hence their internal
shared-edge sets should be disjoint. The mandatory opposite connectors at P
are internal shared edges for one core and virtual objects for the other.

## Remaining path issue

If no second outside branch exists, the outside connector graph has degree at
most two. With two cycles left, one hopes for at most two outside path bends
or the corresponding triangular-cycle alternatives. Two-bend attached paths
are numerically affordable: one attachment costs at worst -4, paid by one
virtual charge; two attachments cost at worst -7, paid by two virtual charges.
An unattached two-bend path costs at worst -1, paid by the extra constant +2.

The unresolved topological step is to bound outside bend cycles relative to
the core when closing chords lie on core lines. An outside point can lie on
two core lines without having a direct shared connector to a core point.
Such a point is not automatically a valid enlargement: it may be isolated in
the selected core's connector graph. Do not silently apply the saturated-core
lemma to it. This is the primary obstruction to audit next.

A partial list of 109,843 nine-line/six-point words is available in
`analysis/out/six-core-nine-prefix.jsonl` for targeted structural exploration.
It is a prefix, not an exhaustive list. The full finite nine-line result is
already proved by the separate completed Runpod enumeration.
