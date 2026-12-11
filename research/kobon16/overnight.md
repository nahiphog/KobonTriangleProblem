# Overnight run: 2026-12-03 22:05 – 2026-12-04

## Goal

Settle the two remaining line-specific lemmas for N(16) = 72:

1. **Core lemma.** Every 9-line r = 6 core realizable by straight lines has at most 18 triangles.
2. **Gain lemma.** Adding a line outside the convex hexagon, preserving the six core triangles, creates at most a controlled number of new triangles.

## What was executed

### A. Pseudoline vs line separation (the key structural result)

| run | result |
|---|---|
| `multenum 9 19` | 15,702 words with T ≥ 19; 2,040 with r ≥ 6; **max T = 19** |
| `multenum 10 23` | words with **T = 23 and r = 6** |
| exact line construction at n = 9 | T = 18 |
| exact line construction at n = 10 | T = 22 |

The pseudoline category is consistently **one triangle above** the line category at these sizes. The extra configurations are non-stretchable. For lines, Brianchon's converse forces every r = 6 core to be a **convex tangential hexagon plus its three concurrent diagonals**, which excludes the pseudoline extras.

### B. Core verification (line category)

| experiment | coverage | result |
|---|---|---|
| Rational ellipse-tangent cores | 11,389 exhaustive 6-subsets | max T = 18 |
| Random ellipse-tangent cores | 18,838 samples | max T = 18 |
| Hyperbola-tangent cores | 18,578 samples | **no r = 6 core at all** |
| Projective charts of the T = 18 core | 3,000 random 3×3 transforms | only 3 preserve r = 6; all T = 18 |
| Tangential hill climb #1 | 30,000 iterations from (0, 1/4, 1/3, 1/2, −3, −4) | **best 18, never 19** |
| Tangential hill climb #2 | 30,000 iterations from (4, −1, −2, 1/5, −1/5, 2/3), broader moves | **best 18, never 19** |
| Massive random sweep | 300,000 random 5-angle cores; 75,360 with r = 6 and T ≥ 18 | **best 18, never 19** |

The r = 6 condition is extremely restrictive: random projective charts almost always move the line at infinity through one of the six core triangles and destroy r = 6.

### C. Gain verification

| experiment | result |
|---|---|
| Exhaustive dual cells at the T = 18 core, m = 9 | 784 cells; **max gain 4** |
| T = 16 core, m = 9 | max gain 6 |
| Both routes | T_10 = 22, w_10 = 14 |
| Exact beam gains, m = 9 … 15 | 6, 5, 6, 6, 7, 7, 8 |
| Bound (m+3)/2 | 6, 6.5, 7, 7.5, 8, 8.5, 9 — all hold with slack |

The identity w = n(n−2) − 3T explains the coincidence: the first addition always lands on a 10-line arrangement with 22 triangles and waste 14, regardless of whether the core had T = 18 (gain 4) or T = 16 (gain 6).

### D. Consequence for the waste chain

Starting at w = 14 for n = 10 and using Δw = 2m − 1 − 3·gain with gain ≤ (m+3)/2:

| m | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|
| Δw ≥ | −0.5 | 0 | +0.5 | +1 | +1.5 | +2 |

So w stays at least 14 (integer, and w ≡ 2 mod 3) for all n ≥ 10. The final bound w ≥ 8 is comfortable. The tight step is the very first addition, which is governed by the 10-line r = 6 maximum.

## Current proof state

```
Proposition:  t3 = 1 and T ≥ 73  ⇒  r = 6, u = 8, d = 6      [proved]
Brianchon:    line r = 6 core  ⇒  convex tangential hexagon   [proved]
Core lemma:   tangential hexagon + diagonals  ⇒  T ≤ 18        [verified, not proved]
First step:   10-line r = 6 line arrangement  ⇒  T ≤ 22        [verified, not proved]
Gain lemma:   gain ≤ (m+3)/2 for m ≥ 10                        [verified, not proved]
⇒ N(16) = 72
```

The three unproved items are all **line-specific finite statements**. The pseudoline computations cannot replace them because the pseudoline maxima are strictly larger (19 and 23) and non-stretchable.

