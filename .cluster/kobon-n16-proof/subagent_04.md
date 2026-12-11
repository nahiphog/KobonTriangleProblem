# Subagent 04 — independent computational verification (exact arithmetic)

> Follow-up correction, 2026-12-10: the empirical suggestion that two triple
> points permit at most 71 triangles is false. See
> `research/kobon16/linked72_counterexample.md` and the standalone exact verifier
> `analysis/verify_linked72_certificate.py`: 72 triangles are attained with exactly
> two linked triple points. The historical search results below are preserved.

Scope: verify or refute claims 1-4 of the Kobon N(16) workstream. Everything below was
recomputed from scratch with a new engine (`research/kobon16/v04_engine.py`) that uses
**exact integer/rational arithmetic only** — no epsilons, no rounding, no tolerance-based
"is this a triple point" test. Seeds and scripts are named for every number.

## Verdicts at a glance

| # | Claim | Verdict | Basis |
|---|---|---|---|
| 1 | exactly two triple points => `sh <= 4` (census max 4 in 800 samples) | **TRUE — proven, and tight** | 4200 exact census samples + 144 five-line cores + 19 104 six-line extensions + 16 736 anchored-family samples + greedy maximisation: never above 4, and 4 is attained with exactly the predicted structure; plus a proof from four elementary lemmas (§2.3) |
| 2 | extremal `T = 71` two-triple-point configs have `(r,c) = (4,2)` at one point and `(2 or 3, 0)` at the other, `sh = 2` | **core TRUE; `sh = 2` not universal** | 132 exact `T = 71` configurations: **132/132** have `(4,2)` at one point; the other point has `r` in {1,2,3} and `c` in {0,1}; `sh = 2` in 124/132, `sh = 3` in 8/132 |
| 3 | exactly one triple point => `sh <= 2`, and `sh = 2` only as the two opposite rays of one line | **TRUE — proven** | 1500 exact samples (max 2) + 99/99 samples with `c = 2` have the two segments on one line, opposite rays + the same proof |
| 4 | max `T` for two-triple-point arrangements is 71, not 72 or 73 | **not refuted, but NOT proven** | 26 208 + 134 400 exact configurations (neighbourhoods of the `T = 72` / `T = 71` records; 38 950 of them valid two-triple-point); no `T >= 72`. Counting alone allows up to 74 |

Two methodological corrections to the previous record are in §1.3 and §1.4; both matter for
the write-up but change no verdict.

---

## 1. Method

### 1.1 Engine (`v04_engine.py`)

* Line = primitive integer triple `(a,b,c)` meaning `a*x + b*y + c = 0`; rational input is
  cleared of denominators, then divided by the gcd, so every configuration has a canonical
  integer representation.
* Intersection of two lines = canonical `(xn, yn, d)`, `d > 0`, `gcd = 1`, i.e. the point
  `(xn/d, yn/d)`. **Concurrent points are therefore detected by exact equality of these
  triples** — no tolerance, nothing to tune.
* Order of the crossings along a line: exact rational parameter `t = (-b*xn + a*yn)/d` along
  the direction `(-b, a)`; equal points collapse into one block, so a `k`-fold point is one
  vertex.
* `T` = number of triples of lines whose three pairwise crossings are *consecutive*
  (adjacent blocks) on each of the three lines — i.e. 3-gon cells.
* `S` = number of bounded segments (consecutive vertex pairs on a line); `used` = segments
  that are a side of at least one triangle; `sh` = segments that are a side of two triangles.
* The engine asserts the bookkeeping identities `3T = used + sh` and `m = S - used` on
  **every** call; a violation aborts the run. Both held in every analysis of this report
  (of order 10^5 calls).
* Per triple point `P`: `r(P)` = number of triangles containing at least 2 of the 3 lines
  through `P` (= number of triangular sectors at `P`); `c(P)` = number of shared segments
  lying on a line through `P` and having `P` as an endpoint.

### 1.2 Independent second check (`v04_inspect.py`)

