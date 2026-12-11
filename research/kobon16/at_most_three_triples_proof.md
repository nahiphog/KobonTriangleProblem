# At most three triple points: upper bound 72

Date: 2026-12-11 (Asia/Kuala_Lumpur). Status: written mathematical argument with
exact regression checks; no formal verification or independent peer review.

## Theorem

Sixteen distinct, pairwise nonparallel real affine lines with at most three
multiple vertices, each of multiplicity three, determine at most 72 bounded
triangular faces. The bound is attained by the two-triple construction in
`linked72_counterexample.md`.

The separated-point theorem covers mutually disjoint triple-point pencils,
including the simple case. `linked_triples_proof.md` handles two linked points,
and `three_linked_triples_proof.md` handles a connected three-point component.
The only remaining incidence pattern is a linked pair P,Q and an isolated
triple point U. The eight dirty lines are the five lines of P,Q and the three
lines of U. This note closes that case.

## Inherited quantities and the sharing bound

Use m,s,b,a,m_D,R_0 and w as in the connected-three-point proof. Here c=8, and

    w=224-3T=9+m-s,
    3w >= 16+19-b-3s+m_D+R_0.                    (1)

There can be only one connector, namely PQ. The six-ray rules and the argument
excluding two legs at each endpoint of a shared PQ remain valid. The isolated
point U has at most two legs, opposite when there are two. Thus s<=6.
Every leg at U is safe: its two other triangle vertices lie on U's supporting
lines and cannot be P or Q. Two legs at U therefore force an unused dirty
continuation and an unchargeable endpoint incidence.

If s<=4, then b<=a<=s gives 19-b-3s>=3. If s=5, the only potential deficit
is b=a=5. Then all five shared segments are external legs; some point has
two of them, and its forced continuation contributes at least two credits.
So (1) proves 3w>=16 whenever s<=5.

## Six shared segments with a connector

If s=6 and PQ is shared, P,Q contribute five incident shared segments in
total (with PQ counted twice), and U has two opposite legs. One of P,Q has
two legs, both internal. Hence a<=3 and b<=3. The safe pair at U gives
m_D+R_0>=2, which is at least b-1. Equation (1) again gives 3w>=16.

## Six legs and no connector

All three points have two opposite legs. The two safe legs at U always
give two credits. If a<=3 this is enough for m_D+R_0>=b-1.

If a=5, at least one of P,Q has two external legs. Choose a forced continuation
there and one at U. Their host lines are distinct because U is isolated,
so they give two distinct dirty segments and two incidences: at least four
credits, enough for b-1<=4.

If a=6, choose continuations at all three points. Their three external far
endpoints are distinct, as proved in the connected-case note. There are at
least two segments, including one on U's host, so the total credit is at
least five, enough for b-1<=5.

Suppose a=4. Unless U has two external legs and P,Q each have one, one of
P,Q has two external legs. Pairing its continuation with U's again gives
four credits, enough for b-1<=3. In that remaining distribution, the same
argument works if either internal leg at P or Q is safe.

It remains only the following configuration: U has two external legs; P,Q
each have one external leg and one unsafe internal leg. This is the only
case needing an additional parity charge.

## The extra connector charge

An unsafe internal leg at P has Q as a third triangle vertex, so it is PV
and one face is PQV. The analogous leg at Q is QV: since PQ is not shared,
the faces with side PQ coincide. Thus the internal legs are PV and QV,
with the same simple endpoint V. At each point the external leg is opposite
the internal leg on its host line.

Let M be the arrangement line PQ. The proof in `linked_triples_proof.md`,
Section 5, now applies to M: P,Q are interior vertices; the triangle signs
flip at P,Q; no shared segment lies on M; and none of the four P,Q legs has
a simple endpoint on M. The two additional U legs do not introduce defects
on M either, since their closing lines are clean while M is dirty.

Consequently a perfect M has a single endpoint and supplies an unused-segment
endpoint charge. Add M to the eight clean lines, forming an eligible family
of nine lines. If q is its number of imperfect lines, C' its set of single
endpoints of perfect lines, m_out its unused segments on noneligible lines,
and R' its unchargeable unused-endpoint incidences, then

    |C'| >= 9-q-b,
    q <= m-m_out,
    |C'| <= 2m-R'.

The safe pair at U has a continuation on a noneligible host, so m_out>=1.
Its specified endpoint is interior on both lines through it, so R'>=1.
Also b<=a=4. Therefore

    3m >= 9-b+m_out+R' >= 7.

Since s=6, w=3+m, and 3w>=9+7=16. This closes the exceptional configuration.

In every case 3w>=16. As before w is congruent to 2 modulo 3, so w>=8 and
T<=72. Together with the preceding component proofs this establishes the
theorem for at most three triple points.

## Parallel pairs and limitations

Parallel classes of size at most two can be moved to simple finite vertices
by a small generic change of the projective line at infinity, avoiding the
compact union of the original bounded triangular faces. Their triangles survive
and no new multiple vertex is introduced. Thus the same bound covers such
parallel pairs under the stated finite-multiplicity assumptions.

Larger parallel classes, four or more triple points, and higher-multiplicity
vertices are not covered by this theorem. The unrestricted N(16) problem
therefore remains open in this work.

## Exact implementation checks

`analysis/all_three_probe.cjs` samples all five incidence types, generated
reproducibly by `analysis/build_three_triple.py`. A local thirty-second pilot
evaluated 207,028 candidates, with 177,479 valid arrangements, and retained
214 records. All passed the independent checker in `three_triple_checks.py`.
The checker includes the extended eligible-family charge and the parity of M
when its exceptional structural hypotheses hold. The larger connected-case
Runpod experiment is documented in the preceding note.

These checks are not exhaustive. The proof is the geometric case split above.
