# Separated multiple points of arbitrary multiplicity

Date: 2026-12-11 (Kuala Lumpur). Status: written proof with exact regression
checks; not formalized or independently peer reviewed.

## Theorem

Let n >= 6 be even. In an arrangement of n distinct, pairwise nonparallel real
affine lines, suppose no arrangement line contains two vertices of multiplicity
at least three. If T counts bounded triangular faces, then

    3[n(n-2)-3T] >= n.

In particular, n=16 implies T <= 72. Multiple points may have any multiplicity.
The simple case and the earlier separated-triple-point theorem are included.

## Counting inequality

Use the definitions and endpoint-charge proof in `parity_repair.md`, replacing
16 by n. The parity step remains valid because n is even: a clean line has n-2
bounded segments and n-3 intervening vertices. Let k_P be the multiplicity of
P, A=sum_P k_P(k_P-2), c the number of dirty lines, s the number of shared
segments, m the unused bounded segments, b the odd-defect perfect clean lines,
m_D the unused dirty segments, and R the unchargeable endpoint incidences.
Then

    w = n(n-2)-3T = A+m-s,
    3m >= n-c-b+m_D+R,
    b <= s,
    3w >= n+3A-c-4s+m_D+R.                       (1)

The segment identity follows by counting distinct vertices on each line.
A k-fold vertex merges k-1 pairwise intersections into one on each of its k
supporting lines, a loss of k(k-2) bounded segments overall.

Separation implies c=sum_P k_P, and every shared segment has exactly one
multiple endpoint. Write s_P for its local count, so s=sum_P s_P.

## Local sharing bound

Fix a k-fold point P. Its 2k rays are cyclically ordered; opposite rays are k
positions apart. Every other vertex on a supporting line is simple.

Mark the sectors that are triangular faces. A ray is shared exactly when both
adjacent sectors are marked. For each shared ray i, the nearest vertices on
rays i-1,i,i+1 lie on one closing line D_i. This uses simplicity of the middle
vertex. Its middle vertex lies between the other two.

Adjacent shared rays have the same closing line: their closing triples share
two distinct vertices. Thus a run of r consecutive shared rays has r+2
consecutive nearest vertices on a single line not through P. Such a line can
meet at most k of the 2k rays, because it meets each supporting line at most
once. Consequently every run has r <= k-2. All rays cannot be shared, for the
same reason.

Distinct maximal runs are separated by at least two nonshared rays. Indeed,
one nonshared ray between shared rays would have both adjacent sectors marked
and would itself be shared. If there is one run, s_P <= k-2. If there are at
least two runs, the separating gaps contain at least four rays. Therefore

    s_P <= 2k-4.                                 (2)

For k=3, this says s_P <= 2; in the equality case the two shared rays are
opposite. This last statement follows because each run has length one and
both gaps have length two.

## Continuation credit at triple points

Let t_2 count triple points with two shared rays. Their two shared segments lie
on opposite rays of one host line. At least one has a bounded continuation past
its simple endpoint: the host has n-2 >= 4 distinct vertices, whereas absence
of both continuations would leave only the triple point and its two neighbors.

The continuation is unused. Otherwise it would share a closing side of one
of the two original triangles; both endpoints of that closing side are simple,
contradicting the fact that a shared side has a multiple endpoint. The starting
vertex of this continuation is interior to both its lines and hence cannot be
a single endpoint of a perfect clean line.

Different triple points have different host lines by separation. Choosing one
continuation per such point therefore gives

    m_D+R >= 2t_2.                               (3)

No assumption that other multiple points are triple is used here.

## Summing the local contributions

For a triple point the contribution 3k(k-2)-k-4s_P is 6-4s_P.
It equals 6,2,-2 when s_P is respectively 0,1,2. Allocate the credit 2 from
(3) to each point of the last type; every resulting contribution is nonnegative.

For k>=4, (2) gives

    3k(k-2)-k-4s_P >= 3k^2-15k+16 >= 4.

The polynomial is 4 at k=4 and increases thereafter. Substituting these
nonnegative local contributions into (1) proves 3w>=n.

For n=16, w is an integer congruent to 2 modulo 3. Hence w>=8 and T<=72.

## Another sufficient condition, allowing arbitrary linkage

Without separation, every shared segment is incident to some multiple point,
and a k-fold point has only 2k rays. Thus s<=2 sum_P k_P and c<=sum_P k_P.
Equation (1), with the nonnegative continuation terms discarded, yields

    3w >= n + sum_P 3k_P(k_P-5).                 (4)

Therefore the same bound holds whenever sum_P k_P(k_P-5)>=0. In particular,
it holds if every multiple point has multiplicity at least five, irrespective
of linkage. This coarse sufficient condition also permits some mixtures of
triple, quadruple, and larger points. Failure of the condition proves nothing.

## Verification and limits

`analysis/separated_multiple_checks.py` independently checks exact geometric
examples and the cyclic-sector run calculation. These are regression checks,
not a replacement for the universal argument above. The theorem does not
settle arbitrary linked triples or quadruple points, and does not assert a
bound for arbitrary parallel classes.