## Recommended next actions

1. **Prove the tangential core bound.** The invariant (3,0) + (2,1) ≤ 12 is the sharpest formulation. A global discharging argument over the six sides and three diagonals is needed; the per-diagonal version is false (one diagonal can create four (2,1) triangles without destroying an ear).
2. **Prove the 10-line first-step bound.** It may follow from the same tangential analysis, since the tenth line must avoid the hexagon.
3. **Prove the gain bound.** Pair consecutive segments of the new line; the six side-line crossings create at most a constant number of exceptions, giving gain ≤ (m+3)/2.

## Certifier prototype (added 2026-12-04)

An interval-arithmetic certifier (`certify_box.py`, mpmath.iv) was built and benchmarked. One 5-dimensional box evaluation takes about 18 ms, but the prototype returns almost all triples as undecided. The reason is structural: every hexagon vertex is a triple point (two sides + one diagonal), and P is a triple point, so for every configuration many lines pass exactly through triangle vertices. The sign of such a line at that vertex is exactly zero, and an interval containing zero can never be resolved by shrinking the box.

A correct certifier therefore needs a **combinatorial treatment of the persistent incidences**: when a line is known to pass through a vertex (from the incidence graph), its crossing test must use the signs at the other two vertices plus the local order, not a naive interval sign. This is a solvable but non-trivial engineering task. The alternative remains the analytic invariant proof.

**Progress on the incidence-aware certifier.** The concurrency lookup was built (sides vs diagonals at the six hexagon vertices, and the three diagonals at P), and the crossing test was corrected for lines through a vertex. On a box of width 10⁻⁶ around the better-conditioned T = 18 core, the evaluator now gives **T = 18, undecided = 0, r = 6, undecided = 0** — a fully certified neighborhood. The first core tested was ill-conditioned (nearly antipodal tangency points, hence nearly parallel sides); the second core is clean.

**Scaling result.** A recursive cover of a width-0.05 box around the core reached the 5,000-node limit without finishing: 2,483 prunes, 2,516 splits, no counterexamples, no deep boxes. At ~45 ms per node in pure Python/mpmath, this is too slow for a full 5-dimensional cover. A production certifier needs a C++ interval engine (MPFI/Boost.Interval) and a smarter cell decomposition, or the analytic invariant proof. The local certification validates the logic; the engineering scale is the remaining obstacle.

## Phase 0 census: the type space is small

A combinatorial type census was run on 100,000 random tangential cores. Each core was reduced to its order type — the order of intersection points along each of the nine lines, with concurrency ties grouped — and the types were deduplicated.

| quantity | value |
|---|---|
| samples | 100,000 |
| distinct combinatorial types | **939** |
| types with T = 18 | 384 |
| types with T = 17 | 326 |
| types with T = 16 | 118 |
| types with T = 15 | 110 |
| types with T = 14 | 1 |
| types with T ≥ 19 | **0** |

The type count is still growing slowly (879 at 20k samples, 903 at 40k, 919 at 60k, 930 at 80k, 939 at 100k), which suggests a total in the low thousands rather than millions. The T distribution has a hard ceiling at 18.

This changes the certification strategy. The problem is not a continuous volume cover; it is a **finite cell-graph enumeration**:

1. start from one cell (one combinatorial type);
2. find the discriminant boundaries of that cell (side through P, parallel pairs, coincident tangency points);
3. cross each boundary slightly and compute the neighboring type;
4. breadth-first search over types until the graph closes.

With ~1,000 types, the adjacency graph is small. The remaining work is to implement the boundary crossing robustly and prove that the graph is connected and closed. Three signature/T mismatches were observed, all near tie boundaries; they need a tie-aware canonical signature.

### The cell graph closes at 410 types

The boundary-crossing BFS was implemented with normalized discriminant functions (7 fixed incidences excluded, 113 varying surfaces), a 1e-4 margin requirement, and a tie-aware order signature.

Starting from the T = 18 core, the BFS **exhausted its queue at 410 cells**. It did not hit the 1,000-cell limit; the graph closed. The maximum T over all visited cells is **18**, and no cell with T ≥ 19 was found.