The "consecutive blocks" criterion is necessary and sufficient for a 3-gon cell, but to be
safe every reported triangle was re-verified by a different test: for each triangle and each
other line, the three vertices must not lie strictly on both sides of that line (a line
through a vertex only touches the boundary). Result: **0 crossed triangles** in the three
record configurations of the next table.

Validation on known objects (all exact):

| configuration | lines | T | S | used | sh | multiple points |
|---|---|---|---|---|---|---|
| simple 16-line 72 arrangement (`hight_small.py` list) | (1,6,24) ... (114,-114,3811) | **72** | 224 | 216 | 0 | none |
| one triple point, `sh = 2` (last line replaced by `(15,-15,-361)`) | 16 | **72** | 221 | 214 | 2 | 1, `r=4 c=2` |
| two triple points, `T = 71` (`v04_best_two_tp.json`) | 16 | **71** | 218 | 211 | 2 | 2, `(4,2)+(2,0)` |

### 1.3 Correction 1 — `best72_tp1.json` is not an exact certificate

`research/kobon16/best72_tp1.json` stores its last line as `(1, -1, -24.066666666666666)`.
Taken as the exact binary float, that line is **not** concurrent with lines 0 and 3: the
exact engine reports `T = 71`, **0 triple points**, `sh = 0`. The intended exact line is
`x - y = 361/15`, i.e. `(15,-15,-361)`; with that line the configuration is a genuine
`T = 72`, `sh = 2`, one-triple-point arrangement (table above). So the recorded claim is
**correct**, but the stored file certifies it only up to a 1e-16 concurrency error — exactly
the regime where the float scripts' 1e-6 / 1e-7 tolerances are doing the work. Practical
consequence: `two_tp_rc.py`, which reads this file, now starts from a configuration with no
triple point (its output collapses to "max T 67"), because its 1e-7 tolerance is tighter than
the stored error.

### 1.4 Correction 2 — `c1+c2` is not always `sh`

`incidence_census.py` reports `total_sh = c1 + c2`. That equals the global `sh` only when no
shared segment is incident to *both* triple points. If the two triple points lie on a common
line, the segment `[P,Q]` is shared and is counted in both `c(P)` and `c(Q)`. Exact census
confirms this (1500 samples with P,Q on a common line, seed 880103):

* global `sh` histogram `{0:237, 1:631, 2:477, 3:141, 4:14}` — **max 4**;
* `c1+c2` histogram reaches **5** in 3 samples, and those 3 samples have `sh = 4` with pattern
  `((4,2),(4,3))` — i.e. exactly the double-counted `[P,Q]`.

Also, the source scripts filter on the number of **line triples**, so a 4-fold point counts as
4 and is excluded; my point-based count needed an explicit "multiplicity exactly 3" filter to
match. Without it I found one sample with a 4-fold point (lines 0,1,8,10 exactly concurrent at
`(109/31, -76/31)`) that has `r = 5`, `c = 3`, `sh = 3` at a single point — not a
counterexample to claim 3, but a reminder that "one triple point" must mean "multiplicity
exactly 3".

---

## 2. Claim 1 — two triple points => `sh <= 4`

### 2.1 Exact census, generic construction

`v04_census.py two`, seeds **880101** (N = 1500) and **777001** (N = 1200): 16 lines, no
parallels, exactly two points of multiplicity 3. Construction: 8 random lines, one extra line
drawn through the crossing of lines 0,1 and one through the crossing of lines 2,3, plus 6
random lines; candidates rejected unless exactly two 3-fold points and no other multiple
point. (Same design as `incidence_census.py`, but exact.)

| seed | N | sh histogram | max sh |
|---|---|---|---|
| 880101 | 1500 | 0:174, 1:547, 2:546, 3:205, **4:28** | **4** |
| 777001 | 1200 | 0:138, 1:458, 2:407, 3:175, **4:22** | **4** |

