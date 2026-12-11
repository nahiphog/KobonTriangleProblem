# impl_A_proof.md — Isolated triple point: sh <= 2 and its structure

**Target lemma.** Let X be an arrangement of 16 real affine lines, no two parallel,
with exactly one multiple point P, of multiplicity exactly 3. Let sh be the number
of segments that are sides of two distinct triangular faces ("shared segments").
Then sh <= 2, and sh = 2 only when the two shared segments are the two sides of a
single line through P (one segment on each side of P).

**Status of this document.** Proof plan in the requested L1–L4 form, plus complete
proofs of the two spine lemmas S1 (witness line) and S2 (overlap exclusion). S1 + S2
prove the target lemma; the sector-counting ladder L1–L3 is retained as the requested
bookkeeping route and as an independent finite check, with one correction recorded in
§5.1. The only imported inputs are Lemmas A and B of prior work (subagent_04 §2.3),
both already proved and machine-checked. Open items: §7. Fallback route: §8.

---

## 0. Hypotheses, conventions, notation

**H1 (affine, no parallels).** 16 lines in R^2, no two parallel. Hence every line
meets every other line in exactly one point, and every line meets each of A, B, C
exactly once.

**H2 (isolation).** Exactly one multiple point P; it has multiplicity exactly 3, with
lines A, B, C. Every other vertex of the arrangement is a simple (double) point.

**H3 (bookkeeping of the t3 = 1 case).** With t3 = 1 and no other multiple points,
S = 224 - 3 = 221. This is the only case in which the lemma is used. Note that the
identity S = 224 - 3*t3 is itself a statement about triple points only: a 4-fold point
would reduce S by 8, not by 3. So H2 is not an extra assumption smuggled in; it is the
hypothesis under which the segment identity of the case is stated.

**Notation.**
- P is the unique multiple point; A, B, C are its three lines.
- The six rays of P in cyclic order are r_1, ..., r_6, indices mod 6, with
  line(r_k) = line(r_{k+3}) and the lines alternating A, B, C, A, B, C.
- u_k = the nearest vertex of the arrangement on ray r_k (nearest to P).
- sigma_k = the open sector at P between r_k and r_{k+1}; w_k = 1 if the face in
  sigma_k is a triangle, else 0. The word w = w_1...w_6 is the **sector word**.
- n11(w) = #{k : w_{k-1} = w_k = 1}, the number of cyclic adjacent 11 pairs.
- A segment is a compact piece of an arrangement line between two consecutive
  vertices. It is **used** if it is a side of at least one triangular face;
  **shared** if it is a side of two distinct triangular faces. A segment has two
  sides (one face per side), so it is used by at most two triangles; sh counts
  segments used exactly twice.
- For a shared segment on ray r_i: Q = u_i is its far vertex, and (by S1) D is the
  line through u_{i-1}, u_i, u_{i+1}; R = B ∩ D = u_{i-1} and S = C ∩ D = u_{i+1}
  (possibly with R and S interchanged by the labelling of B and C). The two triangles
  using [P, Q] are (A,B,D) = (P,Q,R) and (A,C,D) = (P,Q,S).

**Elementary facts used without comment.**
(i) A face of a line arrangement has edges lying on arrangement lines; a face edge
contains no vertex in its interior.
(ii) Two distinct faces sharing a full edge means that edge is used by two triangles.
(iii) If v is a simple vertex, exactly two arrangement lines pass through v.
(iv) A line that meets each of A, B, C once meets exactly three rays of P, one on each
of A, B, C.

---

## 1. Imported lemmas (proved in prior work; not re-proved here)

**Lemma A (shared segments have a multiple endpoint).** If a segment s is a side of
two distinct triangles, then at least one endpoint of s is a multiple point.