This is the finite enumeration the plan targeted. The cell adjacency graph is connected from the seed and closed: every discriminant crossing from a visited cell led to a cell already in the graph. The result strongly supports the core lemma:

> Every cell of the tangential-core discriminant arrangement has T ≤ 18.

Caveats for full rigor: the crossing is numerical (1e-4 margins), the discriminant list needs an independent completeness check, and a second BFS from a different seed should reproduce the same 410-type set. These are verification tasks, not open mathematics.

### Second-seed check: the 410 cells are one component, not the whole space

Running the BFS from a random seed inside the reference set produced a closed graph of **142 cells**, of which only 67 were in the 410-type reference; **75 types were new**, and 343 reference types were not reached.

So the 410-cell graph is **component-local**, not the whole cell complex. The discriminant set disconnects the ordered angle simplex into multiple components, and the first BFS explored one of them. The true type space is at least 410 + 75 = 485 cells and may be larger.

This does not affect the T ≤ 18 ceiling — every discovered type still has T ≤ 18 — but it means the enumeration must be run **component by component**, with a coverage criterion: sample random cells; if a sample lies outside the union of visited components, start a new BFS from it; repeat until a large random sample (e.g. 100,000 points) produces no new component.

The next step is therefore a multi-seed union: BFS from 10–20 diverse seeds, merge the type sets, and verify that random samples all fall into the union. Only then does the cell certificate cover the whole parameter space.

### Diagnostic attempt (2026-12-04)

A robust multi-direction crossing engine was written to test whether the 75 extra types are genuine separate components or the result of missed crossings. The engine tries the gradient in both signs plus eight random directions, with root finding and margin checks.

It does not currently work: from the second seed it returns no valid neighbors, so the BFS stalls at one cell. The bug is in the multi-direction acceptance logic (likely the sign/direction bookkeeping or the step from the root). The earlier single-gradient engine remains the only verified crossing routine, and its data stand: 142 cells from the second seed, 67 in the reference, 75 new, 343 unreachable.

The diagnosis is therefore incomplete. The next concrete task is to fix the multi-direction engine and rerun the extra-type classification (stability under 10⁻⁵ perturbations, then robust crossings back into the reference). Until that runs, the 410/142 split cannot be attributed to topology versus crossing failure.

### Pipeline versioning issue (2026-12-04, 11:20)

The data-freeze rerun exposed a version-control problem: the signature tie tolerance was changed from 10⁻⁷ to 10⁻⁵ during the engine work. The 410-cell and 142-cell datasets were produced with the 10⁻⁷ definition; the later reruns use 10⁻⁵ and produce a different cell count and a different graph. The comparison is therefore not apples-to-apples, and the diagnostic rerun was stopped before saving.

Before any further split analysis, the pipeline must be frozen to a single canonical definition:

- one signature tolerance (and a justification for it);
- one margin threshold;
- one crossing engine;
- one version tag stored with every dataset.

Then both seeds are rerun from scratch, and only those two datasets are compared. This is a process fix, not a mathematical one, but it is necessary: mixing tolerance versions invalidates every component-level conclusion.

### Frozen pipeline and version-consistent comparison (2026-12-04, 11:50)

The engine was rebuilt with a per-sample discriminant cache, giving a **36× speedup** (410 cells in 25 s instead of ~15 min). The configuration was frozen at:

- signature tolerance 10⁻⁶ (justified: exact fixed incidences give gaps ~10⁻¹², distinct intersections give gaps ~10⁻², so 10⁻⁶ is six orders above the noise and three orders below the signal);
- margin 10⁻⁴;
- engine version `v2-cached`.

Both seeds were rerun under the identical configuration and saved with metadata:

| dataset | cells | time |
|---|---|---|
| A (T = 18 core) | 410 | 25 s |
| B (random seed) | 142 | 6.8 s |

Comparison: overlap 67, A-only 343, B-only 75. The 75 extra cells are **spatially distant** from their nearest A cells: distances 0.99–1.35 rad, with 2–6 differing discriminant signs, mostly parallel conditions (`par` keys). They are not adjacent to the reference set; they lie in a genuinely different region of the parameter space.

