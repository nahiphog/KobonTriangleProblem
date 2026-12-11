# Triple-point incidence trees admit an additive charge

Date: 2026-12-11 (Kuala Lumpur). Status: written mathematical proof, with exact
regression checks; not formalized or independently peer reviewed.

## Component statement

Work in an arrangement of sixteen distinct, pairwise nonparallel real lines.
A component consists of multiple points joined when they lie on an arrangement
line, together with all lines supporting those points. Suppose a component has
t triple points and no higher point, and its bipartite point-line incidence
graph is a tree. It then has c=2t+1 supporting lines.

For this note, a leg is **external to the component** when its closing line is
not one of these c lines. That line may belong to another multiple-point
component. Every such leg is safe: a multiple third vertex would lie on a
supporting line of this component and hence belong to it.

Let s be the shared segments hosted on component lines, and a its external legs.
There is either no auxiliary eligible line, or one such line M, with indicator
e=0 or 1. There are forced unused-segment/endpoint credits K, supported on this
component's lines other than M, such that

    9t-c+e-3s-a+K >= 0.                         (1)

The meaning of eligibility and the assembly of components are given below.

## 1. Shared connectors form collinear paths

A connector is a shared segment with two multiple endpoints. Two connectors
at a triple point Q must be opposite. If their rays toward P,R are adjacent,
the triangular sector PQR supplies another connecting line, an incidence cycle.
If separated by one ray, that intervening ray is also shared. At a simple
nearest vertex its closing line joins P and R. At a multiple nearest vertex S,
the two triangular sectors give lines PS and RS. Either alternative makes an
incidence cycle. Thus it is excluded by the tree hypothesis.

The connector graph consequently consists of disjoint collinear paths and
isolated points. At a path's internal vertices the two opposite connectors
leave no shared legs. At an endpoint there are at most two legs; if there are
two, they flank the connector and both are internal to the component. With
one leg there is at most one external leg. For a one-edge path the two endpoints
cannot both have two legs, by the blocked-order argument of the linked-pair
proof. At an isolated point there are at most two legs, and two are opposite.

These statements follow from the six-sector rules in the three-point proof.
They do not bound the total number of multiple points: the tree hypothesis
is what excludes the additional local incidence cycles here.

## 2. A numerical contribution for each connector path

Since 9t-c=7t-1, temporarily allocate 7 to every point and leave a final -1.
For a path of r>=2 points, its r-1 connectors and x,y endpoint legs contribute

    Q_path = 7r-3[(r-1)+x+y]-a_path
           = 4r+3-3(x+y)-a_path.

For r=2, x+y<=3; at equality a_path<=1. Hence Q_path>=1.
For r>=3, x+y<=4, and at equality both endpoints have two internal legs,
so a_path=0. Reducing x+y by one can increase a_path by at most one.
Thus Q_path>=4r-9>=3.

For an isolated point with l legs and a_P external legs,

    Q_P=7-3l-a_P.

If l<=1 this is at least 3. If l=2 it is 1,0,-1 for a_P=0,1,2 respectively.
Only an isolated point with two external legs has a negative contribution.

## 3. Continuation credits handle every ordinary case

Let d be the number of points with two external legs. At each choose one
bounded continuation beyond an external leg. It exists because the two legs
are opposite, their host has more than three vertices, and the component uses
at most seven triple points (2t+1<=16). The continuation is unused and its
starting vertex is interior on both incident lines.

The selected far endpoints are distinct. For different hosts, equality would
make each host the other's closing line and the shared triangular sector would
join the two multiple endpoints, contrary to externality. For the same host,
the opposite shared legs would have a common third vertex on their closing
line, making that vertex multiple on a component line, again contrary to
externality. Hence these continuations provide at least d unchargeable endpoint
incidences and at least ceil(d/2) unused segments:

    K >= d+ceil(d/2).                            (2)

All negative Q_P sum to -d. If d>=1, (2) offsets them and the final -1.
If d=0 and there is a nontrivial connector path, its contribution at least 1
offsets the final -1. If neither occurs but some isolated point has Q_P>=1,
that also suffices.

The only unresolved pattern is therefore: there are no connectors, and every
point has two opposite legs, exactly one external and one internal. If any
internal leg is safe, its point has two opposite safe legs. One bounded unused
continuation then provides credit 2, which is sufficient.

## 4. The all-unsafe exception supplies an eligible line

Assume every internal leg is unsafe. Each of its triangles contains a shared
leg at every multiple corner, because the two opposite legs occupy exactly
four triangular sectors at that point. Thus an unsafe leg PV with a multiple
third vertex Q pairs with QV, which is Q's unique internal leg.

