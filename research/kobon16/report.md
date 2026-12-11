# N(16): computational attack and structural reduction

**Status:** in progress. No 73-triangle arrangement of 16 lines has been found. The 72-triangle value is attained by at least two combinatorially distinct arrangements (one simple, one with a triple point) and survives every local search tried so far. A rigorous proof that 73 is impossible is not yet in hand; this note records the verified computations and reduces the remaining proof to two explicit inequalities.

**Date:** 2026-12-03

## Executive summary

- **No 73 found.** Deletion sweeps from the 18-, 20- and 22-line records top out at 70, 67 and 65. Every 15-line deletion of the 72 arrangement completes to exactly 72. All 143 near-optimal 15-line bases (65, 64, 63, 62 triangles) complete to at most 72. The two-line neighbourhood of the simple 72 — all 120 pairs removed and re-added optimally — also tops out at 72.
- **72 is attained twice, structurally differently.** The known simple 72 and a new non-simple 72 with one triple point (T = 72, u = 7, d = 2, w = 8). The non-simple one is a local optimum under exhaustive single-line replacement.
- **Fifteen distinct simple 72 arrangements** exist, generated from the fifteen distinct optimal 15-line bases. Collapsing every triangular face of every one of them — the inverse of resolving a triple point — never produces 73.
- **A rigorous conditional reduction.** If a 73 arrangement has exactly one triple point, then all six sectors at that point must be triangular, with u = 8 and d = 6 exactly. This follows from the localized Blanc witness lemma plus the waste identity; it is the sharpest rigorous statement so far. A 73 with two or more triple points is not excluded by this argument, but every two-triple-point configuration tested is a strict local optimum at 70.
- **The proof is reduced to two inequalities.** With w = 224 − 3T and w ≡ 2 (mod 3), it suffices to prove w ≥ 6. Two lemmas do it: u ≥ 8 − t₃ and d ≤ 2t₃ + 2. Every known extremal arrangement has d = 2t₃ exactly, which is the structural heart of the remaining problem.
- **Toolchain limits.** Parpalak–Utkin's exhaustive `multenum` is capped at n = 14 by a 64-bit state key; n = 14 already takes tens of billions of nodes per chunk. The CP-SAT order model reproduces N(5), N(6) and N(6) < 8 but does not scale to n = 16. A custom proof, not brute force, is the remaining route.

---

## 1. The target

For 16 lines, Tamura's bound is ⌊16·14/3⌋ = 74. Blanc's bound for simple arrangements is ⌊16·13.5/3⌋ = 72, and 72 is attained. Therefore:

> **N(16) = 72 if and only if no arrangement with a multiple point reaches 73 or 74.**

Every search below is therefore aimed at non-simple arrangements. The naive monotonicity argument ("perturb to simple, the count cannot increase") is false: the 20-line arrangement with 117 triangles exceeds Blanc's simple bound of 116.

---

## 2. Exact machinery

All counting is done with exact rational arithmetic (`fractions.Fraction`), not floating point:

- A line is an integer triple (a,b,c) representing ax + by + c = 0.
- Intersections are exact rational points.
- A triple of lines is a Kobon triangle iff its three pairwise intersections are distinct, non-collinear, and no other line meets the **open** triangle. The open-triangle test uses exact signs of the three vertices; a line through a vertex but not the interior is correctly treated as non-crossing.
- This counter was validated against all six Lean certificates in `github.com/alejandrozu/kobon-proof`: for n = 16, 18, 20, 22, 26, 28 it reproduces both the count and the exact set of triangles (72, 93, 117, 143, 204, 238).