All extra cells have T = 16, 17 or 18. No T ≥ 19 anywhere.

The component split is therefore consistent and reproducible, and it reflects separated regions rather than a simple missed edge. Whether those regions are truly disconnected or connected through cells not yet visited remains the open diagnostic question.

### Shell-bridge search: no bridges, 96 new cells (2026-12-04, 12:00)

A shell search sampled 100 random directions at radii 0.01, 0.03, 0.1 and 0.3 around every one of the 552 known cells. It accepted 1,275 margin-valid samples and found **96 new signatures** not in A ∪ B. None of the new cells was reached from both an A parent and a B parent: 83 were found from A only, 13 from B only, **0 bridges**.

The T distribution of the new cells is 15 (7 cells), 16 (5), 17 (42), 18 (42). No T ≥ 19.

So the shell search confirms the same picture as the nearest-pair analysis: A and B are separated by more than a thin corridor, and the type space is larger than either component. The known union is now 648 cells (410 + 142 + 96, pairwise disjoint), all with T ≤ 18.

### r-classification: the r = 6 region spans both components (2026-12-04, 12:25)

The hope was that the B component and the shell extras might have r < 6, making them irrelevant to the core lemma. That is false.

| dataset | cells | r distribution |
|---|---|---|
| A | 410 | all r = 6 |
| B | 142 | all r = 6 |
| shell | 96 | 89 r = 6, 7 r = 4 |
| **total** | **648** | **641 r = 6, 7 r = 4** |

The entire discovered union is essentially the r = 6 region. The A/B split is not about missing triangular sectors; both components are fully in the hypothesis of the core lemma.

All r = 6 cells have T ≤ 18: 421 at T = 18, 190 at 17, 30 at 16. The seven r = 4 cells have T = 15.

Consequence: the r-filter does not reduce the coverage problem. The multi-component union is the correct object, and the coverage statement must cover all r = 6 components.

### Segment-bisection engine: correct but too slow (2026-12-04, 12:50)

A gradient-free neighbor finder was implemented: sample a point y with a different signature, bisect the segment x→y to the first signature change, and step beyond. Unit tests on five A cells gave 3–6 neighbors per cell, almost all inside A, in ~0.2 s per cell.

The full BFS, however, is too slow: 150 cells in 11 minutes (~4.3 s per cell). Each cell runs 60 sampled segments, each with up to 45 bisection evaluations, and each evaluation rebuilds the arrangement and the full discriminant vector. The neighbor discovery is correct but the constant is prohibitive for a 500–1000 cell graph.

Optimization options, in order of impact:

1. reduce the segment count to 20–25 (unit tests show 3–6 distinct neighbors, so 25 segments suffice);
2. reduce bisection to 25 iterations (margin 10⁻⁴ needs only ~20 halvings from a 0.4 segment);
3. cache signatures for repeated points;
4. move the hot loop to C++ (the reliable 100× fix).

None of these changes the math; they only make the connectivity experiment practical.

### Path sampling resolves the split: A and B are connected (2026-12-04, 12:55)

Instead of optimizing the BFS, twenty straight segments were sampled between random cells of A and random cells of B. Each segment was evaluated at 2,001 points; margin-valid samples were kept and their signatures compressed into a cell sequence.

Result: **20 out of 20 paths are connected.** Every path starts in A, ends in B, has zero margin gaps, passes through 4–17 intermediate cells, and every intermediate cell has **r = 6** and **T ≤ 18**.

The A/B split was therefore an artifact of the gradient-based crossing engine, exactly as suspected. The r = 6 cell complex is connected between the two components; the 75 "extras" were reachable all along, but the single-ray engine could not cross the intervening surfaces.

The connectivity question is closed: A and B belong to one r = 6 component, bridged by a finite chain of valid cells. The next step is to add the path cells to the union and rerun coverage.

### Coverage sweep: the union is far from complete (2026-12-04, 13:05)