*Proof (short, for self-containedness).* Let s lie on line a and be a side of the
triangles (a,b,c) and (a,d,e); then s = [a∩b, a∩c] = [a∩d, a∩e]. If {b,c} and {d,e}
are disjoint, then a∩b carries a,b,d and a∩c carries a,c,e: both endpoints are
multiple. Otherwise, say b = d. Then the triangles are (a,b,c) and (a,b,e) with
e != c, and their common side forces a∩c = a∩e, so that point carries a, c, e.
Either way one endpoint is a multiple point. (Checked on every sample of the exact
census in prior work: no shared segment with two simple endpoints.) ∎

*Consequence under H2.* Every shared segment has P as an endpoint. Hence every shared
segment is [P, x] for some point x != P on one of the six rays, and sh = c(P), the
number of shared segments incident to P.

**Lemma B (sector criterion).** For a triple point P and a ray r_i, a segment [P, x]
on r_i is shared iff the two sectors sigma_{i-1}, sigma_i adjacent to r_i are
triangular faces; in that case x = u_i and the segment is exactly [P, u_i].

*Proof (sketch, as in subagent_04 Lemma B).* The only faces whose closure contains a
neighbourhood of the interior of [P, u_i] are the two sector faces sigma_{i-1} and
sigma_i. A triangle using [P, u_i] must be one of them, and both must occur. A face
side on line A_i cannot contain a vertex in its interior, so the side starting at P
ends at the nearest vertex u_i. ∎ (Machine-checked: 450 triple points, c(P)
recomputed from sector occupancy vs. shared segments, 0 mismatches.)

*Consequence.* sh = n11(w) for the sector word w, and distinct shared segments
correspond bijectively to distinct rays r_i with w_{i-1} = w_i = 1.

---

## 2. The lemma ladder (as requested) and the spine

The requested ladder is:

| ID | Statement | Depends on | Status |
|----|-----------|------------|--------|
| L1 | sh <= 3 | L1a + sector-pair counting | true, but not independent |
| L1a | no two shared rays are adjacent | S2 at distance 1 | true, proved (§4.2) |
| L2 | sh != 3 | L1 + pigeonhole (or word table) + S2 at distance 2 | true, proved (§5.2) |
| L3 | sh = 2 => same line, opposite rays | S2 at distance 3 + parity of ray indices | true, proved (§5.3) |
| L4 | sh <= 2 and equality only as two sides of one line | L2 + L3 | true, proved (§5.4) |

The load-bearing spine is different and shorter:

| ID | Statement | Depends on | Status |
|----|-----------|------------|--------|
| S1 | a shared ray r_i has a **witness line** D_i through u_{i-1}, u_i, u_{i+1}; D_i is an arrangement line distinct from A, B, C | A + B | proved (§4.1) |
| S2 | two distinct shared rays have **disjoint witness triples** T_i = {i-1,i,i+1} | S1 + H2 | proved (§4.2) |
| S3 | in Z_6, pairwise disjoint consecutive triples force distance exactly 3; distance 3 = opposite rays of one line | elementary | proved (§4.3) |

Dependency graph:

```
Lemma A ──┐
          ├──> S1 ──> S2 ──> S3 ──> L4
Lemma B ──┘           │
                      ├──> L1a ──> L1 ──> L2 ──┐
                      ├──> L2 (distance 2)      ├──> L4
                      └──> L3 (distance 3) ─────┘
```

S3 implies L2 and L3 at once; L1–L3 are therefore a *re-reading* of S2 split by the
cyclic distance d(i,j) ∈ {1, 2, 3}, and the value of keeping them is that each case
has a small independent finite check (§6). No step of L1–L4 is used in the proof of
S1–S3.

---

## 3. Local model of one shared segment

Fix a shared segment on ray r_i of line A. By Lemma B it is [P, u_i] and both sectors
sigma_{i-1}, sigma_i are triangular. By S1 the witness line D = D_i passes through

  Q := u_i (on A),  R := u_{i-1} (on B),  S := u_{i+1} (on C),

and Q lies strictly between R and S on D. The two triangles are (A,B,D) = (P,Q,R) and
(A,C,D) = (P,Q,S). Along D the order is R – Q – S (or S – Q – R); both are the same
configuration under a reflection of the picture.