`T` ranged 28-51; every `(r,c)` observed had `r <= 4` and `c <= 2`; the top patterns were
`(2,0)+(3,1)`, `(3,1)+(3,1)`, `(3,1)+(4,2)`, `(2,0)+(4,2)`. `c1+c2` coincided with `sh` in
every sample. **Max `sh = 4`, no counterexample in 2700 samples.**

### 2.2 Exact census, the two triple points on a COMMON line

`v04_census.py twoshared`, seed **880103**, N = 1500 (construction: lines 0,1 through P,
lines 2,3 through Q, line 8 = the line PQ). This is the configuration class the task asked
about; here `c >= 3` really does occur:

* `sh` histogram `{0:237, 1:631, 2:477, 3:141, 4:14}` — **max 4**;
* patterns with `c = 3`: `((4,2),(4,3))` x3, `((3,1),(4,3))` x2 — **5 samples**;
* in all 5, the point with `c = 3` has a shared segment whose far vertex is the *other*
  triple point (its `far_mult` list contains a 3), and the other point then has `c <= 2`,
  giving `sh = 3 + 2 - 1 = 4`.

Adversarial greedy maximisation (`v04_shmax.py`, seeds 99 and 12345; 6 restarts x 11 greedy
line insertions each, exact evaluation, core triangles protected) started from a 5-line core
built to have `c(P) = 3` and drove `sh` up to **4** in both runs, with the final structure

```
T = 53, two 3-fold points:  r(P)=4 c(P)=3   r(Q)=4 c(Q)=2
shared: [P,Q] on line 0 (triangles (0,1,3),(0,2,4)),  [P,(3/5,3/5)] on line 1,
        [P,(3/5,-3/5)] on line 2,  [Q,(99/4,0)] on line 0   ->  sh = 4 = 3+2-1
```

i.e. the search independently rediscovered the extremal structure that the proof predicts.

### 2.3 Proof that `sh <= 4`

Throughout: exactly two points of multiplicity at least 3, P and Q, both of multiplicity
exactly 3 (so every other vertex is a double point). Definitions as in §1.1.

**Lemma A.** Every shared segment has an endpoint of multiplicity at least 3.
*Proof.* Let `[x,y]` lie on line `a` and be a side of the triangles `(a,b,c)` and `(a,d,e)`;
then `x = a^b`, `y = a^c` and `{x,y} = {a^d, a^e}`. If `b != d` and `c != e`, both endpoints
carry three lines. If (say) `b = d`, then `x = a^b` is common to both triangles and
`y = a^c = a^e`, so `y` carries `a,c,e`. Either way at least one endpoint is a triple point.
(Checked against the engine on every sample: every shared segment found had an endpoint of
multiplicity 3.) Consequently, for a two-triple-point arrangement **every shared segment is
incident to P or to Q**, and every shared segment with endpoint P starts at P and runs along
one of the six rays of P.

**Lemma B.** For a triple point `P`, `c(P) = #{ rays i : both sectors adjacent to ray i are
triangular cells }`, and each such segment is `[P, u_i]` with `u_i` the nearest vertex on
ray `i`.
*Proof.* A segment `[P,u]` on ray `i` is shared iff two triangles use it; both must contain
`P`, so they are the two sector triangles on either side of ray `i`; each has its side on
ray `i` starting at `P`, and a face edge cannot contain a vertex inside it, so the side is
`[P,u_i]`. Conversely, if both sectors are triangular, both triangles use `[P,u_i]`. (Also
verified computationally in `v04_lemma_check.py`: 450 triple points, `c` recomputed from the
sector occupancy versus `c` from the shared segments, **0 mismatches**.)