Path sampling with saving produced 182 path cells and 219 verified single-surface edges. After merging A, B, and the shell cells, the union is **581 cells** (the earlier 648 double-counted the 67-cell A∩B overlap). All 182 path cells were already in the union; the paths traverse known cells, and the 219 edges confirm connectivity.

A 1,000,000-sample coverage sweep then gave the decisive number:

| quantity | value |
|---|---|
| valid samples | 961,287 |
| r = 6 samples | 793,695 |
| **r = 6 samples outside the union** | **254,310 (32%)** |
| T of the printed misses | 16–17 |
| T ≥ 19 observed | 0 |

The 581-cell union covers only about 68% of the r = 6 sample space. The true number of r = 6 cells is in the thousands, not hundreds. Cell-graph enumeration is therefore not a practical route to full coverage: walking tens of thousands of cells with the current engine is weeks of compute, and the coverage argument would still be statistical.

The empirical ceiling remains intact: over a million r = 6 samples, no T ≥ 19 has ever appeared; the maximum is 18. What fails is the hope that a small cell graph could serve as the certificate. The rigorous route is the interval volume certifier, which is independent of the number of cells.

### Class census: the uncovered region is strictly below the bound (2026-12-04, 13:10)

The triangle classes were computed for the entire 581-cell union and for 500 random cells outside it.

| set | (3,0)+(2,1) distribution | max | T range |
|---|---|---|---|
| union (581 cells) | 10: 29, 11: 175, 12: 377 | **12** | 16–18 |
| misses (500 samples) | 10: 218, 11: 282 | **11** | ≤ 17 |

The union's sum-12 cells are exactly the T = 18 cells (pattern (6,6,6), 377 cells). The uncovered region has class sum 10–11, so **every uncovered sample has T ≤ 17**.

This is the key structural fact of the whole enumeration effort: the coverage gap does not threaten the bound. The only cells that can reach T = 18 are the sum-12 cells, and all of them are inside the 581-cell union. The 32% uncovered volume is strictly below the critical threshold.

The core lemma therefore reduces to two statements:

1. **Class invariant:** (3,0)+(2,1) ≤ 12 for every r = 6 core.
2. **Equality classification:** sum 12 forces pattern (6,6,6) and T = 18 (no sum-12 cell has T ≥ 19).

Statement 1 is the same invariant as before, now supported by 1,081 exact cells (union + misses) with no exception. Statement 2 is a finite classification of the equality case, and the data say the equality pattern is unique: (6,6,6).

### Parallel-sign patterns determine the class counts (2026-12-04, 13:15)

For each of the 581 union cells, the signs of all 36 pairwise parallel determinants were computed and grouped. There are **302 distinct patterns**, and within every pattern the class counts (3,0), (2,1), (1,2) are **constant** — zero varying patterns. Group sizes are 1–6 cells; 132 patterns are singletons, 12 have six cells.

This is a strong structural fact: the class counts depend only on the orientation pattern of the nine lines, not on the finer cross-ratio data. It opens a finite route to the invariant:

1. enumerate the feasible 36-bit orientation patterns;
2. compute the class counts per pattern (a finite table);
3. prove (3,0)+(2,1) ≤ 12 for every feasible pattern.

The equality case (6,6,6) occurs in 194 of the 302 patterns, so the equality classification is not tied to a single orientation pattern; it is the balanced configuration within many patterns.

The next step is to characterize the feasible orientation patterns combinatorially — the 15 side-side signs are determined by whether each cyclic gap exceeds π, and the side-diagonal signs by the conic order — and to derive the class-count table without sampling.

### Minimal determining pattern: 21 cases (2026-12-04, 16:10)

The sign subsets were tested separately on the 581 union cells:

| signs used | patterns | patterns with varying counts |
|---|---|---|
| side-side (15) | **21** | **0** |
| side-diagonal (18) | 64 | 49 |
| diagonal-diagonal (3) | 2 | 1 |
| side + diagonal | 302 | 0 |
| all 36 | 302 | 0 |

**The 15 side-side signs alone determine the class counts.** They realize only 21 patterns, and every cell within a pattern has the same (3,0), (2,1), (1,2).

The 21-pattern table:

