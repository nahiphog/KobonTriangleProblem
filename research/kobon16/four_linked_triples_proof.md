# Four connected triple points: core enumeration and a tree argument

Date: 2026-12-11 (Kuala Lumpur).
Status: completed written computer-assisted argument for the stated subclass.
The six/seven/eight-line exhaustive checks and independent audits passed.
Not formally verified or independently peer reviewed.

## Theorem

Sixteen distinct, pairwise nonparallel real affine lines have at most 72 bounded
triangular faces when their only multiple vertices are four triple points and
the supporting-line incidence of these points is connected.

This is a computer-assisted argument for the dense incidence cases. It does not
assume stretchability of the enumerated cores: the enumeration includes all
affine pseudoline cores, which enlarges the search space safely.

## 1. Charge target

Use the definitions in `three_linked_triples_proof.md`. Now A=12, so

    w=224-3T=12+m-s,
    3w >= 16+36-c-b-3s+m_D+R,
    b <= a,

where a counts external shared legs, c dirty lines, and s all shared segments.
It suffices to prove

    36-c-a-3s+m_D+R >= 0.                       (1)

The incidence bipartite graph has four point vertices, c line vertices, and
12 incidences. It is connected, whence c<=9. Also c>=6: each pair of points
can share at most one supporting line, so the redundancy 12-c is at most six.

Every external leg is safe. Two external legs at one point are opposite.
For d points with two external legs, choose one bounded continuation at each.
The host line has at least 11 vertices, so such a continuation exists. Their
simple far endpoints are distinct, and each continuation is unused with an
unchargeable starting endpoint. Hence

    m_D+R >= d+ceil(d/2).                        (2)

These continuation statements are proved in the preceding three-point note;
they use no restriction to three multiple vertices when the legs are external.

## 2. The finite core relaxation, c=6,7,8

Delete every clean line, retaining the c dirty lines. This is the core. Its
only multiple vertices are the same four triple points; every core line passes
through at least one of them.

Every internal shared segment of the full arrangement is already a shared
segment of the core. Indeed, both triangles on it use only dirty lines, and
deletion neither inserts a vertex into their sides nor puts a line inside them.

At a triple point label the six rays cyclically. An external leg centered on
ray i has a clean closing line meeting rays i-1,i,i+1 before their first core
vertices. That line cuts every core triangular face in the four sectors
i-2,i-1,i,i+1. The full arrangement therefore cannot retain those core faces.
Two opposite external legs destroy all core triangular sectors at that point.

For each of the four points allow: no external leg; one on any of six rays;
or a pair on any of three opposite-ray pairs. This permits geometrically
impossible choices as well, which can only weaken the bound. Given the choices,
let a be their total external-leg count, d the number of opposite pairs, and
J the number of core shared edges whose two adjacent core triangles have not
been destroyed. Then

    s <= J+a.

It is enough to check the finite inequality

    36-c-3J-4a+d+ceil(d/2) >= 0                 (3)

for every core and every allowed local choice. There is no assumption that a
choice can be realized by straight clean lines.

### Enumeration coverage

Sweep a real line core by a generic straight line. Crossings reverse ascending
blocks of two or three wires, and every pair crosses exactly once. Every core
therefore has such a wiring word. The enumeration allows all starting wire
labels and positions through the initial order 0,...,c-1; labels are assigned
by that order, not fixed externally.

Two consecutive crossings on disjoint blocks commute. Swap any adjacent pair
whose second block lies wholly to the left of the first. This strictly decreases
the word in lexicographic order, so the process terminates. Its final word
satisfies g_new+m_new>g_previous at every step. Such swaps preserve the line
orders and the affine faces. The enumeration retains every word satisfying
this condition. Uniqueness of the resulting word is not needed for coverage.

The only additional pruning is: exactly four triple crossings must occur;
every wire must meet one; each uncovered wire needs at least two unused pair
crossings; and enough unused pairs and triple crossings must remain to cover
the uncovered wires. These are necessary conditions.

`analysis/four_core_enum.cpp` uses ascending permutations. The independently
written `analysis/four_core_independent.cjs` instead tracks unused pairs and a
covered-wire bit mask. They produce identical ordered word streams after LF
newline normalization:

| Core lines | Complete core count | Normalized SHA256 |
|---|---:|---|
| 6 | 16 | edad3697abd21bb947ce672edfb5bd226b3b65cf1ce3a4881f0b2128035f3bb2 |
| 7 | 8,554 | 56005edc7ab9ee76a7a7a1a4cf3ae6bdfefeb4645668d3a9d311f71862d4e383 |
| 8 | 1,817,136 | 674ae8c7e005638e5b54ececdfddc1141dc6d6526aa8d595bdca80015bef6976 |

The independent six-line run also matches. The completed relaxation minima are
0 for each of c=6,7,8. For c=8 the margin histogram is: 1,012,080 cores at 2;
774,368 at 1; and 30,688 at 0. No core has a negative minimum.

### Exact face and optimization calculations

`four_core_relaxation.py` reconstructs intersection orders from each word. Three
lines bound a triangular face precisely when their three distinct pair vertices
are consecutive on each of the three lines. At a triple crossing the incoming
and outgoing rays give its six-sector cyclic order. Shared edges are those
belonging to two reconstructed faces.

The optimization records (destroyed-face mask, d) and maximizes a. This dominance
rule is safe because for fixed destroyed faces and d, increasing a decreases
(3). After four points it evaluates every surviving state. Face-label
normalization in the cache is an isomorphism preserving every sector and shared
edge, not a heuristic merge.

