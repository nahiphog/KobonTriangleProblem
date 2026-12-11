# A general safe-tail pairing forest

Consider a finite real affine line arrangement whose multiple vertices are all
triple points. A safe shared leg has one multiple endpoint, one simple endpoint,
and simple third vertices in its two incident triangular faces. Let K count
its bounded unused continuations, with endpoint incidences, and m_D count all
unused dirty segments. Let t be the number of triple points and tau the minimum
number of supporting lines needed to cover those points.

Then

    m_D >= K-t+tau.

Two safe legs at one triple point must be opposite and have a common host:
overlapping three-ray blocks would either make a third vertex multiple or force
a closing line to meet a supporting line twice. Thus there are at most two.
Safe legs have distinct simple far endpoints, by the proof in
`three_triple_tail_cuts.md`.

Pair two continuation incidences when they use the same unused segment. This
gives an edge between their distinct triple points. Its host has the consecutive
order P,V,W,Q, with shared legs PV and WQ and unused segment VW. At a triple
point incident with two pairing edges, both edges have the same host. Every
nontrivial connected component of the pairing graph is therefore collinear.
It cannot be a cycle, since pairing edges join consecutive points in that
line's linear order. The graph is a disjoint union of paths and isolated vertices.

If it has p edges, it has t-p components. Choose the common host for each path
and an arbitrary supporting line for each isolated vertex. These lines cover
all triple points, so tau<=t-p, or p<=t-tau. The K incidences use exactly K-p
distinct unused segments, giving the claimed bound.

This lemma does not by itself prove the unrestricted 72 bound. It supplies an
additional geometric credit whenever safe continuations are known. For three
linked points, tau=1 in the collinear case and tau=2 in the two noncollinear
cases, recovering the sharper three-point inequalities.

`analysis/safe_tail_forest.py` independently computes tau by exact set cover,
checks the pairing graph is a forest, and compares the bound with exact
arrangement geometry. No floating-point predicates are used.

## A reusable structural certificate

For even n>=4, distinct pairwise nonparallel lines, and only triple multiple
points, let c be the total dirty-line count, s the shared-segment count,
a the number of external legs whose closing line is globally clean, and H
the number of dirty hosts carrying safe tails. Put

    L = max(H, ceil(K/2), K-t+tau),
    B = 9t-c-3s-a+K+L.

The endpoint inequality, b<=a, R>=K, and m_D>=L give

    3w >= n+B,       w=n(n-2)-3T,
    T <= floor((3n(n-2)-n-B)/9).

For n=16 this is `T<=floor((656-B)/9)`. Nonnegative B certifies an upper bound
of 72 for the specified structural data; B>=9 certifies 71. This is a sufficient
criterion, not a claim that B is nonnegative for every arrangement.
`analysis/safe_tail_bound.py` computes and audits this certificate for exact
input lines. Its output distinguishes the structural upper bound from the
actual face count of the input arrangement.

## Exact obstruction to promoting the criterion to a universal claim

A projective-chart probe found an exact sixteen-line arrangement with three
triple points split as a linked pair and an isolated point. Its data are
`t=3,c=8,s=6,a=4,K=1,H=1,tau=2`, so L=1 and B=-1. It has 33 triangles;
the new sufficient criterion gives only the loose upper bound 73. This is
not a counterexample to the triangle bound or to the forest lemma. It is an
exact counterexample to the tempting claim that this B is always nonnegative.

The coordinates and a separate exact face check are saved in
`analysis/out/safe-tail-chart-probe.json`. The existing eligible-line component
argument covers this example: it promotes a connecting dirty line to the
eligible set and gives nonnegative margins for both components. Thus the
forest credit should supplement, not replace, that repair.

A second probe found the same limitation with **four connected triple points**:
`t=4,c=9,s=8,a=4,K=0,H=0,tau=1`, again B=-1. Its actual triangle count is 32.
The coordinates are in `analysis/out/safe-tail-chart-connected-probe.json`.
The eligible-line argument promotes one connecting line and gives margin zero;
its independent audit is in `safe-tail-obstruction-eligible-repair.json`.
Thus connectedness alone does not remove the obstruction to universal B>=0.