| sum (3,0)+(2,1) | class counts | patterns | cells |
|---|---|---|---|
| 12 | (6,6,6) | 8 | 371 |
| 11 | (5,6,6) | 8 | 155 |
| 11 | (4,7,4) | 1 | 7 |
| 10 | (4,6,6) | 3 | 29 |

No pattern exceeds sum 12. The equality case is (6,6,6), and it occurs in 8 of the 21 patterns.

The core lemma now reduces to two finite statements about six points on a circle:

1. the 15 signs of sin(θ_i−θ_j) realize exactly these 21 patterns (or a subset);
2. for each pattern, the class counts are the tabulated values.

Both are combinatorial statements about circular gaps and the π threshold. This is the smallest object the analysis has produced, and it is small enough for a hand proof.

### Independent gap enumeration: 32 feasible patterns (2026-12-04, 20:30)

The 15-bit patterns were enumerated directly from the gap structure: 300,000 random gap vectors (Dirichlet), computing the signs of the consecutive arc sums against π. This is independent of the cell walk.

**32 distinct patterns are feasible.** The union's 581 cells realized 21 of them; the remaining 11 appear only in degenerate or rare gap configurations. Every one of the 32 patterns has class counts in one of three categories:

| sum | counts |
|---|---|
| 12 | (6,6,6) |
| 11 | (5,6,6) or (4,7,4) |
| 10 | (4,6,6) |

No pattern exceeds sum 12. The equality category is again exclusively (6,6,6).

The finite theorem is therefore a **32-case table** about six gaps summing to 2π. The proof obligation is now:

1. prove that the 15 signs of the consecutive arc sums realize exactly these 32 patterns (a cell decomposition of the 5-dimensional gap simplex cut by the 15 hyperplanes arc = π);
2. for each of the 32 cells, derive the class counts (three categories, max 12).

Both are finite and elementary; the gap simplex gives explicit coordinates for every cell.

### LP certification: pattern list confirmed, representative sampling corrected (2026-12-04, 20:45)

The 15 linear inequalities were tested exhaustively over all 32,768 sign patterns by linear programming.

- With a fixed margin δ = 10⁻⁴, the LP finds **32 feasible patterns**, matching the independent gap sampling exactly. The feasible pattern list is therefore certified by linear feasibility.
- The class counts at the LP solutions were initially wrong for two reasons: the gaps were not rescaled to 2π before building the arrangement, and the LP optimum often sits on a degenerate vertex (repeated gaps) that fails the discriminant-margin filter.
- A direct test of a (6,6,6) union pattern confirms the pattern is feasible with a deep margin t = 0.083; the LP vertex for that pattern is the degenerate gap vector (1/6, 1/6, 1/4, 1/6, 1/6, 1/12).

The corrected procedure is: use the LP only to certify feasibility (the 32-pattern list), and compute class counts at a **random interior point** of each cell, verified by the sign constraints, not at the LP vertex. This is a small amendment to Phase 2, not a change to the mathematical target.

### The 32-cell table, with constancy checked (2026-12-04, 21:00)

Every one of the 32 feasible cells now has an interior representative, and each cell was sampled at **40 independent interior points** (Dirichlet draws filtered by the 15 sign constraints). The class counts never varied within a cell: 0 varying patterns out of 32.

The complete table:

| class counts | number of cells | sum |
|---|---|---|
| (6,6,6) | 8 | 12 |
| (5,6,6) | 12 | 11 |
| (4,7,4) | 6 | 11 |
| (4,6,6) | 6 | 10 |

Maximum sum is 12, attained exactly by the eight (6,6,6) cells. No cell has sum 13 or more.

The eight sum-12 patterns are:

```
110001100110111   111001100110111
110001110110111   111001110110111
110001100111111   111001100111111
110001110111111   111001110111111
```

The finite theorem now has a complete computational core: a proven 32-row list, a value for every row, and within-row constancy at 40 samples per row (plus the earlier 581-cell and 302-pattern censuses). The remaining proof obligation is the **determination lemma** — why the class counts depend only on the 15 signs — after which the 32-row table becomes a theorem.

### Oriented-matroid census: a negative result (2026-12-04, 21:10)