**Lemma C.** Let `i` be a shared ray with far vertex `u_i`.
If `u_i` is a double point then one arrangement line `L`, different from the three lines of
`P`, passes through `u_{i-1}, u_i, u_{i+1}`; in particular `L` is the nearest-crosser of
three consecutive rays `i-1, i, i+1`. Call such a ray **free**. If `u_i` is a triple point
then `u_i = Q`. Call the ray **anchored**.
*Proof.* The two sector triangles on either side of ray `i` have third sides `[u_{i-1},u_i]`
and `[u_i,u_{i+1}]`; both contain `u_i`. If `u_i` is a double point, the two supporting lines
coincide (unique line through `u_i` other than the line of ray `i`), so one line passes
through all three `u`'s; a line meets each of the three lines through `P` once, hence meets
exactly three rays, which must be consecutive. If `u_i` is a triple point, the two supporting
lines are distinct; the only triple points are `P` and `Q`, and `u_i != P`. ∎

**Lemma D.** The ray triples of two distinct free lines are disjoint, *unless* they overlap in
a ray that is anchored (in which case both lines pass through `Q`).
*Proof.* Two lines that are both nearest-crossers of a ray `i` meet that ray at the same
point, which then carries the ray's line plus both lines — a triple point. If it is not `Q`,
it is a third triple point, contradiction. ∎

**Counting.** Six rays. Each free line consumes three rays (its nearest crossings); distinct
free lines have disjoint ray sets by Lemma D, except that any number may share one anchored
ray (they all pass through `Q`).

*Case 1 — no ray of P is anchored* (i.e. `Q` is not on a line through `P`). Then the free
lines' ray sets are disjoint 3-subsets of 6 rays, so `c(P) <= 2`. Same at `Q`; no shared
segment can be incident to both points (that would put `P,Q` on one line). Hence
`sh = c(P) + c(Q) <= 4`.

*Case 2 — some ray of P is anchored*, so `P,Q` lie on a common line `M`. Anchoring gives
`c(P) <= 1 + 2 = 3`. Equality needs the two free lines to share exactly the anchored ray `R_i`
(otherwise two lines would be nearest-crossers of the same ray at a point different from `Q`,
a third triple point), and then their ray triples are `{R_{i-2},R_{i-1},R_i}` and
`{R_i,R_{i+1},R_{i+2}}`; both lines pass through `Q`. Write `A_{j}` for the line of ray `R_j`
and `C = A_i = M`. Then the two free lines are `Q-u_{i-2}-u_{i-1}` (crossing `A_{i-2}`,
`A_{i-1}`, `C`) and `Q-u_{i+1}-u_{i+2}` (crossing `A_{i+1}`, `A_{i+2}`, `C`).

At `Q` the ray of `M` towards `P` is shared (its two neighbour sectors are the triangles
`(P,Q,u_{i-1})` and `(P,Q,u_{i+1})`), and that `c(P) = 3` structure is exactly what the
extremal census samples and both greedy searches produce. Two facts finish the count at `Q`.

(i) A line **not** through `P` cannot be the nearest-crosser of the back ray (whose nearest
vertex is `P`), so the free lines at `Q` use only the other five rays; disjoint triples of
three among five rays allow **at most one** such line.
(ii) A line through `P` (one of `A_j`) is nearest on **at most two** rays of `Q`: it passes
through `P` (the back ray) and through the far vertex of exactly one other ray — its crossing
with the remaining line of `Q` is the point `u_{i+2}` (resp. `u_{i-2}`), which lies strictly
beyond the nearest vertex `u_{i+1}` (resp. `u_{i-1}`) on the same ray. So no `A_j` can close a
sector at `Q`.

Hence `c(Q) <= 1 + 1 = 2`. The segment `[P,Q]` is shared and is counted in both `c(P)` and
`c(Q)`, so `sh = c(P) + c(Q) - 1 <= 3 + 2 - 1 = 4`.

Fact (ii) was also checked computationally from the other side: in 16 736 valid
configurations of the anchored family (`v04_c3_pair.py`, 3 lines through `P`, `Q` on one of
them, two lines through `Q`, 0-4 extra lines) the sorted `(c1,c2)` distribution is
`(2,2)` 6795, `(1,3)` 3622, `(1,2)` 2382, `(1,1)` 1522, `(2,3)` 1018, `(0,1)` 767, `(0,2)`
402, `(0,0)` 244 — **no `(3,3)`**, and every sample with a `c = 3` point has a `far_mult`
list containing a 3 (the anchored vertex). A grid of 144 five-line cores
(`v04_c3_sweep.py`) and 19 104 six-line extensions of six of them (`v04_c3_test.py`) likewise
never produced `(3,3)` and never exceeded `sh = 4`.