`four_core_audit.py` additionally compares faces with the independently authored
planar rotation-system tracer in the archived Parpalak--Utkin implementation,
and compares the dynamic program with direct Cartesian enumeration of choices.
The independent audit passed all 16 six-line and 8,554 seven-line cores, plus
a deterministic distributed sample of 1,001 eight-line cores. It checked
17,558,264 Cartesian choices against the dynamic program and checked the
triangle counts by planar face tracing.

The later optimization discards faces that touch no shared core edge and,
among single-leg choices, retains inclusion-minimal destroyed-face masks.
Both reductions preserve the minimum: irrelevant faces never affect J, and
destroying fewer faces with the same a,d can only lower (3). The independent
Cartesian audit uses the unreduced sector data and all choices, and passed
again after these reductions.

## 3. The incidence-tree case, c=9

Here the bipartite incidence graph has 13 vertices and 12 edges, and hence is a
tree. In particular there is no incidence cycle through distinct connecting
lines. Let h count shared connectors.

Two connector rays at one point must be opposite. If adjacent, the triangular
sector joins their other multiple endpoints by another arrangement line,
creating an incidence cycle. If separated by one ray, that intervening ray is
also shared. If its nearest vertex is simple, its closing line joins the two
other endpoints, again a cycle. If it is the fourth multiple point, the two
triangular sectors give two additional connecting lines and again a cycle.
Consequently connectors form disjoint collinear paths, of maximum degree two.

The six-sector rules give at most two legs at a point. At connector degree zero,
two legs are opposite; at degree one, two legs flank the connector and are both
internal; at degree two, the connectors are opposite and there are no legs.
An external leg at a connector endpoint must be opposite that connector.
The two ends of one connector cannot both have two legs: the blocked-order
argument in Section 3, h=1, of `three_linked_triples_proof.md` applies verbatim.

These rules imply s<=8. If s<=6, (1) follows from a<=s. If s=7, its only
potentially negative case is a=7, which forces h=0 and the distribution
(2,2,2,1) of external legs. Three opposite pairs give the credit 5 in (2),
more than the required 1. Thus it remains to consider s=8.

* h=3 is impossible at s=8: the path contains all four points on one line,
  its two middle points have no legs, and s<=3+2+2=7.
* h=2: either there are two disjoint connectors, or a collinear path on three
  points. Equality s=8 forces the maximum leg counts, and a<=2. Then
  36-9-3s-a>=1.
* h=1: the endpoint leg counts are (2,1) and the other points each have two.
  The two legs at the first endpoint are internal, so a<=5. If a<=3 there
  is no deficit. If a=4, at least one of the other two points has two external
  legs, providing credit 2. If a=5, both do, providing credit at least 3.
* h=0: all four points have two opposite legs. For a<=3 there is no deficit.
  For a=5,6,7,8 there are respectively at least 1,2,3,4 points with two
  external legs, providing credits 2,3,5,6, all at least a-3.

For h=0,a=4, an opposite external pair again supplies enough credit. Otherwise
each point has one external and one internal leg. If any internal leg is safe,
its point has two opposite safe legs and hence an unused continuation with
credit 2. Only the case where all four internal legs are unsafe remains.

### The exceptional eligible line

Every triangular sector now contains a shared leg. An unsafe leg PV has a
multiple third vertex Q in one of its two triangles, so QV must be Q's internal
shared leg. If both third vertices were multiple, say Q and R, then QV and RV
would be shared. Their opposite faces have a common fourth vertex U on PV;
QU, RU, and PV meet there. This is a fourth multiple point, and the resulting
four-point configuration contains incidence cycles, impossible in the tree.
Thus the internal legs pair up, each pair PV,QV meeting at one simple vertex.
Their triangle has the connecting side PQ, which is used but not shared.

There are two matched pairs. Let their connecting lines be M1,M2. If these
coincide, their common line contains all four triple points. Otherwise at least
one of them contains exactly its two matched points: if each contained an
additional point, their incidence redundancies would sum to at least four,
contradicting 12-c=3. Choose the common four-point line in the first case, or
a two-point line in the second, and call it M.

M is not the host of any of the eight legs. At each of its multiple points,
the internal leg lies on another line and its opposite external leg forces
a used M-segment on the other side of that point. Thus all multiple points
on M are interior. M also is not a closing line of any shared leg: internal
closing lines are the paired leg hosts, and external closing lines are clean.

Add M to the eligible family of clean lines. It has no shared segment. At its
multiple vertices the adjacent used triangle signs alternate, because the
internal and external legs are opposite. At its simple vertices there are no
defects. Its number of bounded segments is 16-2-r, with r=2 or 4, and is even.
Therefore, if perfect, it has a single endpoint by the same parity argument
as a clean line. Its extreme vertices are simple, so the endpoint lemma applies.

There are now 16-9+1=8 eligible lines, at most a=4 odd-defect exceptions, and
the endpoint count, discarding its nonnegative extra terms, gives 3m>=8-4=4.
Since w=12+m-8, this yields 3w>=16. This closes the incidence-tree case.

## 4. Conclusion

The cases c=6,7,8 use (3), and c=9 uses Section 3. In each case 3w>=16.
Since w is integral and congruent to 2 modulo 3, w>=8 and T<=72.

The exact nine-shared-segment witness in
`analysis/out/four-triple-nine-shared-obstruction.json` explains why the earlier
three-point sharing bound cannot simply be extrapolated as s<=2t. It does not
contradict this charge argument.