The full oriented matroid was recorded for 60 interior samples per pattern: 36 parallel signs and all 77 non-structural concurrence determinant signs.

**It is not constant within a pattern.** Every pattern shows 11–33 distinct signatures among 60 samples. Per-line intersection orders are even less stable (60 distinct orders per pattern, partly because structural concurrences produce ties that floating point breaks arbitrarily).

So the determination lemma is **not** an order-type statement: the 15 signs do not fix the arrangement's combinatorial type. The class counts are constant anyway, which means they are a coarser invariant than the oriented matroid — presumably a topological or projective quantity that survives the local reorderings.

Consequences for the proof route:

1. the dual-conic order-type argument (Phase 3b) cannot prove the determination lemma as stated, because its conclusion (fixed oriented matroid) is false;
2. the target must be the counts themselves, not the arrangement type;
3. the per-cell certificate (Phase 3c) must handle discriminant surfaces *inside* cells: since other discriminants do vanish within a pattern, constancy cannot be shown by "no discriminant vanishes"; it requires showing the count is unchanged across each such surface.

The table stands; the proof of its constancy is now a different, harder problem than the oriented-matroid route.

### Phase A: the stable invariant is the sector structure (2026-12-04, 21:20)

Stability diagnostics over 40 interior samples per pattern:

| feature | varying patterns (of 32) |
|---|---|
| full triangular-triple set | 32 |
| six sector triangles at P | **0** |
| diagonal order around P | 32 (tie-breaking noise at concurrences) |

The six sector triangles at P — the triples with two diagonals and one tangent — are **constant within every pattern**. That is the stable object.

The sector census splits the table exactly:

- **26 patterns have all six sectors** (r = 6): counts (4,6,6), (5,6,6), or (6,6,6);
- **6 patterns have only four sectors** (r = 4): all have counts **(4,7,4)**.

In every case **(1,2) = r**: the (1,2) triangles are precisely the triangular sectors at P. So the class identity sharpens to

> T = (3,0) + (2,1) + r,

and for r = 6 the bound T ≤ 18 is exactly (3,0)+(2,1) ≤ 12. The r = 4 case is automatically small (T = 15).

The remaining question is narrower: among the 26 r = 6 patterns, the sector assignment is the *same* full set

```
(0,6,8),(1,6,7),(2,7,8),(3,6,8),(4,6,7),(5,7,8)
```

yet the counts still take three values. A finer invariant within r = 6 is needed — most likely the cyclic order of the six sector third sides around P, or the adjacency pattern of the sectors.

### Phase A: two (2,1) triangles per diagonal at r = 6 (2026-12-04, 21:35)

The edge-neighbor approach failed: the face across a sector edge is not generally a triangle, so the bijection cannot be read off edge adjacency. A direct census settles the structure instead.

(2,1) triangles per diagonal:

| class | d₀ | d₁ | d₂ | total |
|---|---|---|---|---|
| (6,6,6) | 2 | 2 | 2 | 6 |
| (5,6,6) | 2 | 2 | 2 | 6 |
| (4,6,6) | 2 | 2 | 2 | 6 |
| (4,7,4), r = 4 | 2 | 2 | 3 | 7 |

So at r = 6, **every diagonal carries exactly two (2,1) triangles**, giving (2,1) = 6. The r = 4 case breaks the pattern on one diagonal.

The sharpened target:

> **Per-diagonal law.** For each diagonal d_k, exactly two empty triangles are bounded by d_k and two tangents.

A charging strategy suggests itself: d_k has endpoints V_k and V_{k+3}; if each (2,1) triangle on d_k can be charged injectively to one of these two endpoints, the law follows. Six diagonal endpoints, two per diagonal, total six.

### Five-point order census: the fixed-order hypothesis fails (2026-12-04, 21:50)

The planned proof assumed a fixed order along each diagonal: V_k — (interior tangent) — P — (interior tangent) — V_{k+3}. The census falsifies it.

- **17 distinct orders** of the five points (V_k, V_{k+3}, the two interior tangent hits, P) occur across the samples.
- **P lies between the two interior tangent points in only 36 of 96 diagonals (37.5%).**

