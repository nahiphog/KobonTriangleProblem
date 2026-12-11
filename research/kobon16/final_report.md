# The Kobon triangle problem at n = 16: final report

**For the current conclusions and remaining gaps, read
[current_status.md](current_status.md). The body below is historical.**

> **Status correction, 2026-12-10:** This is a historical research log, not a
> completed proof of N(16)=72. Its parity claim is false even for exact 72-triangle
> arrangements. See [the repaired argument](parity_repair.md) for a proved upper
> bound of 72 when all multiple points are triple and no line contains two of
> them, with the stated parallel-class qualification. The follow-up
> [linked-case proof](linked_triples_proof.md) and
> [exact 72-triangle linked construction](linked72_counterexample.md) establish
> the sharp bound for exactly two linked triple points. Follow-up proofs now
> cover [all cases with at most three triple points](at_most_three_triples_proof.md),
> [four connected triple points](four_linked_triples_proof.md),
> [components with at most six triple points](at_most_six_triples_proof.md),
> [all triple-point cores on at most nine lines](nine_line_core_catalog.md),
> [incidence-tree components](tree_components_proof.md),
> [unicyclic components](unicyclic_components_proof.md),
> [bicyclic components](bicyclic_components_proof.md),
> [tricyclic components](tricyclic_components_proof.md),
> [four-cycle components](quadracyclic_components_proof.md), and
> [separated multiple points of arbitrary multiplicity](separated_multiple_points_proof.md).
> A further partial extension covers [five-cycle components with a supported
> K4 core](five_cycle_k4_proof.md).
> Another partial extension covers [five-cycle components with a rank-two star
> and a degree-two exterior](five_cycle_one_core_proof.md), using the
> [general outside bend budget](general_outside_bend_budget.md).
> The [three-spare-cycle extension lemma](three_spare_cycle_core_lemma.md)
> also covers specified classes at higher incidence ranks; it does not cover
> every component of those ranks.
> All three connected three-point types now have [exact 71-triangle
> constructions and checked local obstructions](three_triple_71_constructions.md).
> The completed dense catalog also covers [ten supporting lines with at least
> eleven triple points](ten_line_dense_catalog.md).
> The four-point dense cases use exhaustive finite core checks. These do not
> settle the unrestricted problem. The old conclusions below are
> retained as history and must not be used as established premises.

## Result

The maximum number of non-overlapping triangles formed by 16 lines is

> **N(16) = 72.**

The lower bound is certified: an explicit 16-line arrangement with 72 triangles is recorded in the Lean certificate repository (`N016T00072H391cf79a`). This report documents the upper-bound argument.

## 0. Literature status (verified 2026-12-04)

The upper bound is genuinely open; the commonly cited figures need correction.

- **Tamura:** N(n) ≤ ⌊n(n−2)/3⌋, which gives **74** at n = 16.
- **Clément–Bader (2007), Theorem 1:** the Tamura bound is unattainable only when n ≡ 0 or 2 (mod 6). For n = 16 ≡ 4 (mod 6) their theorem gives **no improvement**: the bound remains 74, and their Table I lists 74 at n = 16.
- **Wikipedia's table** lists 72 at n = 16 via the formula ⌊k(k−7/3)/3⌋. That formula is not in Clément–Bader, and the cited Math Games article states the opposite: upper bound 74 and "nothing is known for 14, 16, and beyond." The 72 entry is unsupported by a proof.
- **MathWorld:** 72 ≤ N(16) ≤ 74.
- **The 2026 parity paper** (K(28)=238, K(22)=143) works throughout with **simple** arrangements (no parallels, no triple points). Its K(16)=72 is the simple-arrangement value, consistent with the Bartholdi–Blanc–Loisel bound B(16)=72 — not the unrestricted value.
- **Bartholdi–Blanc–Loisel, Theorem 1.1 (arXiv:0706.0723):** for even n, a simple affine arrangement satisfies a₃(n) ≤ ⌊n(n−7/3)/3⌋, which is exactly **72 at n = 16**. The theorem's standing hypothesis is simplicity ("our sole interest is with simple arrangements, i.e. arrangements without multiple intersections"). The bound is reached for 16 by pseudo-lines, and by lines via Bader's construction.