Finite data of this local model:
- choice of shared ray i: 6;
- assignment of R and S to the two rays adjacent to r_i: 2 (swapped by reflection);
- order of R, Q, S along D: 2, determined by the assignment;
- so 24 labelled models, 6 up to rotations, **1 up to the dihedral symmetry D_6**.

No metric datum (lengths, angles, cross-ratios) enters any statement below; only the
cyclic order of the six rays and incidences are used. This is why the case analysis
terminates.

---

## 4. Spine proofs

### 4.1 S1 — the witness line

**Lemma S1.** Let [P, u_i] be a shared segment on ray r_i. Then there is an arrangement
line D_i, distinct from A, B, C, passing through u_{i-1}, u_i, u_{i+1}. Consequently
u_i is a simple vertex with exactly the two lines line(r_i) and D_i through it, and
Q = u_i lies strictly between R = u_{i-1} and S = u_{i+1} on D_i.

*Proof.*
1. By Lemma B, the two triangles using [P, u_i] are the sector triangles
   T_{i-1} = (P, u_{i-1}, u_i) and T_i = (P, u_i, u_{i+1}). Their third sides are the
   segments [u_{i-1}, u_i] and [u_i, u_{i+1}].
2. Each third side is a side of a face, hence lies on an arrangement line (fact (i)).
3. u_i != P, and by H2 u_i is simple, so exactly two arrangement lines pass through
   u_i (fact (iii)): the line A_i := line(r_i) and one other line, call it D_i.
4. The segment [u_{i-1}, u_i] lies on a line through u_i. That line is not A_i, because
   u_{i-1} is on line A_{i-1} != A_i and u_{i-1} != P. Hence it is D_i. Similarly
   [u_i, u_{i+1}] lies on D_i. So D_i passes through u_{i-1}, u_i, u_{i+1}.
5. D_i is not one of A, B, C: it meets all three lines at the three distinct points
   u_{i-1}, u_i, u_{i+1}, whereas a line equal to A meets B and C only at P.
6. Along D_i, the segments [Q, R] and [Q, S] are sides of the two faces (P,Q,R) and
   (P,Q,S); they share only Q, and a face side has no vertex in its interior (fact
   (i)). If R and S were on the same side of Q, one of [Q,R], [Q,S] would contain the
   other's endpoint in its interior. Hence R and S are on opposite sides of Q. ∎

*Remarks.*
- Step 2 is where "D_i is an arrangement line" comes from; without it D_i would only be
  a line through three points and Lemma A/B would not apply to it.
- Step 3 is the only place where H2 (simplicity of u_i) is used. This is the step that
  fails for a 4-fold point; see §7, item (u2).
- If one of the adjacent rays were the opposite ray of the same line (impossible: rays
  r_{i-1}, r_i, r_{i+1} lie on three different lines because consecutive rays always
  do), step 4 would fail; consecutiveness of the three rays is essential and is
  guaranteed by the definition of sectors.

### 4.2 S2 — overlap exclusion

**Lemma S2.** Let i != j be two shared rays. Then T_i ∩ T_j = empty, where
T_k = {k-1, k, k+1} ⊂ Z_6.

*Proof.* Suppose k ∈ T_i ∩ T_j. By S1, D_i passes through u_k and D_j passes through
u_k; both are arrangement lines different from A_k = line(r_k). By S1, u_k is a simple
vertex, so exactly two lines pass through it, one of them A_k. Hence D_i = D_j =: D.
But D meets each of A, B, C exactly once (H1), so the set of rays met by D is exactly
the three-element set T_i (these are the rays of u_{i-1}, u_i, u_{i+1}). Since
D = D_j, the same set equals T_j, so T_i = T_j. A consecutive triple {k-1,k,k+1} has a
unique middle element (the element whose two neighbours in the set are at distance 1
from it), so T_i = T_j forces i = j, contradiction. ∎

*Two equivalent formulations of the contradiction* (useful for the independent case
checks of §5):
- **Third multiple point.** If D_i != D_j, then u_k carries the three distinct lines
  A_k, D_i, D_j, so u_k is a multiple point different from P, violating H2.