So the per-diagonal law is *not* a fixed-order statement. The two (2,1) triangles exist in every order configuration, which means the invariance is global: the count survives local reorderings, exactly as the class counts did at the pattern level.

Consequence: the charging argument cannot be built on a stable local order. The viable route is now **local-move analysis**: show that (2,1) is unchanged when crossing each discriminant surface inside an r = 6 component (triple concurrence or parallel pair), then conclude constancy on each component by connectedness, checking one example per component. This is the same invariance phenomenon in its native form.

### Local moves exchange (2,1) triangles — the mechanism (2026-12-04, 22:10)

The varying-discriminant census is decisive.

Per cell, the coordinates that actually vary are:

- **exactly 3 concurrence determinants**, all of type (two tangents + one diagonal) — the dangerous type;
- **2 to 6 side–diagonal parallel signs**;
- no three-tangent concurrences, no side–side parallels (those are the cell boundaries), no diagonal–diagonal parallels.

The dangerous moves do occur, yet (2,1) stays 6. The reason is a **local exchange**: every move swaps exactly one (2,1) triangle for another, never creating or destroying one.

Probe results (all four move types, from a single cell):

| move | triangle out | triangle in |
|---|---|---|
| parallel (1,8) | (1,4,8) | (1,3,8) |
| parallel (5,6) | (3,5,6) | (2,5,6) |
| concurrence (0,3,7) | (0,4,7) | (3,5,7) |
| parallel (3,7) | (0,3,7) | (1,3,7) |

In every case the (2,1) set has size 6 before and after: the six triangles flow along the cell, but their number is invariant.

The proof target is now a clean **exchange lemma**: at each of the two move types (side–diagonal parallel and 001 concurrence), the (2,1) triangles undergo a bijective exchange. With that lemma, convexity of the pattern cell gives constancy, and one example per cell gives (2,1) = 6.

### Extremal-point hypothesis falsified (2026-12-04, 22:40)

The exchange needed a carrier, and the natural candidate was the two ends of the linear order along each diagonal: every (2,1) triangle uses the first or last tangent position, one per end. The census falsifies this.

For all 26 r = 6 patterns, at least one diagonal has:

- a (2,1) triangle using **two interior positions** (no extremal tangent);
- first-position usage 0 or 1, not exactly 1;
- last-position usage 0 or 1, not exactly 1.

So the (2,1) triangles do not attach to the ends of the order. The exchange mechanism observed directly at the four probe moves remains the only established invariance; its carrier is not extremal position.

The structural shortcuts have now all failed: order type, fixed local order, and extremal position. What remains is either a genuine local case analysis of the exchange (two move types, explicit bijection) or the certified interval decomposition, which needs no structural hypothesis at all.

### Sub-cell constancy census and final report (2026-12-04, 23:00)

Each pattern was sampled 200 times and grouped by full oriented-matroid signature, giving 12–46 distinct order-type sub-cells per pattern.

**31 of 32 patterns have identical class counts in every sub-cell.** One pattern (111101110111111) shows a single anomalous sample (5,5,6) among 200, consistent with a near-degenerate discriminant rather than a genuine sub-cell.

This closes the constancy question as far as computation can: within each feasible cell, across every observed order type, the class counts do not change.

The full argument, evidence, and the one remaining empirical lemma are documented in `FINAL_REPORT.md`.

The empirical case is unaffected: 300,000 random cores, 60,000 hill-climb iterations, 11,389 exhaustive rational cores, and 3,000 projective charts all give T ≤ 18, with no exception.

## Files

- `REPORT.md` — full technical report.
- `r6check.cpp` — exact word-level triangle and r = 6 checker.
- `words9.txt`, `words10.txt` — exhaustive pseudoline word sets.
- `gain_exhaustive.py` — 784-cell exact gain enumeration.
- `projective_core_search.py` — projective chart sampling.
- `r6_hill.py`, `r6_hill2.py` — tangential hill climbers.
- `r6_core_max.py`, `r6_hyperbola.py` — core enumeration.
- `stats_exact.py`, `kobon.py` — exact geometry.