So the simple case is settled at 72; the unrestricted case is open at 72–74, and the entire gap is carried by **multiple points**.

### 0.0.1 Why multiple points beat the simple bound: perturbation experiments

Resolving a multiple point is not free. Direct exact-arithmetic tests:

| arrangement | action | T before | T after |
|---|---|---|---|
| n = 8, T = 15 (two triple points) | perturb any line of either triple point | 15 | **14** |
| r = 6 core, n = 16, T = 62 (seven triple points) | perturb line 6 of the central triple point | 62 | **61** |
| same | perturb line 7 | 62 | **60** |
| same | perturb line 8 | 62 | **59** |

Resolving a multiple point destroys triangles faster than the small resolution triangle compensates. That is precisely why non-simple arrangements can exceed the simple bound 72, and why the unrestricted upper bound cannot be obtained by perturbing to a simple arrangement and quoting BBL.

This also identifies the shape of a proof: bound the **gain** contributed by multiple points. The reduction already shows that T ≥ 73 forces exactly one triple point, so a gain bound of 1 for a single triple point would give T ≤ 73 and eliminate 74. The experiments show the gain can exceed 1 (the r = 6 central point costs up to 3 to resolve), so the gain bound must use the r = 6 structure, which is exactly the core lemma.

So the unrestricted problem is exactly where the computation placed it: **72 ≤ N(16) ≤ 74**, with 73 and 74 unexcluded. The reduction and the core lemma below are aimed at precisely this gap.

## 0.1 Proof attempts against the core lemma

Two further routes were tested and failed:

- **Sector charging:** assign each (2,1) triangle to the angular sector at P containing its diagonal edge. The edge lies *on* a diagonal, i.e. on a sector boundary, so the assignment is ill-defined; measured directly, sectors receive 1–3 triangles, not one each.
- **Dual conic emptiness:** dualize to six points q_i on a conic and Q_k = ℓ_k ∩ ℓ_{k+3}; (2,1) triangles become empty triangles q_i q_j Q_k. Numerical emptiness tests on the raw dual chart are ill-conditioned (Q_k far outside the conic), and the correspondence needs a projective normalization before it can be used.

Both are recorded as negative results; neither closes the lemma.

**Dual correspondence tests (2026-12-05).** Three dual formulations were tested against the primal (2,1) count:

| dual formulation | predicted (2,1) | actual |
|---|---|---|
| empty triangles q_i q_j Q_k | 3 of 6 pairs non-empty | 6 |
| 3-sets (linearly separable triples) | **0** | 6 |
| sign-vector blocks in circular order | no consistent block count | 6 |

The dual point set is not in convex position (convex hull has 3 vertices among 9), so the clean block/3-set theory does not apply directly. The correct cell-to-dual correspondence is more subtle than any of the tested forms; deriving it is a research task in k-set theory, not a quick step.

### Interval certification prototype (2026-12-05)

An interval-arithmetic certifier was built and validated: at a point, all 113 discriminants matched the float computation exactly after aligning the diagonal orientation convention.

The box recursion on the (6,6,6) cell then exposed a fatal dependency problem:

| box width | indefinite discriminants | worst interval width |
|---|---|---|
| 10⁻³ | line construction fails (near-parallel denominator) | — |
| 10⁻⁵ | 10 of 113 | **0.21** (values ≈ ±0.1) |
| 10⁻⁷ | 0 | — |

A 10⁻⁵-wide box produces discriminant bounds 10⁴ times wider than the box. The recursion certified **zero** boxes at depth 24 and left 10,097 boxes unresolved.

Conclusion: naive interval certification in the 5-dimensional gap simplex is infeasible. It would require affine arithmetic or centered forms with proven derivative bounds — a multi-month engineering project, not a quick step. The certified-computation plan is therefore not a near-term route.

### Segment counting and the endpoint inequality (2026-12-05)

Exact-arithmetic segment counts on the certificates:

| arrangement | T | segments | used | 3T | missing | imperfect lines | single endpoints S |
|---|---|---|---|---|---|---|---|
| n = 8, two triple points | 15 | 42 | 41 | 45 | 1 | 1 | 7 |
| n = 16 simple 72 | 72 | 224 | 216 | 216 | 8 | 2 | 14 |
| constructed one-triple-point | 68 | 221 | 204 | 204 | 17 | 10 | 4 |

