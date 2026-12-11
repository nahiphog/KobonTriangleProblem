# Where the next low-hanging fruit is: the sh <= 2 lemma

## Answer

The next low-hanging fruit is the lemma:

> **Lemma (isolated triple point).** At an isolated triple point P, the total number of shared segments is at most 2, and sh = 2 occurs only as the two sides of a single line through P.

It is the last gap in the t3 = 1 case, and it is the smallest object the investigation has produced.

## Why it is low-hanging

1. **Small object.** At an isolated triple point there are only three lines A, B, C. Every shared segment lies on one of them (a shared segment is used by triangles (A,B,D) and (A,C,D), so it lies on A and uses B,C at P). The far vertex Q = A ∩ D is simple, because P is the only multiple point. The lemma is a statement about three host lines and simple far vertices.

2. **The proof style already works.** The corrected endpoint lemma was proved by the same move: two triangles sharing [P, Q] would need two distinct third lines through Q, impossible at a simple vertex. The sharing lemma should fall to the same "two third lines through a simple vertex" contradiction, applied to the common lines D of a putative second shared segment.

3. **The statement is sharp and verified.** The one-triple-point census (2935 exact samples) found sh in {0, 1, 2}, with sh = 2 only as the two sides of one line. This is not a range guess; it is a sharp local fact with a small case analysis behind it.

4. **The payoff is a whole case.** With sh <= 2, the repaired counting gives m = 2 + sh <= 4, contradicting the endpoint bound m >= 5. That closes t3 = 1 rigorously, with the endpoint lemma and the case table already in place.

## Proof strategy

### Step 1: sector counting gives sh <= 3

A shared segment on a ray needs both adjacent sectors at P to be free of sector triangles (its two triangles occupy those sectors). Distinct shared segments consume disjoint sectors, since a sector contains one face. With six sectors, sh <= 3.

### Step 2: exclude sh = 3

If sh = 3, all six sectors are free and the three shared segments consume them in three adjacent pairs, one pair per host ray. The three host rays must then alternate with the three pairs, so the host lines are A, B, C one each. Each shared segment on A has a common line D through Q on A; the two triangles (A,B,D) and (A,C,D) must be faces. The three common lines D_A, D_B, D_C must then be mutually consistent: each must cross the two sectors of its host ray without entering the triangles of the other two. The expected contradiction is that D_A must cross the sector pair of B or C, entering one of their triangles. This is a finite three-line compatibility check.

### Step 3: exclude sh = 2 on two different lines

If sh = 2 occurs on two different rays, their sector pairs are disjoint but not complementary; the two common lines must cross each other's triangles. The same compatibility check applies. The only surviving configuration is both sides of one line, which the census confirms.

### Fallback: the m >= sh + 3 refinement

For T = 73 the identity m = 2 + sh holds exactly, so any bound m >= sh + 3 is an immediate contradiction for every sh. If each shared segment can be shown to force an extra missing segment — for instance on its common line, beyond the two used segments near Q — then the lemma is bypassed entirely.

## What is not low-hanging

- **t3 = 6**: six triple points can cover all 16 lines, so no perfect line is guaranteed; lines through triple points have even flip counts, so parity gives nothing; the census bound sh <= 2*t3 fails there (sh = 14 > 12). Needs a new idea or an exhaustive search.
- **SAT encoding**: weeks of engineering; existing tools (KobonCNF pseudo-line tables; multenum MAXN = 14) cannot express 16 lines with triple points.
- **Affine Roudneff proof** (Felsner-Kriegel's omitted argument): makes the 74 bound self-contained but does not touch 72.
- **t3 = 2..5**: same local sharing analysis with more cases (two points, shared lines); medium, not low.

## Concrete next action

Write the three-line case analysis: split by the number of host lines among A, B, C (one, two, three), and in each case use the "two third lines through a simple vertex" contradiction on the common lines. If a case resists, test the m >= sh + 3 refinement computationally on the existing censuses.