- **Four collinear points.** If D_i = D_j = D, then D contains u_{i-1}, u_i, u_{i+1}
  and u_{j-1}, u_j, u_{j+1}; when the triples overlap, two of these points are opposite
  rays of one line, so D meets that line twice, impossible (H1). (E.g. j = i+1 gives
  u_{i-1} and u_{i+2}, both on line A_{i-1} = A_{i+2}.)

Both formulations are the same incidence count; neither uses metric data.

### 4.3 S3 — pigeonhole on the hexagon, and L4

**Lemma S3.** Let I ⊆ Z_6 be a set of rays with T_i ∩ T_j = empty for all distinct
i, j ∈ I. Then |I| <= 2; and if |I| = 2 with I = {i,j}, then j = i+3, i.e. the two
rays are the two opposite rays of one line through P.

*Proof.* For i != j, let d = min((i-j) mod 6, (j-i) mod 6) ∈ {1,2,3}.
- d = 1: T_i ∩ T_{i+1} = {i, i+1} != empty.
- d = 2: T_i ∩ T_{i+2} = {i+1} != empty.
- d = 3: T_i = {i-1,i,i+1} and T_{i+3} = {i+2,i+3,i+4} are disjoint.
So disjointness forces d = 3 for every pair in I, and the opposite relation is a
perfect matching of Z_6 (three pairs {1,4}, {2,5}, {3,6}), which contains no triple
of pairwise opposite elements. Hence |I| <= 2. Finally rays r_i and r_{i+3} lie on the
same line, because the six rays alternate A, B, C, A, B, C. ∎

**Proof of L4.** By Lemmas A and B, sh equals the number of shared rays. By S2 and S3
this number is at most 2; if it is 2, the two rays are r_i and r_{i+3}, i.e. the two
sides of one line through P. ∎

This is the target lemma, conditional only on Lemmas A and B (imported, already
proved) and on H1, H2.

---

## 5. The sector-counting ladder in the requested form

### 5.1 L1 and a correction to the naive sector count

**Claim L1.** sh <= 3.

The brief's argument is: a shared segment on a ray needs both adjacent sectors
triangular, and distinct shared segments consume disjoint sectors, so 2*sh <= 6.

**Correction.** The disjointness claim is false as stated when two shared rays are
adjacent: ray r_k consumes the sector pair {sigma_{k-1}, sigma_k} and ray r_{k+1}
consumes {sigma_k, sigma_{k+1}}, and these overlap in sigma_k. The same sector face
can be the sector triangle of both rays (its two sides on the two rays are then both
shared). Consequently the naive count only gives sh <= 6, attained by the all-ones
word. The correct L1 needs the extra input L1a:

**Lemma L1a (= S2 at distance 1).** No two adjacent rays are both shared.

*Proof.* If r_i and r_{i+1} are shared, S1 gives witness lines D_i through
u_{i-1},u_i,u_{i+1} and D_{i+1} through u_i,u_{i+1},u_{i+2}. Both pass through u_i and
u_{i+1}; since u_i is simple, D_i = D_{i+1} = D. Then D contains u_{i-1} and u_{i+2},
which both lie on the line A_{i-1} = A_{i+2}; a line meeting A_{i-1} twice is A_{i-1}
itself, but D also meets A_i at u_i != P. Contradiction. ∎

With L1a, shared rays are pairwise non-adjacent, their sector pairs
{sigma_{k-1}, sigma_k} are pairwise disjoint (a pair of non-adjacent rays shares no
sector: sigma_{k-1} and sigma_k are adjacent sectors), and 2*sh <= 6, so sh <= 3. ∎

**Precise sector-word form.** By Lemma B, sh = n11(w). The 64 words classify as
follows (counts are exact; a one-line script verifies them):