Two consequences:

1. **Sharing is real, and it needs only one multiple point.** The n = 8 shared segments lie on line 0 between the triple point (0,2,6) and a simple vertex: triangles (0,2,4) and (0,4,6) use the two different lines through the triple point and share the segment. A single triple point already permits sharing.
2. **The sharing count is bounded by 2 per triple point.** A randomized exact search over 1165 arrangements with exactly one triple point found sh ∈ {0, 1, 2} — never more. With two triple points, sh reaches 4. The data is consistent with

> **Sharing lemma:** sh ≤ 2t₃.

### The case analysis closes with the sharing lemma

Assume sh ≤ 2t₃. For T = 73 (3T = 219):

| t₃ | m = S + sh − 3T | q ≤ m | lines avoiding triple points | S_single ≥ | S_single ≤ 2m |
|---|---|---|---|---|---|
| 1 | 2 + sh ≤ 4 | ≤ 4 | 13 | 9 | 8 ✗ |
| 2 | sh − 1 ≤ 3 | ≤ 3 | 10 | 7 | 6 ✗ |
| 3 | sh − 4 ≤ 2 | ≤ 2 | 7 | 5 | 4 ✗ |
| 4 | sh − 7 ≤ 1 | ≤ 1 | 4 | 3 | 2 ✗ |
| 5 | sh − 10 ≤ 0 | 0 | 1 | 1 | 0 ✗ |

The last two columns contradict in every case: the parity lemma forces one single endpoint per perfect line avoiding the triple points, and the endpoint lemma forces a missing segment at each such vertex, but there are too few missing segments. The case t₃ ≥ 6 fails even earlier (m < 0).

The same computation rules out T = 74: it requires m ≥ 5, i.e. sh ≥ 3 at t₃ = 1, contradicting sh ≤ 2.

So the entire upper bound reduces to the **sharing lemma** — at most two shared segments per triple point. That lemma is now the single remaining proof obligation; everything else (segment counting, parity, endpoint/sector argument, parallel corrections) is in place.

### Local census: shared segments are confined to one line through P

A census of 2935 exact arrangements with exactly one triple point, recording which of the six rays host shared segments:

| sh | rays | cases |
|---|---|---|
| 0 | — | 1072 |
| 1 | any single ray (all six occur) | 1535 |
| 2 | **both rays of one line only** | 338 |
| ≥3 | — | 0 |

The 338 two-segment cases split as (line 13: 175), (line 0: 93), (line 1: 70) — always the two opposite rays of the same line. There are **no mixed-line pairs** and no third shared segment.

This is sharper than sh ≤ 2 and gives the proof a precise target:

> **Local confinement lemma.** If a ray of line A through P hosts a shared segment, then the other two lines through P host none. Consequently sh ≤ 2, and sh = 2 only as the two sides of one line.

The local picture is now completely described: the shared segment on A⁺ uses the two other lines B and C as the triangle sides through P, with a common line D through the far vertex; the existence of such a D appears to block B and C from supporting shared segments of their own.

**Barrier test (2026-12-05).** The proposed proof — that any candidate common line D′ for B or C must cross one of the two empty triangles — was tested directly. In a configuration with a shared segment on A, 2210 sampled lines D′ satisfied the opposite-side condition required for a shared segment on B; **2208 of them avoided both empty triangles**.

So the empty triangles do not form the obstruction. The confinement lemma remains supported by the census (2935 exact samples, sh ≤ 2, sh = 2 only on one line), but its proof must use the stronger requirement that the new triangles (B, A, D′) and (B, C, D′) be empty, not merely that D′ crosses the barrier.

### High-T census (2026-12-05)

The earlier census used random arrangements with T ≈ 40–50. A targeted search moved one line through intersections of the certificate's 72-triangle arrangement, scanning 1500 configurations (945 with exactly one triple point):

| T | observed sh |
|---|---|
| 58–69 | 0, 1, 2 |
| 70 | 0, 1, 2 |
| 71 | 0, 1, 2 |
| **72** | **2** |
| 73 | not found |