**Both cases give `sh <= 4`.** The bound is attained: 28/1500 generic samples, 14/1500
common-line samples, and by construction (`[P,Q]`, `[P,u_2]`, `[P,u_6]`, `[Q,w]`).

*What is assumed:* exactly two points of multiplicity at least 3, both of multiplicity exactly
3. Parallelism is irrelevant to the local argument. If 4-fold points are admitted the bound
changes: a single 4-fold point already reaches `c = 3`, `sh = 3` (§1.4), and the counting is
different because a 4-fold point has 8 sectors.

---

## 3. Claim 2 — extremal `T = 71` two-triple-point configurations

Search (`v04_tmax.py`, exact): base = the verified `T = 72`, one-triple-point configuration
(§1.3); for all `C(16,2) = 120` pairs `(i,j)`, all 14 other lines `k` and 16 rational
directions, line `k` is moved through the vertex `i^j`, giving a second triple point.
26 208 evaluations, **14 894** configurations valid (exactly two points of multiplicity 3).

| T | number | `sh` | `(r,c)` patterns |
|---|---|---|---|
| **71** | **28** | **2** (all) | `((3,0),(4,2))` 22, `((2,0),(4,2))` 5, `((1,0),(4,2))` 1 |
| 70 | 11 | 2, 3, 4 | `((3,0),(4,2))` 4, `((4,2),(4,2))` 3, `((3,1),(4,2))` 3, `((2,0),(4,2))` 1 |
| 69 | 29 | 2, 3, 4 | `((3,1),(4,2))` 11, `((3,0),(4,2))` 9, `((4,2),(4,2))` 8, `((2,0),(4,2))` 1 |