| n11(w) | count | description of the word (cyclic) |
|--------|-------|----------------------------------|
| 0 | 18 | no two adjacent 1s (independent sets of C_6: 1+6+9+2) |
| 1 | 18 | one run of 2 (6 words) or runs 2+1 (12 words) |
| 2 | 15 | one run of 3 (6), or runs 3+1 (6), or runs 2+2 (3) |
| 3 | 6 | one run of 4 (the 6 rotations of 111100) |
| 4 | 6 | one run of 5 (a single 0) |
| 5 | 0 | impossible |
| 6 | 1 | 111111 (all sectors triangular) |
| total | 64 | 2^6 |

So sh = 3 can only happen for the six words 111100, 110010, ... (rotations), whose
shared-ray set is three **consecutive** rays. L1 in the sharp form used below is:
sh <= 3, and sh = 3 forces the shared rays to be consecutive.

### 5.2 L2 — no sh = 3

**Case split by the number of host lines** (a host line is a line through P carrying a
shared segment; each host line has exactly two rays at P, so it carries at most two
shared segments).

| Case | Host lines | Ray configuration | Why impossible |
|------|------------|-------------------|----------------|
| (3,0,0) | 3 lines, one segment each | one ray on each of A, B, C; up to relabelling rays r_1, r_2, r_3 | d(r_1,r_2) = 1, so T_1 ∩ T_2 = {1,2} != empty; S2 at d = 1 |
| (2,1,0) | 2 lines, distribution 2+1 | the two on one line are opposite (d = 3); the third has distance 1 or 2 from one of them (check: rays 1,4 plus 2 or 5 gives distances 1 and 2) | one pair at d ∈ {1,2}; S2 |
| (1,1,1) | 3 lines, one each | any transversal of the three opposite pairs {1,4},{2,5},{3,6} | the opposite relation is a perfect matching, so a 3-element transversal contains a pair at distance 1 or 2; S2 |

**Sector-word form.** sh = 3 means w is a rotation of 111100; the shared rays are
three consecutive rays (say r_2, r_3, r_4), which contains the adjacent pair r_2, r_3
and the distance-2 pair r_2, r_4. Both violate S2. The sector data are: sigma_1,
sigma_2, sigma_3, sigma_4 triangular, sigma_5, sigma_6 not; the three shared segments
sit on r_2, r_3, r_4 with far vertices u_2, u_3, u_4 and witness lines D_2 (through
u_1,u_2,u_3) and D_3 (through u_2,u_3,u_4) sharing the two points u_2, u_3, which is
the four-collinear-points contradiction of §4.2.

**Contradiction mechanism (uniform).** Any two of the three shared rays are at cyclic
distance <= 2 (pigeonhole on 6 rays and 3 lines), hence their witness triples
overlap, hence S2. No separate analysis of Q and of the far vertices R, S is needed:
the contradiction occurs at the shared vertex u_k of the two witness lines, before any
metric compatibility of the two segments can be considered.

**Counts.** C(6,3) = 20 ray triples; 0 of them are pairwise at distance 3. Words with
n11 = 3: 6; all excluded. So L2 holds.

### 5.3 L3 — sh = 2 only as two sides of one line

**Case split by host lines.**

| Case | Host lines | Ray configuration | Verdict |
|------|------------|-------------------|---------|
| (2,0) | one line, both rays | r_i and r_{i+3}: opposite rays of one line | allowed — this is the conclusion |
| (1,1) | two lines, one each | distance d ∈ {1,2} (d = 3 would mean the same line) | excluded by S2: d = 1 gives T_i ∩ T_j = {i,i+1}; d = 2 gives T_i ∩ T_{i+2} = {i+1} |

**Positions of Q and of R = B∩D, S = C∩D in the allowed case.** For the shared
segment on r_i (i = 1, say, on line A): Q = u_1, R = u_6, S = u_2, the triangles are
(A,B,D_1) = (P,Q,R) and (A,C,D_1) = (P,Q,S), with Q between R and S on D_1. For the
segment on r_4 (the opposite ray of A): Q' = u_4, R' = u_3, S' = u_5 on the witness
line D_4, with the analogous order. The two witness lines D_1 and D_4 are distinct
(their u-sets {6,1,2} and {3,4,5} are disjoint), and in a valid arrangement they meet
at a simple point (if their intersection lay on a third arrangement line, that point
would be a multiple point different from P, violating H2). Their intersection point is
therefore unconstrained by the lemma; no contradiction arises, which is exactly why
the configuration exists (census: 99/99 samples with sh = 2 have both segments on one
line and on opposite rays).