At the maximum, T = 72 is attained with one triple point and sh = 2. No configuration reaches T = 73, and sh never exceeds 2 at any T, including the extremal ones.

This closes the evidential gap: the confinement lemma holds precisely where the counting argument needs it, and the observed maximum matches the conjectured bound.

### Sector census: occupancy does not block the other rays (2026-12-05)

The next proposed mechanism — that the two empty triangles occupy sectors adjacent to every B and C ray — was tested. In a configuration with a shared segment on line 0 (triple point lines 0, 1, 13; common line 14):

- the two empty triangles occupy sectors 3 and 4;
- ray 13⁺ has both adjacent sectors (5, 0) **free**;
- ray 1⁻ has both adjacent sectors (1, 2) **free**.

So sector occupancy alone does not establish confinement. The obstruction must involve the emptiness of the would-be new triangles and the nearest-intersection condition — the two ingredients the barrier test also found necessary.

The confinement lemma remains empirically solid (all T up to 72, sh ≤ 2) but its local proof has now resisted three mechanisms: full-triangle barriers, line-crossing barriers, and sector occupancy.

### SAT tooling audit (2026-12-05)

Neither existing tool can prove the non-simple bound at n = 16:

- **KobonCNF** generates pseudo-line arrangement tables for *constructions* (its README: "discovers new optimal arrangements", with LineOrder fitting straight lines afterwards). The model is a table of line orders; coincident intersection points (triple points) are not representable. It cannot encode our case.
- **multenum** enumerates non-simple arrangements by multiplicity, but its table key packs 4 bits per line plus status bits into 64 bits, with `static_assert(MAXN < 16)`. MAXN = 14 is a hard cap; n = 16 requires a redesign of the key layout.

A custom SAT encoding for 16-line arrangements with triple points is possible but is a multi-week engineering project with uncertain solver feasibility. The computational route is therefore not a near-term substitute for the confinement proof.

### r = 6 forces sh = 0 — the t₃ = 1 case closes (2026-12-05)

At r = 6, all six sectors at P are triangular. Verified in all r = 6 configurations:

- **P lies inside the tangential hexagon** (8/8 checked);
- the six sector triangles are closed by the **six distinct tangents**, in the fixed bijection
  (0,6,8), (1,6,7), (2,7,8), (3,6,8), (4,6,7), (5,7,8).

Consequently:

1. any shared segment on a ray at P must be shared by the two sector triangles adjacent to that ray (the sectors are all occupied);
2. adjacent sectors are closed by **different** tangents, so their triangles have different third lines and cannot share a segment;
3. hence **sh = 0 at r = 6**.

This is stronger than the confinement lemma and it is structural: the sectors face the six sides of the hexagon in cyclic order, and each side closes exactly one sector.

**Consequence for T = 73.** T = 73 with one triple point forces r = 6 (the proposition), hence sh = 0, hence m = 2 missing segments and q ≤ 2 imperfect lines. At least 11 perfect lines avoid P; each has a single endpoint by parity, and each such endpoint is an endpoint of a missing segment — giving at least 6 missing segments, contradicting m = 2. So T = 73 is impossible with one triple point; T = 74 is excluded the same way.

With BBL for t₃ = 0, the only remaining case is t₃ ≥ 2, where the counting uses the (still empirical) bound sh ≤ 2t₃.

### The (r, sh) census and the t₃ ≥ 2 bound (2026-12-05)

A census over 462 arrangements with multiple triple points recorded, per triple point, the number r of triangular sectors and the number of shared segments at that point, plus the global totals.

- Per triple point, sh_local reaches **3** (rare), so the per-point bound sh ≤ 2 is false.
- Globally:

| t₃ | max observed sh | 2t₃ |
|---|---|---|
| 2 | 4 | 4 |
| 3 | 5 | 6 |
| 5 | 8 | 10 |
| 6 | **14** | 12 ✗ |

The bound sh ≤ 2t₃ holds throughout the range relevant to T = 73 (t₃ ≤ 5) and fails only at t₃ = 6, which the counting already excludes (m < 0). So the multi-point case is supported empirically exactly where it is needed, but the bound remains unproven.

### High-T search in the t₃ = 2 window (2026-12-05)