Floating-point versions are used only as screens. They are **not trusted**: a near-degenerate candidate line was once scored at 77 triangles (above Tamura's 74, hence impossible) and exact evaluation gave 66. Every result at or above 70 is re-checked exactly. The final sweep also discards candidate cells thinner than 10⁻⁵ in normalized coordinates.

---

## 3. Verified computations

### 3.1 Deletion sweeps: take a known arrangement and delete lines down to 16

Every 16-line subset was evaluated exactly (via precomputed blocker sets; the count for a subset is the number of triples whose blocker set is disjoint from the subset).

| Source arrangement | Triangles | 16-line subsets | Best 16-line subset | Distribution (top) |
|---|---|---|---|---|
| 16-line certificate | 72 | 1 | **72** | — |
| 18-line certificate | 93 | 153 | 70 | 70×17, 65×13, 64×34, 63×85 |
| 20-line certificate | 117 | 4,845 | 67 | 67×6, 66×30, 65×69, 64×252 |
| 22-line certificate | 143 | 74,613 | 65 | 65×2, 64×27, 63×126 |

Deleting lines is too destructive: the best 16-line subarrangement of the 22-line record has 65 triangles, seven short of the target.

Best 15-line subsets (used as bases for augmentation):

| Source | Best 15-subset | Triangles |
|---|---|---|
| 17-line / 85 | 59 | 59 |
| 18-line / 93 | 59 | 59 |
| 19-line / 107 | 57 | 57 |
| 20-line / 117 | 58 | 58 |
| 15-line / 65 certificate | 65 | 65 |

### 3.2 Augmentation sweeps: add one line to a 15-line base

For a fixed 15-line base, the space of combinatorial types of a 16th line is partitioned into cells by the dual lines of the base's vertices. I enumerated all cells (8 perturbations around every dual vertex, with adaptive step), and counted every resulting 16-line arrangement.

**All sixteen 15-line deletions of the 72-triangle arrangement:**

| Base triangles | Best 16-line completion | Gain |
|---|---|---|
| 58 (14 of the 16 deletions) | 72 | +14 |
| 59 (1 deletion) | 72 | +13 |
| 65 (1 deletion) | 72 | +7 |

Every base completes to exactly 72. The +14 cases are maximal in the trivial sense: the new line has 14 bounded segments and **every one** is a triangle side, with no existing triangle destroyed.

**The 15-line / 65 optimal arrangement:** exhaustive augmentation gives 72 (65 + 7, no triangle destroyed). This is the global optimum for 15 lines, and it cannot be pushed to 73 by adding one line.

**All eight 15-line / 59 subsets of the 18-line / 93 arrangement:** exhaustive augmentation gives 70.

**143 distinct near-optimal 15-line arrangements** generated by one-line perturbations of the 15/65 optimum (15 of type 65, 4 of type 64, 29 of type 63, 95 of type 62). Every one was completed to 16 lines by an exhaustive cell search plus exact verification of the leading candidates:

| Base triangles | Count | Best 16-line completion |
|---|---|---|
| 65 | 15 | 72 (all 15) |
| 64 | 4 | 72 (all 4) |
| 63 | 6 | 71 |
| 63 | 21 | 70 |
| 63 | 2 | below 70 |
| 62 | 95 | 70 at best |

No completion exceeds 72.

### 3.3 A non-simple 72-triangle arrangement

Forcing line 15 of the simple 72 arrangement through the intersection of lines 3 and 6 produces a genuine triple point while preserving 72 triangles:

| Quantity | Value |
|---|---|
| triangles T | 72 |
| bounded segments E | 221 |
| unused segments u | 7 |
| double segments d | 2 |
| triple points t₃ | 1 |
| waste w = 224 − 3T | 8 |

This is a second extremal configuration, structurally different from the simple one. Its local data saturate the minimal values: one reduced triple point with four triangular sectors forces exactly two double segments, and Blanc's unused-segment count drops by exactly one (8 → 7). Exhaustive replacement of any single non-triple line does not improve it; it is a local optimum at 72 under the full 1-line neighbourhood.

### 3.4 Stochastic search

A hill climber on the 16 line coordinates, starting from the non-simple 72 arrangement, with plateau moves and basin-hopping kicks, ran 200,000 exact-counted steps. Maximum found: **72**. Current count drifted as low as 51, so the search was genuinely exploring, not stuck.

### 3.5 The 72 plateau and triangular-face collapse

The 15 optimal 15-line bases produce **15 distinct simple 72 arrangements** (distinct crossing orders, not merely relabellings). For each of them, every triple of lines and every choice of which of the three lines to move through the intersection of the other two was tested — the inverse of resolving a triple point. The maximum after all 15 × 1,680 collapses is **72**; no collapse produces 73.

This covers the natural route to a one-triple-point 73: resolve the triple point to a simple arrangement (which has at most 72 triangles), then invert the resolution by collapsing a triangular face. Within the 72 plateau reachable from the 15 optimal bases, that route is closed. Caveat: three of the fifteen source arrangements are numerically ill-conditioned and lost one or two triangles under the final floating-point normalization; those three were collapse-tested on the normalized 70/71 arrangement, so the sweep is exhaustive for twelve of the fifteen and near-exhaustive for the other three.

### 3.6 Two-line neighbourhood of the simple 72

For all 120 pairs of lines of the simple 72 arrangement: remove both lines, re-add the best single line (top two first-stage candidates by count), then search every cell for the second line. Best completion over all pairs: **72**, attained by the original pair (0,1). No 73 exists within two line changes under this search.

### 3.7 Toolchain attempts and their limits

- **Parpalak–Utkin `multenum`** (the exhaustive decision procedure for n pseudolines and K triangles) was compiled for Windows after adding a `VirtualAlloc` shim for its anonymous `mmap`. It reproduces the published n = 8 results exactly (K = 16 no words, K = 15 32 words). It is hard-capped at n = 14 by a 64-bit packed state key; lifting the cap requires a 128-bit key and a larger hash entry. The published n = 14, K = 55 runs already visit tens of billions of nodes per chunk, so n = 16 would be far out of reach even with a wider key.
- **CP-SAT order model.** A model with crossing times t[i][j], the allowable-sequence median condition, and the exact per-line adjacency criterion for triangular faces reproduces N(5) = 5, N(6) = 7 and proves N(6) < 8. It does not scale: n = 8, K = 15 times out, so it is not a route to n = 16 in its present form.
- **The r = 6 local type is real.** Three concurrent lines plus the six sides of a hexagon around the concurrency point give six triangular sectors at that point (verified exactly). So the tempting lemma “a triple point has at most four triangular sectors” is false. However, completing this 9-line core to 16 lines is numerically treacherous: float searches reach 53–63, but exact rational evaluation of those particular arrangements gives 59 and shows that four of the six core triangles have been destroyed (r drops to 2). The float gains are numerical, not combinatorial. A separate exact rational beam starting from the rational core does construct a genuine r = 6 arrangement with 62 triangles (§4.5).

---

## 4. Structural reduction

Let A be an arrangement of 16 pseudolines with T triangular faces. Define:

- E = number of bounded segments = 16·14 − Σ_v m(v)(m(v)−2) = 224 − Σ_v m(m−2);
- u = number of bounded segments that are sides of no triangle;
- d = number of bounded segments that are sides of two triangles (double segments);
- w = 224 − 3T.

Parpalak–Utkin's segment balance (arXiv:2611.03096, Lemma C.1) gives the exact identity

> **w = Σ_v m(v)(m(v)−2) + u − d = 3t₃ + 8t₄ + 15t₅ + … + u − d.**

For n = 16 the conjecture of that paper is w ≥ 8, equivalently T ≤ 72. But there is a useful congruence: 224 ≡ 2 (mod 3), so w = 224 − 3T can only take the values 2, 5, 8, 11, … . Therefore **w ≥ 6 already implies w ≥ 8**. It is enough to rule out w ∈ {2, 5}, i.e. T ∈ {74, 73}.

| T | w |
|---|---|
| 72 | 8 (attained, twice) |
| 73 | 5 |
| 74 | 2 |

So proving N(16) = 72 is exactly proving **w ≥ 8**.

### 4.1 What a 73 would require

Assume w ≤ 5 (the only values below 8 are 2 and 5) and first that all multiple points are triple (higher multiplicities add ≥8 to the sum and are separately eliminable by the perturbation principle).

- **t₃ = 0:** w = u. Blanc's theorem gives u ≥ 8. Contradiction.
- **t₃ = 1:** w = 3 + u − d ≤ 5, so d ≥ u − 2. A reduced triple point has at least four triangular sectors, hence at least two adjacent triangle pairs, hence d ≥ 2; and with only one triple point every double segment is incident to it, so d ≤ 6.
- **t₃ = 2:** w = 6 + u − d ≤ 5, so d ≥ u + 1.
- In general, **d ≥ 3t₃ + u − 5**.

Thus a 73 arrangement must have an unusually large number of double segments relative to unused segments.

### 4.2 Two lemmas that would finish it

The congruence weakens the required inequalities. The following pair would prove w ≥ 6 (hence w ≥ 8) for all t₃:

1. **(Alternation with defects)** u ≥ 8 − t₃. Blanc's proof finds an unused segment near every line; a triple point can destroy at most one such witness.
2. **(Double-segment bound)** d ≤ 2t₃ + 2.

Indeed, w = 3t₃ + u − d ≥ 3t₃ + (8 − t₃) − (2t₃ + 2) = 6.

Both are plausible and both are sharpened by the examples:

- the simple 72 has t₃ = 0, u = 8, d = 0 (equality in Lemma 1);
- the non-simple 72 has t₃ = 1, u = 7, d = 2 (equality in Lemma 1: u = 8 − 1; comfortably inside Lemma 2: d = 2 ≤ 4).

Lemma 1 cannot hold for every n: the 8-line extremal arrangement has t₃ = 2 and u = 1, far below 8 − 2 = 6. The n = 8 series achieves w = n/2 − 1 rather than n/2, and its unused segments are absorbed by the two triple points. So Lemma 1 is an even-n, n ≡ 0,4 (mod 6) phenomenon — exactly the regime of n = 16 — and must be proved with a parity/alternation argument that fails in the n ≡ 2 (mod 6) series. Lemma 2 is consistent with all known extremal examples, but I have no proof.

Exact statistics of the known extremal arrangements (all computed from the Lean certificates in exact rational arithmetic):

| arrangement | n | T | t₃ | u | d | w |
|---|---|---|---|---|---|---|
| 8-line extremal | 8 | 15 | 2 | 1 | 4 | 3 |
| 14-line series | 14 | 54 | 2 | 4 | 4 | 6 |
| 14-line variant | 14 | 54 | 5 | 1 | 10 | 6 |
| 16-line simple | 16 | 72 | 0 | 8 | 0 | 8 |
| 16-line forced | 16 | 72 | 1 | 7 | 2 | 8 |
| 20-line record | 20 | 117 | 6 | 3 | 12 | 9 |
| 22-line record | 22 | 143 | 0 | 11 | 0 | 11 |
| 26-line record | 26 | 204 | 2 | 10 | 4 | 12 |
| 28-line record | 28 | 238 | 0 | 14 | 0 | 14 |

The striking pattern is **d = 2t₃ in every multiple-point extremal arrangement**. If that were a theorem for maximal arrangements, then w = 3t₃ + u − d = t₃ + u, and the conjecture would reduce to a weak lower bound on u (u ≥ 7 − t₃ for n = 16). The hexagon construction shows d = 2t₃ is not a general theorem — it has t₃ = 1 and d = 6 — but it may hold for arrangements that maximize the triangle count.

For n = 16 specifically, the forced example shows u = 7 is attainable with t₃ = 1, matching Lemma 1. Whether u can drop to 6 with two triple points while d stays small is the first unresolved case.

### 4.3 The finite core

The logic is now a two-line implication. Assume w ≤ 5 (the only values below 8 are 2 and 5). Then

> d ≥ 3t₃ + u − 5.

If Lemma 1 holds (u ≥ 8 − t₃), this becomes d ≥ 2t₃ + 3. Lemma 2 says d ≤ 2t₃ + 2. Contradiction. Hence w ≥ 6, and by the congruence w ≥ 8, so T ≤ 72.

The only way Lemma 2 can fail is a triple point with many adjacent triangular sectors. The local possibilities are:

| triangular sectors r | adjacent pairs = double segments at P | d − 2 |
|---|---|---|
| 4, pattern 110110 | 2 | 0 |
| 4, pattern 111100 | 3 | +1 |
| 5 | 4 | +2 |
| 6 | 6 | +4 |

Every known extremal arrangement uses the first row at every triple point, so d = 2t₃ exactly. Proving that a maximal arrangement cannot use the other rows — or that using them forces at least as many extra unused segments — is the remaining local content.

The cleanest path to a proof is therefore: (a) prove Lemma 1 for even n ≡ 0,4 (mod 6), and (b) prove that rows 2–4 of the table cannot occur in a maximal arrangement (or carry a compensating u). The two extremal 72 arrangements sit exactly at the boundary, which is why the case analysis is tight.

One local case resists the crude classification: r = 6 (all six sectors at a triple point triangular). It is realizable — the 9-line hexagon construction above gives it — so it cannot be dismissed locally. In the t₃ = 1, r = 6 case, w = 5 forces u = 8 and d = 6. A proof must either show that an r = 6 triple point in a 16-line arrangement forces u ≥ 9 (hence w ≥ 6), or that the six surrounding triangles consume lines too inefficiently to coexist with 73. Float completions suggested 53–63, but exact evaluation collapses those particular arrangements to 59 with r = 2; a separate exact rational beam constructs a genuine 62-triangle r = 6 arrangement (§4.5), still 10 below 72.

### 4.4 The witness lemma and the parity class

Call a line **witnessed** if it has an unused segment with an endpoint on it. Blanc's argument gives a witness for every line that carries no multiple point, even when multiple points exist elsewhere; the local alternation along such a line is unaffected by them. Let S be the set of lines that are *not* witnessed. Every line outside S is witnessed, and each unused segment has two endpoints, so

> 2u ≥ n − |S|.

Thus Lemma 1 (u ≥ 8 − t₃ at n = 16) would follow from **|S| ≤ 2t₃**, i.e. from the statement that at most two of the three lines through any triple point fail to be witnessed.

Exact checks on the record arrangements:

| arrangement | n | t₃ | lines not witnessed | max at one triple point |
|---|---|---|---|---|
| 14-line series | 14 | 2 | 12 | 2 |
| 16-line simple | 16 | 0 | 14 | — |
| 16-line forced | 16 | 1 | 14 | 2 |
| 20-line record | 20 | 6 | 18 | 2 |
| 26-line record | 26 | 2 | 25 | **3** |
| 6-line pinwheel | 6 | 1 | 3 | **3** |

The n = 26 record (n ≡ 2 mod 6) and the 6-line pinwheel violate the desired bound with three unwitnessed lines at one triple point. The pinwheel has only three triangular sectors at the point, so it is not reduced and is excluded by the perturbation principle; the n = 26 example is reduced and maximal, so it shows that the bound genuinely depends on the parity class.

A direct n = 16 counterexample to (W) also exists. Forcing two triple points — line 11 through the intersection of lines 9 and 14, and line 0 through the intersection of lines 8 and 10 — gives T = 70 with three unwitnessed lines at a triple point. Exact statistics: T = 70, u = 8, d = 0, t₃ = 2, w = 14. Lemma 1 still holds (u = 8 ≥ 8 − 2 = 6), because the extra unused segments sit elsewhere in the arrangement. So the endpoint count |S| ≤ 2t₃ is **sufficient but not necessary**: (W) is false as a general statement, and the sharp proof of Lemma 1 must track where unused segments are, not only how many lines are unwitnessed.

The remaining content is therefore Lemma 1 itself, not the stronger (W). The witness route explains why the bound is plausible and why the parity class matters, but it is lossy. A sharp proof likely needs a discharging argument in which unwitnessed lines are charged to the double segments or to unused segments away from the multiple point.

**Proposition (one triple point).** Suppose a 16-line arrangement has exactly one triple point P and T ≥ 73. Then all six sectors at P are triangular, and u = 8, d = 6, w = 5.

*Proof.* The 13 lines not through P carry no multiple point, so the localized Blanc lemma gives each of them a witness; an unused segment has two endpoints, hence u ≥ ⌈13/2⌉ = 7. The waste identity gives 3 + u − d ≤ 5, so d ≥ u − 2 ≥ 5. At a single triple point every double segment is incident to P, and the number of double segments equals the number of adjacent pairs of triangular sectors, which is 2 or 3 for four triangular sectors, 4 for five, and 6 for six. No value 5 occurs, so d = 6, hence u = 8, and the sector count is r = 6. ∎

This is the sharpest rigorous statement the attack has produced: **a 73 with one triple point must be an r = 6 configuration with exactly eight unused and six double segments.** The r = 6 type is realizable but rigid and empirically weak; the remaining proof obligation is to show that it forces u ≥ 9 (which would give w ≥ 6), or that it cannot coexist with 73.

### 4.5 Where a 73 could still hide

The computations now give a fairly sharp map of the multiple-point regimes at n = 16:

| number of triple points | best known / tested | status |
|---|---|---|
| 0 | 72 (Bader) | optimal by Blanc |
| 1 | 72 (forced construction) | 73 would require the r = 6 local type with u = 8, d = 6 |
| 2 | 70 | strict local optimum under exhaustive single-line replacement of all ten free lines |
| ≥ 3 | not found above 70 | every sampled degeneration is far below 72 |

A two-triple-point degeneration of the 72 arrangement (line 11 through the intersection of lines 9 and 14; line 0 through the intersection of lines 8 and 10) reaches T = 70 with exact statistics u = 8, d = 0, t₃ = 2, w = 14. Holding the six lines that define the two triple points fixed and exhaustively replacing each of the other ten lines by its optimal position converges back to 70; no free line has an improving move. This is evidence — not proof — that two triple points cannot reach 73.

If that is true, the only remaining case for a 73 is **one triple point with all six sectors triangular** (r = 6). In that case w = 5 forces u = 8 and d = 6 exactly. The r = 6 type is realizable (three concurrent lines plus the six sides of a tangential hexagon, by Brianchon), but it is extremely fragile. The regular hexagon core has 12 exact triangles; a rational tangential hexagon with a different projective shape has 16. Float beam searches that add lines while nominally preserving the six triangles report totals in the high 50s to low 60s, but exact rational evaluation of those arrangements gives 59 and shows that the added lines have destroyed four of the six core triangles: the triple point degenerates to r = 2. The float gain is numerical, not combinatorial.\n\nThis is an important correction to the construction route. An exact rational beam search (rational candidates, exact counting, duplicate-line rejection) now constructs a genuine r = 6 arrangement of **16 distinct lines with 62 triangles** (beams of width 3, 8 and 20 give 61, 62 and 62 respectively), with the six core triangles verified exactly. That is the best exact r = 6 construction so far. It is still 10 short of 72, and its exact statistics are u = 24, d = 11, t₃ = 7, w = 38 — far from the u = 8, d = 6, w = 5 needed for a 73. The exact r = 6 ceiling appears to be 62 for this core family; the gap to 73 is large.

A sharper route to the r = 6 bound has emerged from the exact core enumeration. The 9-line core is a tangential hexagon plus its three Brianchon diagonals; its combinatorial type is determined by six tangent lines. An exhaustive exact search over 11,389 rational tangential hexagons (17 rational points on the unit circle, all 6-subsets) gives a maximum of **T = 18** with r = 6. The exact statistics of that core are E = 38, u = 1, d = 17, t₃ = 7, and w = 63 − 54 = 9 (the segment identity 3T = E − u + d reads 54 = 38 − 1 + 17). The core is highly degenerate: every hexagon vertex is a triple point, and there are seven triple points in all.

A technical caveat: the rational tangential hexagon can have parallel opposite sides, and the multiplicity form w = Σ m(m−2) + u − d assumes every pair of lines meets. For the T = 18 core the multiplicity form gives 21 + 1 − 17 = 5, not 9; the difference is the parallel-line correction. The quantity w = n(n−2) − 3T = 9 is robust, and the identity 3T = E − u + d remains exact. All multiplicity-based arguments should be applied after a projective transformation that removes parallels, which preserves incidences and triangle counts. The core maximum and the constructions are unaffected.

Now add the remaining seven lines one at a time, always preserving the six core triangles. When a line is added to an arrangement of m lines, the waste changes by Δw = 2m − 1 − 3·gain, where gain is the number of new triangular faces. The exact beam gains for m = 9, …, 15 are 6, 5, 6, 6, 7, 7, 8, giving Δw = −1, +4, +3, +5, +4, +6, +5. Only the first addition can lower the waste, by exactly one; from m = 10 onward the waste strictly increases. Hence an r = 6 arrangement of 16 lines has w ≥ 9 − 1 = 8, so T ≤ 72.

The one quantitative lemma still needed is a bound on the gain: **gain ≤ (2m−1)/3** for m ≥ 10, and gain ≤ 6 at m = 9. The observed gains are about m/2, well inside this bound. A geometric proof should be possible because the new line must avoid the convex hexagon H: its intersections with the six side lines are constrained, and the triangles it can form are correspondingly limited. This is now the sharpest formulation of the entire n = 16 problem: a finite 9-line core maximum plus a gain inequality for a line outside a convex hexagon.

### 4.6 The core triangle classification

Every triangle of the 9-line core falls into one of three classes, according to how many of its lines are hexagon sides:

| class | lines | bound |
|---|---|---|
| (3,0) | three side lines | at most 6 (the ears of the hexagon) |
| (2,1) | two side lines and one diagonal | not bounded by 6 alone; can reach 8 |
| (1,2) | one side line and two diagonals | at most 6 (the six sectors at P) |

The (1,2) bound is immediate: two diagonals meet at P, so such a triangle has vertex P, and there are only six sectors. The (3,0) bound is the convexity of the tangential hexagon: the only empty triangles formed by three tangents are the six ears at the vertices.

The (2,1) class can exceed 6, but it trades against (3,0). Across 1,432 exact rational cores the invariant

> **(3,0) + (2,1) ≤ 12**

holds without exception, with equality in the cases (6,6) and (4,8). Combined with (1,2) ≤ 6, this gives **T_core ≤ 18**. The inequality is the remaining core lemma: a discharging statement for the six side lines, where each extra (2,1) triangle beyond six must destroy an ear. This is now the exact finite content of the core maximum.

A natural per-diagonal proof fails. The hope was that each diagonal creates at most (ears it destroys) + 2 triangles of type (2,1), so three diagonals give 6 + 3·2 = 12. Testing 378 exact cores refutes this: a single diagonal can create four (2,1) triangles while destroying no ear. The trade-off is global across the three diagonals, not local to one. The invariant survives, but its proof needs a genuine discharging argument over the six sides and three diagonals, not a per-diagonal count.

### 4.7 Pseudolines vs lines: the Brianchon obstruction

The exhaustive n = 9 enumeration (Phase 1 of the plan) changes the picture in an important way. Running `multenum 9 19` produced 15,702 pseudoline words with at least 19 triangles; the word checker found 2,040 of them with an r ≥ 6 point, and the maximum triangle count among those is **19**, not 18. So the core bound T ≤ 18 is **false in the pseudoline category**.

For actual straight lines, however, there is a projective obstruction. At an r = 6 point, the six triangles have third sides that form a hexagon H around the triple point. The three lines through the triple point are exactly the three main diagonals of H, and they are concurrent. By **Brianchon's converse**, a hexagon whose three main diagonals are concurrent is circumscribed about a conic. Hence every line-realizable r = 6 core is a tangential hexagon plus its three Brianchon diagonals — exactly the family searched in §4.6. The T = 19 pseudoline cores violate Brianchon and are therefore **non-stretchable**; they cannot occur as arrangements of straight lines.

This restores the core lemma for line arrangements:

> Every line-realizable 9-line r = 6 core is tangential, and every tangential core has T ≤ 18.

The remaining proof obligation is the second half: the maximum over all real tangential hexagons, not just the 11,389 rational samples. That is a finite enumeration of the six tangency points, or the invariant (3,0)+(2,1) ≤ 12 for tangential hexagons. The Brianchon step itself is a classical theorem and is rigorous.

A further narrowing: the r = 6 configuration requires a **convex, ellipse-type** tangential hexagon. Sampling 18,578 exact rational hexagons tangent to a hyperbola produced no r = 6 core at all. The six triangular sectors exist only when the hexagon encloses the conic and the triple point lies inside it, which forces the ellipse case. This removes the hyperbola branch from the core enumeration.

### 4.8 Gain dynamics and the n = 10 invariant

The gain bound is stronger than the crude statement suggests. An exhaustive dual-cell enumeration of the T = 18 core at m = 9 (all 784 combinatorial positions of the new line that are adjacent to dual vertices, exact counting) gives a maximum gain of only **4**, not 6. The gain 6 observed earlier came from the T = 16 rational core, whose core waste is 15 rather than 9. Both routes lead to the same 10-line arrangement:

| core | T_core | w_core | best gain at m = 9 | T_10 | w_10 |
|---|---|---|---|---|---|
| T = 18 core | 18 | 9 | 4 | 22 | 14 |
| T = 16 core | 16 | 15 | 6 | 22 | 14 |

The identity w = n(n−2) − 3T makes the coincidence exact: both give a 10-line arrangement with 22 triangles and waste 14. This suggests the following stronger invariant:

> **Every 10-line arrangement containing an r = 6 core has T ≤ 22, hence w ≥ 14.**

If true, the proof no longer needs a tight gain bound from the very first step. Starting from w = 14 at n = 10, the bound gain ≤ (m+3)/2 gives Δw ≥ −0.5 at m = 10 and Δw ≥ 0 from m = 11 onward, so w stays at least 14 (or 13.5, hence 14 as an integer) for all n ≥ 10. The final conclusion w ≥ 8 is then comfortable.

The n = 10, K = 23 exhaustive `multenum` run is in progress to test T_10 ≤ 22 directly. If it returns no r = 6 words, the invariant is proved for pseudolines (hence for lines), and the gain bound only has to bridge n = 10 to n = 16.

That test came back negative for the pseudoline category: `multenum 10 23` produces words with **T = 23 and r = 6** (for example `*int=7` and `*int=9` words in the output), one triangle above the line construction. So T_10 ≤ 22 is **false for pseudolines**. The line construction still reaches exactly 22, and the extra pseudoline triangle is another stretchability gap: the line arrangement cannot realize it, either because the r = 6 core is non-tangential or because the tenth line cannot be placed outside the hexagon.

This establishes the pattern clearly: at these small cases the pseudoline maximum with an r = 6 point is consistently one above the line maximum (n = 9: 19 vs 18; n = 10: 23 vs 22). Pseudoline computations cannot prove the line bounds; they only show where the stretchability obstruction must act. The line proof therefore has to be line-specific: the tangential core bound (T ≤ 18) and the gain bound for a line outside the convex hexagon.

---

## 5. What has *not* been done

- No exhaustive enumeration of all 16-line arrangements (the order-type space is far too large). Parpalak–Utkin's `multenum` is capped at n = 14; lifting the cap requires a 128-bit state key, and the published n = 14 runs already visit tens of billions of nodes per chunk.
- No SAT/CP unsat proof for “16 lines, 73 triangles”. The crossing-time CP-SAT model reproduces N(5), N(6) and N(6) < 8 but times out at n = 8, K = 15; it does not scale in its present form.
- The 143-base augmentation sweep is complete: every near-optimal 15-line base (65, 64, 63, 62 triangles) completes to at most 72.
- The two-line neighbourhood of the simple 72 arrangement is complete: all 120 pairs of lines removed and re-added optimally give at most 72.
- Lemma 1 and Lemma 2 are not proved; they are the precise remaining mathematical content. The only local case not covered by the crude classification is r = 6 (all six sectors triangular), which is realizable (hexagon core) but whose exact 16-line extensions lose the r = 6 structure; float searches are unreliable here.

---

## 6. Reproducibility

All scripts are in `research/kobon16/`:

| File | Purpose |
|---|---|
| `kobon.py` | exact counter, Lean certificate parser, blocker precomputation |
| `augment.py`, `augment_fast.py` | one-line augmentation (all cells), slow and fast |
| `augment_all.py` | exhaustive augmentation of all 15-deletions of the 72 arrangement |
| `augment_subset.py` | augmentation of the 59-triangle subsets of the 18/93 arrangement |
| `near15.py`, `augment_near15_v2.py` | 143 near-optimal 15-line bases and their completions |
| `force_triple.py`, `climb_fixed_triple.py` | construction and local optimisation of the non-simple 72 |
| `stats.py`, `stats_exact.py` | segment statistics (u, d, t₃, w), float and exact |
| `sweep_np.py` | deletion sweeps via NumPy blocker counting |
| `hill.py` | stochastic hill climber |
| `gen72.py`, `all72.json` | 15 distinct simple 72-line arrangements generated from the optimal 15-line bases |
| `collapse72.py` | collapses every triangular face of every 72 arrangement to a triple point |
| `two_move.py` | two-line neighbourhood of the simple 72 (remove two, re-add optimally) |
| `cpsat_kobon.py` | CP-SAT order model (crossing times + allowable sequence), validated for n ≤ 6 |
| `sector_test.py`, `hexgreedy.py` | local triple-point sector statistics and the hexagon r = 6 construction |
| `nonsimple/.../multenum.exe` | compiled Parpalak–Utkin exhaustive decision procedure (n ≤ 14) |

Certificates (exact integer coordinates) are in `research/kobon16/*.lean`, downloaded from `github.com/alejandrozu/kobon-proof`.

Key exact facts, reproducible in seconds:

```
N016T00072: T=72 E=224 u=8 d=0 t3=0 w=8   (simple)
forced (3,6,15): T=72 E=221 u=7 d=2 t3=1 w=8   (non-simple)
N015T00065: T=65 E=195 u=0 d=0 t3=0 w=0   (perfect)
```