**Contradiction mechanism for the excluded cases.** Same as L2: overlapping witness
triples force a second multiple point (or four collinear points).

**Counts.** 15 ray pairs = 6 at distance 1 + 6 at distance 2 + 3 at distance 3. Only
the 3 opposite pairs survive; they are exactly the three unordered pairs of sides of
A, B, C. Sector words: n11 = 2 has 15 words; the 3 words with shared rays at
distance 3 are 101101, 110110, 011011 (one per opposite pair); the other 12 words
have adjacent shared rays and are excluded. This reproduces the census fact r = 4,
c = 2 for every sh = 2 sample: the word has exactly four 1s.

### 5.4 L4 — conclusion

sh <= 2 by L2 and L1; if sh = 2 the two shared segments lie on opposite rays of one
host line by L3. ∎

Dependencies used: Lemma B (sh = n11(w), segment = [P,u_i]); S1 (witness line);
S2 (overlap exclusion); elementary counting. Lemma A is used only to know that every
shared segment is incident to P (so that the local analysis at P is exhaustive).

---

## 6. Finite combinatorial objects and their counts

Everything that has to be enumerated, with exact sizes. None of these enumerations is
load-bearing once S1–S3 are accepted; they are the independent verification layer.

| Object | Count | Comment |
|--------|-------|---------|
| sector words w ∈ {0,1}^6 | 64 | 2^6 |
| distribution by n11 | 18, 18, 15, 6, 6, 0, 1 | table in §5.1 |
| words with n11 = 3 | 6 | rotations of 111100; shared rays consecutive |
| words admissible after S2 | 39 | 18 (sh=0) + 18 (sh=1) + 3 (sh=2) |
| words excluded by S2 | 25 | 12 (n11=2) + 6 (n11=3) + 6 (n11=4) + 1 (n11=6) |
| ray pairs | 15 = 6 + 6 + 3 | by distance 1, 2, 3 |
| ray triples | 20 | 0 pairwise at distance 3 |
| admissible shared-ray sets | 4 | empty set and {1,4}, {2,5}, {3,6} |
| local models, one shared segment | 24 labelled, 1 up to D_6 | i (6) × R/S assignment (2) × order on D (2) |
| local models, two shared segments | 3 distance classes, 1 surviving | d = 1, 2 excluded; d = 3 allowed |
| orders of R, Q, S on D | 2 | R–Q–S and S–Q–R; reflection-equivalent |
| binary necklaces of length 6 | 14 | bracelets: 13 (context only) |
| exhaustive (word, pair) checks if brute-forced | 64 × 15 = 960 | 39 words admissible, 921 failures are Lemma B/S2 violations |

A verification script needs only: (a) enumerate the 64 words, compute n11 and the
shared-ray set, check `len(shared) == n11`; (b) for every word with n11 >= 2, check
that some pair of shared rays has distance <= 2 (equivalently: no word with n11 >= 3
survives). Both are milliseconds of exact integer arithmetic and do not depend on any
geometry.

---

## 7. What is proved, what is not, and the smallest sub-lemma

### 7.1 Proved

- Lemma A (imported; short proof included in §1) and Lemma B (imported; machine-checked
  on 450 triple points, 0 mismatches).
- S1 (witness line), S2 (overlap exclusion), S3 (hexagon pigeonhole), hence L4.
- The case analyses L1, L2, L3 in the requested form, each consistent with the counts
  of §6.
- F1 of the fallback route (§8).

### 7.2 Not proved / needs care

- (u1) **Formal write-up of Lemmas A and B.** They are proved in prior work, but this
  document imports them. No gap is known; the only nontrivial point in B is that a
  triangle using [P,u_i] must be one of the two sector triangles, which follows from
  the local structure of faces at a segment.