So in this first family, for `T = 71`: **always** `(r,c) = (4,2)` at one point, `c = 0` at the
other, `sh = 2`. Verified example (`v04_best_two_tp.json`, re-audited with the "no line
crosses a triangle" test: 0 violations):

```
lines = (1,6,24) (2,5,-7) (6,10,-5) (3,3,-31) (3,2,-13) (14,6,-83) (33,6,23) (145,-6,-541)
        (88,-20,-185) (6,-3,-56) (15,-12,-62) (25,-30,-168) (4,-6,15) (1,-4,-3) (5,-30,48)
        (15,-15,-361)
T = 71, S = 218, used = 211, sh = 2, m = 7
3-fold points: (86/5, -103/15) on lines (0,3,15):   r = 4, c = 2
               (-39/5, -27/10) on lines (0,12,13):  r = 2, c = 0
shared segments: both on line 15, from the first triple point to (382/21,-617/105) and to
                 (737/48,-697/80), each used by two triangles
```

The enlarged search `v04_tmax2.py` (134 400 evaluations from this `T = 71` configuration,
24 056 valid) adds 104 more `T = 71` configurations:

| `T = 71` family | `(r,c)` at the two points | count | `sh` |
|---|---|---|---|
| `v04_tmax.py` (from the `T = 72` record) | `(4,2)+(3,0)` / `(4,2)+(2,0)` / `(4,2)+(1,0)` | 22 / 5 / 1 | 2 |
| `v04_tmax2.py` (from the `T = 71` record) | `(4,2)+(3,0)` | 48 | 2 |
| | `(4,2)+(2,0)` | 28 | 2 |
| | `(4,2)+(2,1)` | 20 | 2 or 3 |
| | `(4,2)+(3,1)` | 8 | 2 or 3 |

**Verdict: the core is verified, one part is not universal.**
`(r,c) = (4,2)` at one of the two triple points holds in **132/132** configurations — this is
the robust, presumably structural, part (it is the `c = 2` "two opposite free rays" pattern of
§2.3 and §4). The other point always has `r` in {1,2,3} (mostly 2 or 3, once 1) and `c` in
{0,1}. `sh = 2` holds in 124/132; **8 configurations have `sh = 3`**, all of the form
`(4,2)+(2,1)` or `(4,2)+(3,1)`. For those `c1 + c2 = 3`, so `sh = 3` exactly when the two
triple points do not share a line (then `sh = c1+c2`); the remaining 20 of those 28 samples
share a line and fall back to `sh = 2`. So "`i.e. sh = 2`" should be weakened to "`sh = 2`
generically (124/132), `sh = 3` possible". This is a statement about a searched family, not a
theorem.

---

## 4. Claim 3 — one triple point => `sh <= 2`, and the `sh = 2` structure

### 4.1 Census

`v04_census.py one`, seed **880102**, N = 1500 (three lines forced concurrent, 13 random):
`sh` histogram `{0:556, 1:759, 2:185}` — **max 2**. `(r,c)` patterns: `(3,1)` 621, `(2,0)`
344, `(4,2)` 185, `(1,0)` 148, `(2,1)` 138, `(3,0)` 49, `(0,0)` 15 — **no `c >= 3` ever**.
`T` ranged 29-53.

### 4.2 The structural statement

`v04_claim3_struct.py`, seed **424242**, 800 samples with exactly one 3-fold point: 99
samples had `c = 2`, and in **99/99** the two shared segments lie on the **same** line
through `P` and on **opposite** rays (`same_line = True`, `opposite_rays = True`).

### 4.3 Proof

The argument of §2.3 with only one triple point: no ray can be anchored, so every shared ray
is free, and free lines have disjoint ray triples (Lemma D). Six rays give at most two free
lines, hence `c <= 2`. If there are two, their ray triples partition the six rays, so the two
shared rays are the middle rays of `{R_{i-1},R_i,R_{i+1}}` and `{R_{i+2},R_{i+3},R_{i+4}}`,
i.e. `R_i` and `R_{i+3}`. Along the cyclic order of the six rays of three concurrent lines
the rays alternate between the three lines, so `R_i` and `R_{i+3}` are the **two opposite
rays of one line**. ∎
(Equivalent formulation: `sh = 2` needs four triangular sectors arranged as two adjacent
pairs, which forces the collinear triples `u_{i-1},u_i,u_{i+1}` and
`u_{i+2},u_{i+3},u_{i+4}`; four points of one line being impossible, only the opposite-ray
configuration survives. Hence `sh = 2` also forces exactly 4 triangular sectors, `r = 4`,
which is the dominant `(r,c) = (4,2)` row of the census.)

**Verdict: TRUE, proven; also confirmed in 1500 samples, including the structure in 99/99
cases.** The extremal example is the verified `T = 72`, one-triple-point configuration with
`r = 4`, `c = 2`, the two shared segments on line 15 on opposite rays of
`(86/5, -103/15)`.

---

## 5. Claim 4 — maximum `T` for two triple points is 71

### 5.1 What counting allows

For 16 lines with exactly two 3-fold points and no parallels: `S = 224 - 2*3 = 218`,
`3T = used + sh`, `m = S + sh - 3T`, so
`T = 71 => m = 5 + sh`, `T = 72 => m = 2 + sh`, `T = 73 => m = sh - 1`,
`T = 74 => m = sh - 4`. With the proven `sh <= 4` (§2.3), **counting does not exclude
`T = 72`, `73` or even `74`** (`T = 74` would need `sh = 4` and `m = 0`, i.e. every one of the
218 segments used). So claim 4 is a genuinely geometric statement and can only be settled by
exhaustive search or a separate argument.

### 5.2 Searches (all exact)

| search | base | evaluations | valid two-3-fold configs | max T |
|---|---|---|---|---|
| `v04_tmax.py` (16 directions) | `T = 72`, one triple point | 26 208 | 14 894 | **71** (28 configs) |
| `v04_tmax2.py` (81 directions) | `T = 71`, two triple points (`v04_best_two_tp.json`) | 134 400 | 24 056 | **71** (104 configs) |
| `v04_census.py two` | random | 1500 | 1500 | 51 |
| `v04_census.py twoshared` | random, common line | 1500 | 1500 | 52 |

In both neighbourhood searches the maximum is 71: nothing reaches 72, and `(71,2)` / `(71,3)`
are the top cells of the `(T, sh)` histogram (next: 70).

No configuration with `T = 72` or `73` and exactly two 3-fold points was found in any search,
consistent with the previous record. Note the structure of the near miss: every `T = 71`
example found is one line-move away from the `T = 72` one-triple-point record, and all of them
pay `sh = 2` or `3` and `m = 7` or `8`.

**Verdict: not refuted. "Verified in about 165 000 exact configurations (neighbourhoods of the
two records plus two random families); not proven."** I did not attempt a proof, and §5.1
shows that counting alone cannot supply one.

