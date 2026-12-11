# Outside bends: a cycle-space budget for arbitrary remaining rank

Date: 2026-12-10. Written reduction, not formally verified or peer reviewed.

Let C be a nonempty connected set of triple points, D their supporting lines,
and H_C the bipartite incidence graph on C and D. Let the full triple-point
component have cycle rank beta, with beta_C the rank of H_C. Suppose every
point outside C has actual shared-connector degree at most two, and every point
of C has at most one connector to an outside point.

For each outside connector path count its noncollinear bends, including bends
at its endpoints when they attach to C. For each outside connector cycle assign
cost 1 for a triangle, 3 for a four-cycle, and b+1 for a longer cycle with b
bends. Then the sum of these costs is at most **beta-beta_C**.

This supplies the bend budget used in the earlier two-spare-cycle proof and
also applies when three or more cycles remain. It does not itself prove the
full component charge inequality for arbitrary beta.

## Proof

For one outside path, include its zero, one, or two attachment endpoints in C.
Those endpoints are distinct, since a core point has at most one outside
connector. At each bend add the closing segment between its two connector
neighbors. The local two-connector rule makes those neighbors collinear on an
arrangement line. They are consecutive *multiple* points on that line: either
their segment is a triangular-face side, or it consists of two elementary
segments meeting at the simple endpoint of the middle shared leg. An intervening
multiple endpoint would give the bend center a third connector, excluded here.

The resulting point graph is a path plus b distinct distance-two chords, so
has cycle rank b. For a triangular connector cycle the analogous graph is a
triangle and has rank 1. A four-cycle cannot have a straight vertex: its
opposite bend would require a closing segment containing that multiple vertex.
It therefore has four bends; the two distinct diagonals give K4, of rank 3.
For a cycle of length at least five, its distance-two closing chords are
distinct, giving rank b+1.

Now replace each physical line's edges by a star centered on its line vertex.
The physical edges of any one line form a forest, since they join consecutive
multiple points in a linear order. If that forest has v vertices and k connected
components, it has v-k edges; its replacement star has v edges and one new
vertex. For the connected augmented point graph this changes cycle rank by
k-1 >= 0. Thus its incidence graph has at least the stated cycle rank. This
argument does not require drawing the augmented graph without crossings.

Add these augmented incidence graphs to H_C one at a time. The intersection
of a new graph with the preceding union has at most two point vertices: its
attachment endpoints in C. All its other point vertices belong to its own
outside connector component. Any bipartite line-point incidence graph with at
most two point vertices is acyclic, because two distinct points cannot lie on
two distinct lines. Hence the intersection has no cycle space. The cycle
spaces of the old union and the new graph are therefore linearly independent
inside the cycle space of their union.

It follows inductively that the union has rank at least beta_C plus the sum
of the listed costs. It is a subgraph of the full incidence graph, whose rank
is beta. This proves the claim.

## Audit

`analysis/outside_bend_budget.py` independently constructs the physical graphs,
checks consecutive-multiple-point closing segments and line-class forests,
forms their incidence graphs, and checks each rank and intersection assertion.
The regression output is `analysis/out/outside-bend-budget-checks.json`.
Sampling is a check of the proof's implementation, not an exhaustive premise.