- (u2) **H2 is essential.** The lemma is false if a 4-fold point is allowed anywhere:
  a single 4-fold point already has c = 3, sh = 3, r = 5 (subagent_04 §1.4, exact
  sample). Every use of "u_k is simple" in S1 and S2 is a use of H2. In the t3 = 1
  case the segment identity S = 224 - 3*t3 rules out 4-fold points, so H2 is
  legitimate there, but it must be stated explicitly in any reuse of the lemma.
- (u3) **The naive L1 is invalid without L1a.** The statement "distinct shared segments
  consume disjoint sectors" fails for adjacent shared rays (they share sigma_k). The
  correct chain is L1a (= S2 at distance 1) then counting. If one wants L1 independent
  of the spine, L1a must be proved separately; as written it is the d = 1 case of S2.
- (u4) **Bookkeeping caveat.** S = 224 - 3*t3 counts triple points with weight 1; a
  4-fold point would contribute 8. So the t3 = 1 case is genuinely the "one triple
  point, all else simple" case, not an arbitrary arrangement with one triple point.
- (u5) **The realizability of the surviving configuration is not proved here** (and is
  not needed): the lemma only asserts that sh = 2 forces the opposite-ray structure.
  That the structure is realizable is confirmed by the verified T = 72 example and by
  99/99 census samples; no proof of existence is required for the counting application.

### 7.3 Smallest sub-lemma to attack first

**S1-0.** *Let u_i be a simple vertex on ray r_i of the triple point P, and suppose the
two sectors adjacent to r_i are triangular. Then the two third sides [u_{i-1}, u_i]
and [u_i, u_{i+1}] lie on one line.*

This is the atomic step: four lines (A_{i-1}, A_i, A_{i+1} and the common third-side
line), one use of "exactly two lines through a simple point", no counting, no case
split. Everything else in the proof is either bookkeeping (Lemma B) or the pigeonhole
S3. It is also the step to formalize first in any proof assistant, because its failure
mode (u_i multiple) is exactly the hypothesis (u2) that must be tracked.

Second smallest: **S2-0**, "two adjacent shared rays are impossible" (the d = 1 case),
which is S1-0 applied twice plus the observation that u_{i-1} and u_{i+2} are on the
same line.

---

## 8. Fallback route: m >= sh + 3

Recall the identity for t3 = 1: S = 221, 3T = used + sh, m = S - used, hence
m = 221 - (3T - sh) = 2 + sh at T = 73. So at T = 73 the number of missing segments is
*exactly* 2 + sh, and any proof of m >= sh + 3 closes the case without the structure
lemma. (Consistency: the endpoint bound gives m >= 5; combined with the main route
sh <= 2 it gives m >= 5 = sh + 3 for sh <= 2. So the fallback only has to handle
sh >= 3, i.e. sh = 3 or 4 at T = 73.)

### 8.1 F1 — the segment beyond Q is missing (proved)

**Lemma F1.** Let [P,Q] be a shared segment on line A, with far vertex Q = A ∩ D,
and let [Q, A+] be the segment of A immediately beyond Q (away from P). Then
[Q, A+] is not used by any triangle; in particular it is missing.

*Proof.* Suppose a triangle uses [Q, A+]. Let F be the face adjacent to [Q, A+] on the
side of that triangle. F has [Q, A+] as an edge. At Q the four rays are QP, QA+ on A
and QR, QS on D, alternating; the rays adjacent to QA+ are QR and QS. So the other
edge of F at Q is [Q, x] with x on ray QR or ray QS. The nearest vertex on ray QR is
R (because [Q,R] is a side of the face (P,Q,R), so it has no interior vertex), and
similarly the nearest vertex on QS is S. Hence x = R or x = S, and F uses [Q,R] (or
[Q,S]).

F is distinct from (P,Q,R): (P,Q,R) lies in the sector between QP and QR, on the other
side of D from the sector between QR and QA+. Hence the segment [Q,R] is a side of two
distinct triangles, (P,Q,R) and F: it is shared. But Q and R are simple points (P is
the only multiple point, and Q, R != P), contradicting Lemma A. Therefore no triangle
uses [Q, A+]. ∎