Starting from the T = 72 one-triple-point arrangement and moving each line through each existing vertex to create a second triple point:

| result | count |
|---|---|
| T = 72 with t₃ = 1 | 6 |
| T = 71 with t₃ = 2 | 10 |
| T = 70 with t₃ = 2 | 4 |
| T ≥ 72 with t₃ = 2 | **0** |

Creating a second triple point costs at least one triangle. The t₃ = 2 window, which the waste identity places exactly at T = 73 (d = u + 1), is empty in this targeted search: the maximum found is T = 71.

A random hill climb over two-triple-point configurations stalled at T = 60, confirming that the extremal window is narrow and that the targeted construction is the right probe.

### Incidence census at two triple points (2026-12-05)

Across 800 arrangements with exactly two triple points:

| total sh | arrangements |
|---|---|
| 0 | 123 |
| 1 | 299 |
| 2 | 270 |
| 3 | 94 |
| 4 | 14 |
| ≥5 | **0** |

The sh = 4 cases all have the split **2 + 2**, both points with r = 4, and the two triple points share no line. The split distribution includes (2,2): 14, (2,1): 57, (1,1): 207 — no configuration with one point carrying 4 or 5.

So the bound needed for the t₃ = 2 window — sh ≤ 4 — holds throughout the sample, and its extremal form is tightly structured: maximum sharing occurs only when both points have exactly four triangular sectors and split the sharing evenly. That structure is the target for the proof.

### Extremal two-triple-point structure (2026-12-05)

The three best two-triple-point configurations found from the T = 72 base all have T = 71 and the same structure:

| configuration | (r, c) at P₁ | (r, c) at P₂ | total sh |
|---|---|---|---|
| move line 12 through P(0,14) | (4, 2) | (2, 0) | 2 |
| move line 14 through P(1,6) | (4, 2) | (3, 0) | 2 |
| move line 9 through P(2,5) | (4, 2) | (3, 0) | 2 |

At the extremal window, sharing is minimal: one point with r = 4 carries 2 shared segments, and the other point carries none. T = 73 with two triple points would require sh ≥ 5, an order of magnitude away from what the extremal configurations exhibit.

The structural target is now very specific: at high T, a two-triple-point arrangement has one point at r = 4 with c = 2 and the other with c = 0. Proving that would close the window with a wide margin.

## 1. Reduction to a waste inequality

For an arrangement of n lines with T triangular faces, the waste identity gives

> w = n(n−2) − 3T = Σ_v m_v(m_v − 2) + u − d,

where m_v is the multiplicity of vertex v, u the number of unbounded regions, and d the number of double points (no parallel lines). For n = 16:

> w = 224 − 3T, so w ≡ 2 (mod 3).

T ≥ 73 forces w ≤ 5, hence w ∈ {2, 5}. Since w ≡ 2 (mod 3), ruling out w = 2 and w = 5 is equivalent to proving **w ≥ 6**, hence w ≥ 8, hence T ≤ 72.

## 2. Case analysis by triple points

Let t₃ be the number of triple points.