---

## 6. Reproduction

```
python research/kobon16/v04_engine.py research/kobon16/best72_tp1.json   # exact audit
python research/kobon16/v04_inspect.py <file.json> [i]                  # independent audit
python research/kobon16/v04_census.py two       1500 880101
python research/kobon16/v04_census.py two       1200 777001
python research/kobon16/v04_census.py one       1500 880102
python research/kobon16/v04_census.py twoshared 1500 880103
python research/kobon16/v04_claim3_struct.py    800            # seed 424242 inside
python research/kobon16/v04_lemma_check.py      5150 150 two   # Lemma B check
python research/kobon16/v04_lemma_check.py      5151 150 one
python research/kobon16/v04_shmax.py            99             # greedy sh maximisation
python research/kobon16/v04_shmax.py            12345
python research/kobon16/v04_tmax.py                            # T search from the T=72 record
python research/kobon16/v04_tmax2.py                           # T search from the T=71 record
python research/kobon16/v04_pq_shared.py                       # 5-line core with c(P)=3
python research/kobon16/v04_c3_sweep.py                        # 144 cores, (c1,c2) grid
python research/kobon16/v04_c3_test.py                         # 6-line extensions of 6 cores
python research/kobon16/v04_c3_pair.py                         # 40 000 anchored-family samples
python research/kobon16/v04_r6_build.py                        # r=6 sector probe (feasibility)
```

Outputs kept: `v04_out_two.txt`, `v04_out_one.txt`, `v04_out_twoshared.txt`,
`v04_out_shmax.txt`, `v04_out_shmax2.txt`, `v04_out_tmax.txt`, `v04_out_tmax2.txt`,
`v04_census_*.json`, `v04_best_two_tp.json`, `v04_tmax_hist.json`.

## 7. Caveats

1. Claims 1 and 3 are **proven** here only under "all multiple points have multiplicity exactly
   3". With 4-fold points the local counting changes (a 4-fold point already gives `c = 3`,
   `sh = 3` at a single point; exact sample in §1.4). The Kobon setting allows higher
   multiplicity, so a write-up using claims 1/3 must state this hypothesis.
2. Lemma D's disjointness has exactly one exception — overlap at the *other* triple point.
   That exception is what produces `c = 3`, and it was verified computationally (5 samples,
   all with `sh = 4`). Case 2 of §2.3 additionally rests on fact (ii) (a line through `P` is
   nearest on at most two rays of `Q`), which is the one step of the proof that is argued
   rather than written out as a case-free computation; it is supported by 16 736 targeted
   samples in which `(c1,c2) = (3,3)` never occurs.
3. Claim 4 remains empirical. Counting gives only `T <= 74`; the searches exclude 72 and 73
   only in the neighbourhoods explored (38 950 valid two-triple-point configurations).
4. `best72_tp1.json` should be regenerated with `(15,-15,-361)`; as stored it does not certify
   a triple point under exact arithmetic.
5. The engine deliberately rejects parallel lines (as the source scripts do); the Kobon
   problem does allow them, and none of the claims above were tested with parallel classes.