Consequently, for each shared segment [P,Q] on line L, the segment of L immediately
beyond Q is missing. Distinct shared segments give distinct such segments (they lie on
different lines, or on different rays of one line and are disjoint), so

  **F2.** m >= sh + b, where b is the number of missing segments not of the form
  [Q, L+] over all shared segments.

### 8.2 F3 — b >= 3: open

This is the only unproven step of the fallback. Two candidate mechanisms, both
needing work:

- (a) **Endpoint discharge.** The endpoint lemma supplies one missing segment per
  "single endpoint" of the perfect lines that avoid all multiple points; with q
  imperfect lines and q <= m, this gives m >= (16 - 3)/3 = 13/3, i.e. m >= 5. To get
  b >= 3 one would have to show that at most sh - 2 of the endpoint witnesses are of
  the form [Q, L+]. Caution: the verified T = 72, sh = 2 example has m = 7, so any
  proposed inequality must be checked against it; the naive count "13 perfect lines
  each witness 1 endpoint, each missing segment absorbs at most 2" overcounts, because
  q can be as large as m and the number of contributing lines is only 13 - q.
- (b) **Per-host-line count.** Each of A, B, C has 13 segments. F1 accounts for at
  most two of them per host line. A direct count of used segments on the three host
  lines would give b >= 3 if one can show that at least 3 host-line segments outside
  the F1 list are unused; this requires controlling triangles that do not contain P,
  which is the hard part.

Status: F1 and F2 are proved; F3 is open. F1 + F3 would give m >= sh + 3, which at
T = 73 contradicts m = 2 + sh, closing t3 = 1 without the structure lemma. This route
is strictly stronger than needed and is best kept as a backup; the main route (S1–S3)
is complete.

---

## 9. Verification checklist and risks

1. **S1 on the verified example.** The exact T = 72, one-triple-point configuration
   (lines (1,6,24), ..., last line (15,-15,-361), triple point (86/5, -103/15),
   r = 4, c = 2) should exhibit two witness lines through the two pairs of adjacent
   far vertices; the sector word should be 101101 or a rotation (four 1s), matching
   the r = 4 census row.
2. **Word table.** Run the 64-word enumeration and the 15-pair distance table; check
   39 admissible words and the 3 surviving sh = 2 words.
3. **F1 on the example.** Identify the two far vertices Q, Q' and check that the
   segments beyond them on their host lines are among the m = 7 missing segments.
4. **Risks.** (i) Parallel lines would break "a line meets each of A, B, C once" and
   the ray-set argument in S2; H1 is essential. (ii) A 4-fold point breaks S1 step 3;
   H2 is essential and is guaranteed in the t3 = 1 case by the segment identity.
   (iii) A triple point at infinity (parallel class) is excluded by H1.
5. **Formalization order.** S1-0 → S2-0 → S1 → S2 → S3 → L4; then the L1–L3 case
   tables as independent checks; then F1, and F3 only if the fallback is needed.

---

## 10. Summary

- The target lemma is true and is proved by S1 (each shared ray has a witness line
  through its three far vertices) and S2 (two shared rays cannot have overlapping
  witness triples), followed by a pigeonhole on the hexagon: shared rays are pairwise
  at distance 3, hence at most two, and any two are opposite rays of one line.
- The requested ladder L1–L4 is the same proof read as three distance cases:
  d = 1 gives L1a and hence sh <= 3; d ∈ {1,2} gives L2; d = 3 gives L3 and the
  structure. The naive sector count alone is not sufficient (adjacent shared rays
  share a sector); the missing input L1a is exactly S2 at d = 1.
- All finite objects are tiny: 64 sector words, 15 ray pairs, 20 ray triples, 24
  labelled local models collapsing to 1 up to symmetry.
- The only unproven statement in this document is F3 of the fallback (§8.2); it is not
  needed for the main route.
