# Triple-point components with one incidence cycle

Date: 2026-12-11 (Kuala Lumpur). Status: written proof, not independently peer
reviewed. Definitions and global assembly are in `tree_components_proof.md`.

## Statement

A connected component with t triple points and a unicyclic bipartite point-line
incidence graph has c=2t supporting lines. Its local charge satisfies

    9t-c-3s-a+K = 7t-3s-a+K >= 0,               (1)

where a counts legs external to the component and K counts forced unused
continuation/endpoint credits. No auxiliary eligible line is needed.

Consequently these components can be combined with the tree components and
other nonnegative-charge components to retain T<=72 for sixteen nonparallel
lines. The number of triple points in the component need not be at most four.

## 1. Restrictions from the unique incidence cycle

Consider two nonopposite connector rays at Q toward P and R.
If adjacent, their triangular sector supplies the line PR. If separated by
one ray, that intervening ray is shared. If its nearest vertex V is simple,
its closing line passes through P,V,R. In both cases P,Q,R form a three-point
incidence cycle through three distinct connecting lines.

The alternative that V is another multiple point creates two independent
cycles: the triangles PQV and RQV give the five distinct lines QP,QR,QV,PV,RV,
or four lines if PV=RV. In the latter case that line contains P,V,R; its extra
incidence restores the same cycle rank two. Hence this alternative is excluded
in a unicyclic incidence graph.

There cannot be three connectors at Q. If their three rays contain an opposite
pair, the remaining ray makes two distinct noncollinear pairs, requiring two
distinct incidence triangles. If no pair is opposite, every pair is
noncollinear and again requires distinct incidence triangles. This contradicts
uniqueness of the incidence cycle. Thus connector degree is at most two.

Every noncollinear bend of a connector path must therefore use exactly the
three point vertices of the unique incidence triangle. In particular, if the
unique cycle has more than three point vertices, every connector path is
straight. If it has three, there can be at most one bent path, with one bend,
or the three connectors forming that triangular cycle. Two bends in a path
would require reuse of the same three points and would close the cycle.
There are no other connector cycles: a polygonal cycle must bend, and each
bend would have to use those same three vertices and their connecting edges.

## 2. Contributions of the connector components

Allocate 7 to each triple point and subtract 3 per shared segment and 1 per
external leg. Straight connector paths and isolated points have the same
contributions as in the tree proof:

* A nontrivial straight path contributes at least 1.
* An isolated point contributes at least 0, except a point with two external
  legs, which contributes -1.

For a bent path on r>=3 vertices, its bend has at most two legs, both internal.
All other internal path vertices have opposite connectors and no legs.
For r=3, each endpoint has at most one leg, by the noncollinear two-connector
argument in the three-point proof. Thus s<=6, a<=2, and its contribution is
at least 21-18-2=1.

For r>=4, each endpoint contributes at most 6 to 3l+a: two legs are internal,
whereas one leg contributes at most 4. The bend contributes at most 6. Including
the r-1 connectors, the path contribution is at least

    7r-3(r-1)-6-6-6 = 4r-15 >= 1.

Finally suppose the three connector edges form a triangle PQR. The third lines
through these points have pairwise intersections A,B,C. These outer vertices
are simple: an additional multiple point on two of the third lines would make
another incidence cycle. The opposite-ray exclusion in the h=3 case of
`three_linked_triples_proof.md` permits at most three further shared legs.
They are internal; hence s<=6,a=0 and the triangle component contributes at
least 21-18=3.

## 3. Continuations offset the negative isolated-point contributions

Let d count isolated points of the connector graph with two external legs.
They contribute -d in total. At each, two opposite external legs supply a
bounded unused continuation. The host line has more than three vertices:
there are at most eight triple points in this component because c=2t<=16.
As in the tree proof, the d selected continuations provide

    K >= d+ceil(d/2) >= d.

All remaining connector components have nonnegative contribution. Summing
proves (1). There is no final -1 here, since c=2t rather than 2t+1, so the
all-unsafe isolated-leg exception needs no auxiliary line.

The global enlarged-eligible-family charge in the tree note then allows these
components to coexist with tree components, even when legs of one component
create defects on an auxiliary line belonging to another.