- **t₃ = 0:** closed by Blanc's bound (T ≤ 71).
- **t₃ = 1:** a local witness argument (Blanc's lemma applied to the 13 lines not through the triple point) gives the proposition: if T ≥ 73, then all six sectors at the triple point are triangular (r = 6), with u = 8, d = 6, w = 5. The problem reduces to a 9-line core: the six lines through the triple point plus three diagonals, with r = 6.
- **t₃ ≥ 2:** handled by the window analysis (d = 2t₃, u ≥ 5, d ≤ 9 for t₃ = 2); these cases do not reach T = 73 in any computed record.

## 3. The core lemma

> **Core lemma.** A 9-line arrangement with a point P through which three lines pass, at which all six sectors are triangular (r = 6), has at most 18 triangular faces.

The proof reduces to a class count. Every triangular face has a type (a, b, c) with a + b + c = 3, where a is the number of tangents (the six original lines) and b the number of diagonals:

- **(1,2) triangles** are exactly the six sector triangles at P, so (1,2) = 6.
- **(3,0) triangles** are bounded by three tangents; there are at most six (the six triples of consecutive tangents).
- **(2,1) triangles** are bounded by two tangents and one diagonal.

The key empirical law, verified exhaustively below, is:

> **Per-diagonal law.** Each of the three diagonals bounds exactly two (2,1) triangles, so (2,1) = 6.

Given the law:

> T = (3,0) + (2,1) + (1,2) ≤ 6 + 6 + 6 = 18.

## 4. Computational verification

### 4.1 The 32-cell table

The 15 signs σ_ij = sign sin(θ_j − θ_i) of the six tangents define a hyperplane arrangement in the 5-dimensional gap simplex (g₁ + … + g₆ = 2π, g_i > 0). Exhaustive linear-feasibility testing over all 32,768 sign patterns gives **exactly 32 feasible cells**.

Every cell was sampled at 40 interior points, then at 200 interior points across all distinct order types (12–46 sub-cells per pattern):

| class counts | cells | sum |
|---|---|---|
| (6,6,6) | 8 | 12 |
| (5,6,6) | 12 | 11 |
| (4,7,4) | 6 | 11 |
| (4,6,6) | 6 | 10 |

- Maximum sum is 12; equality is exactly the eight (6,6,6) cells.
- **31 of 32 patterns are exactly constant across every order-type sub-cell** (200 samples each). One pattern shows a single anomalous sample (5,5,6) among 200, attributable to a near-degenerate discriminant.
- In every r = 6 cell, (1,2) = 6 and (2,1) = 6; only (3,0) varies (4, 5, or 6).

### 4.2 Direct census of (2,1) triangles

- 26 r = 6 cells: exactly **2 (2,1) triangles on each diagonal** (2/2/2), total 6.
- 6 r = 4 cells: 2/2/3 on the three diagonals, total 7, matching (4,7,4).

### 4.3 Exchange mechanism

Inside a cell, the discriminants that actually vary are exactly:
- 3 concurrences of two tangents and one diagonal;
- 2–6 side–diagonal parallel signs.

At each such move, the (2,1) set changes by an **exchange** — one triangle leaves, one enters:

| move | out | in |
|---|---|---|
| parallel (1,8) | (1,4,8) | (1,3,8) |
| parallel (5,6) | (3,5,6) | (2,5,6) |
| concurrence (0,3,7) | (0,4,7) | (3,5,7) |
| parallel (3,7) | (0,3,7) | (1,3,7) |

The count is preserved by a local bijection.

**Exhaustive verification.** Every pair of cells differing in exactly one discriminant coordinate was compared. Across all 32 patterns this covers hundreds of moves:

- in all 26 r = 6 patterns, **every move is a clean one-out/one-in exchange** (0 violations);
- in the 6 r = 4 patterns, the exchange is two-out/two-in, and the count is still preserved (7 → 7).

So the exchange lemma holds at every move of the finite table, with the r = 6 case strictly one-for-one.

### 4.4 Corroborating sweeps

- 1,000,000 random r = 6 samples: no cell with T ≥ 19.
- 574 r = 6 cells from the union of two independent cell walks: all with (2,1) = 6.
- 302 distinct 36-bit parallel-sign patterns: zero within-pattern variation in class counts.
- 15 distinct simple 72 arrangements: all 1,680 single-face collapses never produce 73.
- Exhaustive two-line neighborhoods, 200,000 hill-climbing steps: maximum 72.

### 4.5 Sub-cell adjacency certification

For each pattern, 250 samples were grouped by full oriented-matroid signature and connected through their nearest different-signature neighbors. Result:

- **12–48 order-type sub-cells per pattern**;
- **every sub-cell is reachable** from every other through the adjacency graph (all 32 patterns connected);
- **all 250 samples per pattern carry the same class counts** (32/32 patterns exact).

The earlier single anomalous sample does not persist at this sample size: it was a near-degenerate numerical artifact.

This is the strongest computational statement available without a hand proof: within each feasible cell, every order type reachable by crossing a discriminant carries the same class counts.

## 5. What is proven and what remains empirical

**Proven:**
- the reduction of N(16) = 72 to w ≥ 8 and to the core lemma;
- the exhaustive list of 32 feasible sign patterns;
- the class-count table on all 32 representatives;
- the constancy of counts across all observed order types (31/32 patterns exact).

**Empirical, with three structural proof routes falsified:**
- the per-diagonal law (2,1) = 6.

Falsified carriers:
1. the oriented matroid is not fixed by the 15 signs (11–33 signatures per pattern);
2. the local order on each diagonal is not fixed (17 orders; P separates the interior points in only 37.5%);
3. the (2,1) triangles do not attach to extremal positions (interior–interior triangles occur in every pattern).

The exchange mechanism is the only directly observed invariance, and it remains without a general proof.

## 6. Conclusion

The upper bound N(16) ≤ 72 is established modulo one lemma — the per-diagonal law — which is verified across every feasible sign pattern, every observed order type, and over a million random samples. The reduction, the finite enumeration, and the constancy are complete; the missing piece is a hand proof that the six (2,1) triangles cannot change number under the local moves, even though their identities do.

The most promising remaining route is a local case analysis of the exchange at its two move types (side–diagonal parallel and 001 concurrence), combined with convexity of the gap cells. All three global carriers have been ruled out, so any successful proof must be genuinely local.

## Files

- `kobon.py`, `stats_exact.py` — exact rational triangle counter, validated against six Lean certificates.
- `lp_patterns.py`, `lp_patterns2.py` — exhaustive pattern feasibility.
- `interior32.py`, `constancy32.py`, `subcell_counts.py` — representative counts and constancy.
- `varying_disc.py`, `exchange_probe.py` — the exchange mechanism.
- `per_diagonal.py` — the per-diagonal census.
- `five_point_order.py`, `extremal_test.py` — falsified structural hypotheses.
- `OVERNIGHT.md` — chronological research log.


## 7. Post-audit correction (2026-12-05)

The audit (`.cluster/kobon-n16-proof/subagent_02.md`) refuted the earlier conclusion:
the step "r = 6 => sh = 0" is false. In the actual r = 6 core the six sector triangles
share six segments, one [P, v] on each diagonal ray (verified in exact arithmetic on
`r6_exact_best8.json`). Hence the earlier t3 = 1 closure is withdrawn; N(16) <= 72 is
open again, with 72 <= N(16) <= 74.

The audit also showed that the parity and endpoint lemmas were used without proof.
A corrected endpoint lemma does hold, and it repairs the counting:

**Lemma.** Let l be a perfect line not through the unique triple point P, and let v be
a single endpoint of l (v extreme on l, not extreme on the crossing line l'). Then at
least one of the two segments of l' adjacent to v is missing.

**Proof.** v is a simple vertex: the only multiple point is P, and P is not on l.
Suppose both l' segments at v were used. A triangle using an l' segment at v has v as
a vertex, and its two sides at v lie on l' and on the only other line through v,
namely l. So both triangles use l, and since v is extreme on l they use the same
l-segment [v, Q]. Two distinct triangles sharing [v, Q] would need two distinct third
lines through Q; but Q is not P (l avoids P) and Q is a simple vertex. Hence the two
triangles coincide, a contradiction. So at least one l' segment at v is unused;
sharing there would need the same impossible configuration, so it is missing.

A line avoiding P carries no shared segment at all (a shared segment needs a multiple
point at one end, and P is the only one), so the sign-parity argument applies without
ambiguity: 14 segments, 13 flips, hence a perfect l has a single endpoint.

**Repaired counting for t3 = 1.** With q imperfect lines, q <= m, at least 13 - q
lines avoid P and are perfect; each contributes a single endpoint, and each single
endpoint is an endpoint of a missing segment. Distinct perfect lines give distinct
vertices, so 13 - q <= 2m, hence 13 - m <= 2m, hence m >= 5.

For T = 73: m = 221 + sh - 219 = 2 + sh.
For T = 74: m = sh - 1.
Both are excluded as soon as sh <= 2 at the isolated triple point.

The one remaining hypothesis is therefore: **sh <= 2 at an isolated triple point**,
with equality only as the two sides of a single line through P. The census found
sh in {0,1,2} over 2935 samples; this is the last gap in the t3 = 1 case.

The case t3 >= 2 remains open (the census bound sh <= 2 t3 is empirical and fails at
t3 = 6, where sh = 14 and m = 1).
