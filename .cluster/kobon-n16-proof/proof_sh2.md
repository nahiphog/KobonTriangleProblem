# The sh <= 2 lemma at an isolated triple point: proof

Status: proved, conditional only on the standard reading of "isolated" (P is the unique triple point of
the arrangement) and on the finite combinatorial check recorded in sh3_all_triples2.py.

## Statement

Let P be an isolated triple point of an arrangement of lines (exactly three lines A, B, C through P,
and no other multiple point). Then the number sh of shared segments at P is at most 2.

(A shared segment is a segment used by exactly two distinct triangular faces. At an isolated triple
point every shared segment is [P,Q] on one of A, B, C with Q a simple vertex.)

## 1. Structure of a single shared segment

Let [P,Q] lie on line A, on ray r (the ray from P through Q).

1.1 The two triangles using [P,Q] are distinct faces. They lie on opposite sides of A, and near P each
lies in one of the two sectors adjacent to r. Call them T+ and T-.

1.2 Their third vertices are both Q. Indeed, T+ has edges on A and on a line D+ through Q; T- has edges
on A and on a line D- through Q. Since Q is a simple vertex, exactly two lines pass through Q: A and one
other. Hence D+ = D-. Write D_r for this common line. So a shared segment on ray r is exactly a pair of
triangles (A, B, D_r) and (A, C, D_r), one on each side of A.

1.3 There is at most one shared segment per ray. If [P,Q1] and [P,Q2] were both shared on r with Q1
strictly between P and Q2, the triangle with edge [P,Q2] would be crossed by the third line through Q1
(which meets the edge at the interior point Q1 and enters the interior), so it would not be a face.

1.4 Consequently sh is the number of rays r for which the two sector triangles adjacent to r have the
same third line D_r.

## 2. The combinatorial lemma

Let r1, r2, r3 be three rays carrying shared segments, with lines L1, L2, L3 (the lines through P) and
third lines D1, D2, D3. For each ri, the two triangles occupy the two sectors adjacent to ri. This gives
six sector-triangle entries, each entry being (sector, pair of lines, host ray).

Three elementary facts constrain the entries:

(C1) A sector contains at most one face. So two entries in the same sector with different line pairs are
impossible.

(C2) Two entries in the same sector with the same line pair are the same face; then their hosts share
the same D, and that D must cross the rays required by both hosts. Since a line crosses each of A, B, C
exactly once, the union of required rays must contain at most one ray of each line; otherwise impossible.

(C3) The same face cannot lie in two different sectors. So two entries with the same line pair and the
same D in different sectors are impossible.

Enumerating the C(6,3) = 20 choices of three host rays and applying (C1)-(C3) leaves exactly two
consistent patterns:

  {A+, B-, C+} and {B+, A-, C-},

and in both the six sectors are distinct. All other 18 patterns fail: either two faces collide in one
sector, or a merged D would have to cross two different rays of the same line, or the same face is
required in two sectors.

This is a finite check; sh3_all_triples2.py implements (C1)-(C3) exactly and prints the classification.
The same conclusion follows by hand from the observation that two hosts on adjacent rays share a sector
and force D_A = D_B, after which the required crossings conflict on the third line; hosts on the same
line's two opposite rays conflict for the same reason.

## 3. The alternating pattern is impossible

By symmetry (reflection), it suffices to treat hosts A+, B-, C+. The six triangles are:

  T1 = (A,C,D_A) in sector (C-,A+),   T2 = (A,B,D_A) in sector (A+,B+),
  T3 = (A,B,D_B) in sector (A-,B-),   T4 = (B,C,D_B) in sector (B-,C-),
  T5 = (B,C,D_C) in sector (B+,C+),   T6 = (A,C,D_C) in sector (C+,A-).

Consider T2 and T5. Both have an edge on ray B+:

  T2 has edge [P, X_A] with X_A = B ∩ D_A,
  T5 has edge [P, X_C] with X_C = B ∩ D_C.

Both X_A and X_C lie on the ray B+, away from P (they are simple vertices). Order them along the ray.

Case X_A < X_C: the line D_A meets the edge [P,X_C] of T5 at the interior point X_A. Since T5 lies on
one side of line B and D_A crosses B transversally at X_A, D_A enters the interior of T5. So T5 is not a
face -- contradiction.

Case X_C < X_A: symmetrically D_C meets the edge [P,X_A] of T2 at the interior point X_C and enters the
interior of T2. Contradiction.

Case X_A = X_C: the point lies on B+ and on both D_A and D_C. If D_A and D_C are distinct, three lines
meet there, giving a second triple point, contradicting that P is isolated. If D_A = D_C = D, then T2
requires D to cross A+ (its sector is (A+,B+)) while T6 requires D to cross A- (its sector is (C+,A-)).
A line meets A in exactly one point, contradiction.

All cases contradict. Hence no three shared segments exist: sh <= 2.

## 4. Consequence for t3 = 1

At t3 = 1, S = 224 - 3 = 221 and the missing-segment identity gives m = S + sh - 3T. For T = 73 this is
m = 2 + sh. The endpoint lemma gives m >= (16 - 3t3)/3 = 13/3, hence m >= 5. With sh <= 2, m <= 4 --
contradiction. Therefore no arrangement with exactly one triple point has T = 73, i.e. T <= 72 at
t3 = 1.

Caveat: this application inherits the hypotheses of the endpoint lemma (in particular the treatment of
parallel pairs, p = 0 or the generalized count). The lemma sh <= 2 itself is unconditional.

## 5. What is not proved

- The "only" clause: that sh = 2 occurs only as the two rays of one line. The census shows this in every
  observed case, but the proof above does not exclude two shared segments on two different rays/lines.
  The counting application does not need it.
- The combinatorial lemma is verified by exhaustive finite check, not by a hand proof; the check is
  small (20 cases) and the code is short enough to audit.
- The endpoint lemma's hypotheses at t3 = 1 (parallels) remain to be reconciled in the final write-up.

## 6. Verification artifacts

- sh3_all_triples2.py: the 20-case classification with (C1)-(C3).
- sh3_alt_search2.py: 150,000-sample geometric search on the alternating pattern; maximum 3 of the 6
  triangles empty, never 4-6.
- Simultaneous-emptiness test: 30,000 samples; T2 and T5 were never both empty, matching the ordering
  argument.