PV cannot have multiple third vertices on both sides. If they were Q and R,
then QV and RV would both be shared. Their opposite faces have the same nearest
third vertex U on the other ray of PV. The lines QU, RU, and PV meet at U;
this produces incidence cycles among P,Q,R,U, forbidden in a tree. Hence the
pairing is an involution without fixed points. In particular t is even.

Each matched pair P,Q has the connecting line PQ, from triangle PQV. Let the
distinct such lines be M_1,...,M_q. Let m_j be the number of matched pairs on
M_j and r_j the number of component points on it. Then

    sum 2m_j=t,   r_j>=2m_j.

In the whole incidence tree, sum_L(r_L-1)=t-1. If r_j>2m_j for every matched
line, their contributions alone would sum to at least t, a contradiction.
Choose M with r=2m matched points and no additional component point. Thus r
is even, and every component point on M has its own matched partner on M.

M hosts no shared leg: at each of its points the leg host differs from the
connecting line to the partner, and no other component point is on M.
There are no connectors in this case, so M has no shared segment at all.
It is also not a closing line of a same-component internal leg, since those
closing lines are the paired leg hosts. It cannot close a component-external
leg by definition.

Every multiple point on M is interior. The matched-pair triangle supplies a
bounded M-segment toward the partner, and the opposite external leg supplies
one on the other ray. The adjacent used triangle signs on M alternate at
these multiple points. The number of bounded M-segments is 16-2-r, which is
even. All extreme vertices of M are simple.

Add M to the eligible family, so e=1. This replaces the missing final unit
in (1); no continuation credit is required in this exceptional pattern.

## 5. Why the auxiliary lines can be used together

Let E consist of all globally clean lines and the selected M lines, one from
each exceptional component. Every E-line has no shared segment, an even number
of bounded segments, simple extreme vertices, and sign flips at its multiple
vertices. At simple vertices the usual shared-transverse-edge defect rule holds.
Therefore a perfect E-line with an even number of defects has a single endpoint.

An M-line can have defects caused by another component. These must not be
discarded. Every such defect is a leg external to that other component, and
so is included in its a. No same-component leg closes on M. A shared leg has
only one simple endpoint and thus causes at most one E-line defect. Consequently

    b_E <= sum_components a.

The endpoint lemma applies to every E-line, since it has no shared segment.
Let m_out be unused segments hosted outside E and R_E unused endpoint incidences
not chargeable to a single endpoint of a perfect E-line. The same injection
as in the repaired parity proof gives

    3m >= |E|-b_E+m_out+R_E.

Each forced continuation used above has a shared-leg host, hence cannot be one
of the selected M lines. Its starting vertex is interior on both incident
lines, so it is unchargeable for E. Distinct components have disjoint host-line
sets, so their credits can be added without double counting segments or
endpoint incidences. With A=sum k_P(k_P-2), the global count becomes

    3w >= 16 + sum_components(3A_C-c_C+e_C-3s_C-a_C+K_C).

For triple-point tree components each summand is nonnegative by (1). Thus, if
every multiple-point component is such a tree, 3w>=16 and T<=72. This permits
more than four triple points in total, including several linked components.

## 6. Combining with other proved component types

The same assembly also accepts a component whenever its corresponding local
summand is proved nonnegative. The three-point triangle-incidence proof has
exactly this form, with external meaning external to that component. Its local
geometric arguments remain valid because a multiple vertex on a component line
necessarily belongs to that component.

The four-point finite-core proof has the same interpretation: delete all lines
outside the component; external closing lines cut its four forbidden sectors
regardless of whether they support multiple points elsewhere. Its completed
finite audit is required before including its dense four-point cases.

An isolated higher-multiplicity point is covered by the local contribution in
`separated_multiple_points_proof.md`. More generally, a component satisfying
sum_P k_P(k_P-5)>=0 has nonnegative contribution by the coarse ray bound there.

Thus the component assembly does not require that the entire arrangement have
only three or four multiple points. It still leaves components with incidence
cycles beyond the proved finite cases, and some linked higher-multiplicity
components, unresolved.

## Exact checks

`analysis/component_charge.py` checks the local charges and enlarged eligible
family using exact intersection orders. Its initial run checked 972 matching
arrangements, including examples with nine multiple points. The explicit
`component_eligible_fixture.py` has two exceptional linked-pair components and
a defect on one component's selected M caused by the other component. This
tests the cross-component defect accounting that the assembly requires.

These examples support the implementation; the tree argument above is not
inferred from sampling.
