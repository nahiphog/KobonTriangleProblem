# Audit of the claimed N(16) ≤ 72 proof chain

**Auditor:** subagent_02
**Date:** 2026-12-05
**Scope:** `research/kobon16/FINAL_REPORT.md` (the file is `final_report.md` on disk), plus `segment_count.py`, `segment_count16.py`, `sharing_search.py`, `sharing_rays.py`, `incidence_census.py`, `two_tp_rc.py`, and the 2026 parity paper `papers/k28_k22.txt` (Liu–Zhang).
**Method:** line-by-line reading of the report and code, independent exact-arithmetic recomputation of the segment/parity/core claims, and re-running the four census scripts.

---

## 0. Bottom line

The claimed chain does **not** prove N(16) ≤ 72. Two steps are outright false as stated (the parity lemma as applied, and r = 6 ⇒ sh = 0), one is a circular exclusion (t₃ ≥ 6), and the remaining quantitative bound (sh ≤ 2t₃) is explicitly empirical. The report itself contains a **post-audit correction** at the end (lines 394–400) that concedes the key r = 6 failure:

> “The audit (`.cluster/kobon-n16-proof/subagent_02.md`) refuted the earlier conclusion: the step "r = 6 => sh = 0" is false. In the actual r = 6 core the six sector triangles share six segments, one [P, v] on each diagonal ray (verified in exact arithmetic on `r6_exact_best8.json`). Hence the earlier t3 = 1 closure is withdrawn; N(16) <= 72 is open again, with 72 <= N(16) <= 74.”

That correction is correct — I reproduced it independently (§3 below). But the correction only withdraws the t₃ = 1 closure; it does not repair the parity step, the sharing lemma, or the t₃ ≥ 6 exclusion. The report is also internally inconsistent: its headline says “N(16) = 72”, its §0 says “72 ≤ N(16) ≤ 74, with 73 and 74 unexcluded”, and its §6 says the bound is “established modulo one lemma — the per-diagonal law”.

---

## 1. Table of steps

Legend: **PROVEN** = valid proof exists (in the report or supplied here); **CONDITIONAL** = valid only if an identified unproven statement holds; **EMPIRICAL** = supported only by sampling; **WRONG** = false as stated; **CIRCULAR** = assumes what it is proving; **INCONSISTENT** = report contradicts itself.

| # | Step | Verdict | Exact place in the report | Assessment |
|---|------|---------|---------------------------|------------|
| 1 | Segment counting `S = 224 − Σ m(m−2) − parallels`; sharing correction `3T ≤ S + sh` | **PROVEN** as a combinatorial identity, but **misstated** in the report | §1: “w = n(n−2) − 3T = Σ_v m_v(m_v−2) + u − d, where m_v is the multiplicity of vertex v, **u the number of unbounded regions**, and **d the number of double points** (no parallel lines).” | The identity is correct only with **u = number of unused bounded segments** and **d = number of segments used exactly twice**. With the literal definitions (“unbounded regions”, “double points”) it is false: for the simple 72 arrangement, w = 8, Σ = 0, but u = 32 unbounded regions and d = 0. The segment formula itself is `E = n(n−2) − Σ_v m_v(m_v−2) − Σ_classes p(p−1)`; the final report never writes it. The table’s S values (224, 221, 42) are correct. `3T ≤ S + sh` is the definition `sh := 3T − U` (U = distinct used segments), hence a tautology, not a bound; an upper bound on sh is still needed. Parallels are removable by a generic projective transformation (choose the new line at infinity avoiding all intersection points and all triangular cells, so incidences and the bounded-triangle count are preserved), so the no-parallel hypothesis is harmless if stated; the report only says “parallel corrections” are “in place” without showing them. |
| 2 | Parity lemma: a perfect line has a single endpoint (14 segments, 13 flips, double-endpoint parity) | **WRONG as a general lemma; CONDITIONAL/unproven as used** | §“case analysis”: “the parity lemma forces one single endpoint per perfect line avoiding the triple points”; §“Consequence”: “each has a single endpoint by parity”. The paper: “Throughout, A = {ℓ1,…,ℓn} denotes a **simple** arrangement of n lines in R² (no two parallel, no three concurrent).” | The paper’s Corollary 3.5 is proved for simple arrangements. Its Lemma 3.2 (adjacent used segments flip sign) **fails at a double vertex** if the crossing line M carries a triple point and the two adjacent triangles share a segment of M. Concrete 4-line counterexample (exact): L: y=0, M: x=0, B: y=x+1, C: y=−x+1. T = 2, one triple point at (0,1), all four lines perfect, sh = 1, u = 0. The line L avoids the triple point and is perfect, but its two endpoint vertices are both double endpoints; L has **no single endpoint**. Thus “v is a double vertex” and “L avoids the triple points” are **not sufficient**; the legitimate sufficient condition is that no shared segment has its double endpoint on L (in particular sh = 0 at the vertices of L). The report’s own table row “constructed one-triple-point: T = 68, segments 221, used 204, 3T 204, missing 17, imperfect lines 10, single endpoints S = 4” does not record which lines are imperfect. If at least three of the six perfect lines avoid P and each contributes a single endpoint, S = 4 is compatible with the restricted lemma; if all three lines through P are among the ten imperfect lines, then all six perfect lines avoid P and S = 4 would be a counterexample. The table alone is therefore inconclusive — it neither verifies nor refutes the restricted lemma. |
| 3 | Endpoint/sector lemma: at a single endpoint of a perfect line, an adjacent segment of the crossing line is missing | **PROVEN (repairable), but not proved in the report** | §“case analysis”: “the endpoint lemma forces a missing segment at each such vertex”. No proof is given in either `final_report.md` or `report.md`. | A proof exists under the hypothesis actually needed — L perfect and L avoids every multiple point: let v be a single endpoint of L, so v is interior of the crossing line M and M has two bounded segments at v. The triangle on L’s first segment uses one of them. If the other were used, its triangle cannot use L’s first segment (a shared segment needs a multiple endpoint; both endpoints of L’s first segment are double because L avoids multiple points) and cannot use L’s unbounded ray; contradiction. Hence the other segment of M is missing. Then each single endpoint of a perfect line is an endpoint of a missing segment, and each missing segment has two endpoints, so `S_single ≤ 2m`. **Caveat:** the lemma is false without “L avoids multiple points”: in the 4-line example the perfect line M (through P) has a single endpoint at (0,0), while the crossing line L is perfect and has no missing segment. |
| 4 | r = 6 ⇒ sh = 0 (six sector triangles closed by six distinct tangents; adjacent sectors different closers) | **WRONG** | §“r = 6 forces sh = 0”: “1. any shared segment on a ray at P must be shared by the two sector triangles adjacent to that ray (the sectors are all occupied); 2. adjacent sectors are closed by **different** tangents, so their triangles have different third lines and cannot share a segment; 3. hence **sh = 0 at r = 6**.” | False. Different closing lines meet at the shared vertex on the ray, and that meeting point is exactly what creates the shared segment. Exact computation on the report’s own `r6_exact_best8.json` (16 lines): T = 62, t₃ = 7, r = 6 at P = (1/3, 1/6) on lines 6,7,8; there are **six shared segments at P**, one on each ray, each used by the adjacent sector pair; global d = 11, u = 24, sh = 11. The 9-line r = 6 core from `r6_core_analyze.py` has T = 18, E = 38, u = 1, d = 17, t₃ = 7, sh = 17, and again six shared segments at P. The correct local statement is **r = 6 ⇒ sh ≥ 6 at P**. The report’s post-audit correction concedes this. (Both examples contain parallel pairs; the shared-segment count at P is independent of the parallel correction.) |
| 5 | Proposition: T ≥ 73 with one triple point forces r = 6 (u = 8, d = 6, w = 5) | **CONDITIONAL** | §2: “t₃ = 1: a local witness argument (Blanc’s lemma applied to the 13 lines not through the triple point) gives the proposition: if T ≥ 73, then all six sectors at the triple point are triangular (r = 6), with u = 8, d = 6, w = 5.” Proof in `report.md` §4.4. | The d-classification is correct: at a single triple point every double segment is incident to P; the number of adjacent pairs of triangular sectors is 2 or 3 for r = 4 (patterns 110110, 111100), 4 for r = 5, 6 for r = 6; no value 5 occurs. The weak link is the **localized Blanc lemma**: “the 13 lines not through P carry no multiple point, so the localized Blanc lemma gives each of them a witness; … hence u ≥ ⌈13/2⌉ = 7”. This lemma is not proved in the report and is false in general: the 4-line example has u = 0 and its only line avoiding P has no unused segment with an endpoint on it. Also, the proposition is stated for T ≥ 73 but its conclusion “u = 8, d = 6, w = 5” is only the T = 73 case; for T = 74 one gets w = 2 and u = 5 if d = 6, already contradicting u ≥ 7. |
| 6 | Case table for T = 73 and T = 74 (t₃ = 1..5); inequalities `S_single ≥ 13 − q` and `S_single ≤ 2m` | **ARITHMETIC CORRECT; CONDITIONAL on Steps 2, 3, 7** | §“The case analysis closes with the sharing lemma”, table lines 95–105; T = 74 sentence line 107. | I recomputed every row (details in §5). The table’s arithmetic is right: with sh ≤ 2t₃ the maxima of m are 4, 3, 2, 1, 0 for t₃ = 1..5, and the lower bounds 9, 7, 5, 3, 1 exceed the upper bounds 8, 6, 4, 2, 0. But the lower bound `S_single ≥ 16 − 3t₃ − q` is exactly the parity step that fails (Step 2); with a corrected defect term `−sh` the contradictions disappear at the observed extremal values (see §5). The T = 74 sentence “it requires m ≥ 5, i.e. sh ≥ 3 at t₃ = 1” is numerically wrong: with S = 221, m = sh − 1, so m ≥ 5 requires sh ≥ 6; sh ≥ 3 comes from forgetting the triple-point correction (using S = 224). The conclusion (T = 74 excluded) still holds under sh ≤ 2, but the stated arithmetic does not. |
| 7 | Sharing bound sh ≤ 2t₃ for t₃ = 2..5 | **EMPIRICAL** | §“(r, sh) census”: “The bound sh ≤ 2t₃ holds throughout the range relevant to T = 73 (t₃ ≤ 5) and fails only at t₃ = 6, which the counting already excludes (m < 0). So the multi-point case is supported empirically exactly where it is needed, but **the bound remains unproven**.” | Reproduced: `sharing_rays.py` 2935 exact samples, t₃ = 1, sh ≤ 2, sh = 2 only on both rays of one line; `incidence_census.py` 800 float samples, t₃ = 2, sh ≤ 4 (14 cases of sh = 4, all split 2+2, both r = 4, no shared line); `r_sh_census.py` 462 float samples, t₃ = 3 max 5, t₃ = 5 max 8, t₃ = 6 max **14 > 12**. There is no t₃ = 4 data point. The report’s “1165 arrangements with exactly one triple point” is also inaccurate: `sharing_search.py` has 1165 total samples, of which 1116 have t₃ = 1; the full sample reaches sh = 4 at t₃ = 2 and 4. |
| 8 | t₃ ≥ 6 exclusion | **WRONG / CIRCULAR** | §“case analysis”: “The case t₃ = 6 fails even earlier (m < 0)”; §“(r, sh) census”: “fails only at t₃ = 6, which the counting already excludes (m < 0)”. | For t₃ = 6, S = 224 − 18 = 206, so for T = 73, m = S + sh − 3T = sh − 13. “m < 0” requires sh < 13, i.e. exactly sh ≤ 2t₃ = 12 — the bound the same report says **fails** at t₃ = 6 (observed sh = 14). With sh = 14, m = 1 ≥ 0, so there is no contradiction. The exclusion assumes the conclusion. No argument is given for t₃ ≥ 7. |

**Additional row — t₃ = 0:**

| Step | Verdict | Quote | Assessment |
|------|---------|-------|------------|
| t₃ = 0 closed by Blanc/BBL | **PROVEN via BBL; numerical slip** | §2: “t₃ = 0: closed by Blanc’s bound (T ≤ 71).” | The simple-arrangement bound at n = 16 is **72**, not 71: BBL gives ⌊16(3·16−7)/9⌋ = ⌊656/9⌋ = 72, and 72 is attained (Bader). This does not affect the exclusion of 73/74, but “T ≤ 71” is wrong. |

**Overall conclusion:**

| Claim | Verdict | Quote |
|-------|---------|-------|
| “N(16) = 72” | **INCONSISTENT / NOT ESTABLISHED** | Headline: “The maximum … is **N(16) = 72.**” §0: “the unrestricted case is open at 72–74”; line 39: “**72 ≤ N(16) ≤ 74**, with 73 and 74 unexcluded.” §6: “established modulo one lemma — the per-diagonal law”. §“case analysis”: “the entire upper bound reduces to the **sharing lemma**”. Post-audit correction: “N(16) <= 72 is open again, with 72 <= N(16) <= 74.” |

---

## 2. The parity paper: do its lemmas require simple arrangements?

Yes. The paper states its global hypothesis at the start of §2:

> “Throughout, A = {ℓ1, …, ℓn} denotes a **simple** arrangement of n lines in R² (no two parallel, no three concurrent).”

All of Lemma 3.2 (alternating adjacent segments), Lemma 3.3 (good missing segments), Lemma 3.4 (double endpoint parity), and Corollary 3.5 (“For even n, every perfect line in A has at least one single endpoint”) are stated and proved under that hypothesis. The phrase “for even n” in Corollary 3.5 is about n, not about relaxing simplicity. For n = 16, a perfect line has n − 2 = 14 bounded segments and n − 3 = 13 adjacent pairs; 13 flips make the first and last segment signs opposite, while Lemma 3.4 (both endpoints double) would make them equal. The whole argument therefore rests on every adjacent pair actually flipping sign.

### 2.1 Why “the vertex is double” is not enough

Fix a line L and a vertex v = L ∩ M that is a double point (only L and M pass through v). Suppose the two bounded segments s₁, s₂ of L adjacent to v are both used. Lemma 3.2 claims their triangles lie on opposite sides of L. The paper’s proof says the vertex v divides M into two open half-lines, one on each side of v; “the triangle T_{s₁} uses the half-line of M on the same side as s₁, while T_{s₂} uses the opposite half-line.” This is true only if the two triangles use **different** half-lines of M. If M carries a triple point P beyond v, both triangles can use the **same** segment of M from v toward P, and then both can lie on the same side of L. That is exactly a shared segment (a segment used twice), i.e. sh > 0.

### 2.2 Exact 4-line counterexample

Lines (exact rational coefficients, `ax + by + c = 0`):

- L = line 0: `y = 0` → (0, 1, 0)
- M = line 1: `x = 0` → (1, 0, 0)
- B = line 2: `y = x + 1` → (1, −1, 1)
- C = line 3: `y = −x + 1` → (1, 1, −1)

Computed exactly (`Fraction` arithmetic, same triangle/segment logic as `segment_count.py`):

| quantity | value |
|---|---|
| T | 2 |
| triple points | 1, at P = (0,1) = M ∩ B ∩ C |
| bounded segments | 5 |
| used distinct | 5 |
| 3T | 6 |
| sh = 3T − used | 1 |
| missing u | 0 |
| imperfect lines | none (all 4 lines perfect) |
| single endpoints of perfect lines | 1 (on M at (0,0)) |

The line **L is perfect and avoids the only triple point**, yet both its endpoint vertices are double endpoints; L has **no single endpoint**. The two triangles are (L, M, B) and (L, M, C); they share the segment of M from (0,0) to P = (0,1), and both lie above L. This is precisely the failure of Lemma 3.2. It also shows that the paper’s Lemma 4.1 (“if v is a single endpoint of a perfect line ℓᵢ, then ℓⱼ is imperfect”) fails outside simplicity: the perfect line M has a single endpoint at (0,0), while the crossing line L is perfect.

### 2.3 Consequence for the audit

- The paper’s lemmas may be used safely **only when the arrangement is simple**, or when the specific vertex/segment configuration is known to have no shared segment (sh = 0 at that vertex).
- “L avoids the triple points” ensures every vertex **on L** is a double point, but it does **not** ensure that the crossing lines are free of triple points. The 4-line counterexample has exactly this feature: L avoids P, but the crossing line M passes through P and carries the shared segment.
- Therefore the report’s sentence “the parity lemma forces one single endpoint per perfect line avoiding the triple points” is not justified by the cited paper. It needs either (a) a proof that sh = 0 at every vertex of every perfect line avoiding triple points, or (b) a new parity argument that accounts for shared segments.

### 2.4 What the report’s own data says

The table row “constructed one-triple-point: T = 68, segments 221, used 204, 3T 204, missing 17, imperfect lines 10, single endpoints S = 4” does not record which lines are imperfect. If at least three of the six perfect lines avoid P and each contributes a single endpoint, S = 4 is compatible with the restricted lemma; if all three lines through P are imperfect, all six perfect lines avoid P and S = 4 would be a counterexample. The row alone is inconclusive — it neither verifies nor refutes the restricted lemma. What it does show is that the report never measures the quantity it actually needs (single endpoints of perfect lines **avoiding** P); it measures all perfect lines. The 4-line example supplies the missing counterexample to the unrestricted statement.

---

## 3. The r = 6 counterexample in detail

The report’s r = 6 section claims sh = 0 from the fact that adjacent sectors are closed by different tangents. The opposite is true: different closers **meet** at the shared vertex, which is what makes the segment shared.

### 3.1 The 9-line core

Using the exact core from `r6_core_analyze.py` (`ts = [0, 1/4, 1/3, 1/2, −3, −4]`; six tangents to the unit circle plus the three Brianchon diagonals):

```
T = 18
E = 38
u = 1
d = 17
t3 = 7
w = 9
sh = 3T - (E - u) = 54 - 37 = 17
```

Note: this core has two parallel pairs. Its segment count is E = 38 = 63 − 21 − 4 (n(n−2) = 9·7 = 63), so the multiplicity form gives 21 + 1 − 17 = 5 while w = 63 − 54 = 9; the difference 4 is the parallel correction Σ p(p−1). `report.md` §4.5 records this caveat. The six shared segments at P are unaffected by the parallels.

The six sector triangles at P are exactly the report’s fixed bijection:

```
(0,6,8), (1,6,7), (2,7,8), (3,6,8), (4,6,7), (5,7,8)
```

They form a 6-cycle. Consecutive pairs share a line through P:

- (0,6,8) and (1,6,7) share line 6;
- (1,6,7) and (2,7,8) share line 7;
- (2,7,8) and (3,6,8) share line 8;
- (3,6,8) and (4,6,7) share line 6;
- (4,6,7) and (5,7,8) share line 7;
- (5,7,8) and (0,6,8) share line 8.

Each consecutive pair shares the segment from P to the hexagon vertex on that line; the far endpoint is a triple point (two tangents + one diagonal). Exact segment ownership confirms **six shared segments with endpoint P**, each with both endpoints of multiplicity 3. This is the exact opposite of “sh = 0 at r = 6”: the r = 6 structure **forces** at least six shared segments at P.

### 3.2 The 16-line r = 6 arrangement

On the report’s own `r6_exact_best8.json` (16 lines, exact rational coordinates):

```
T = 62
E = 199
u = 24
d = 11
t3 = 7
w = 38
sh = 3T - (E - u) = 186 - 175 = 11
r = 6 at P = (1/3, 1/6), on lines 6, 7, 8
six shared segments at P, one per ray:
  line 6, seg 0: owners (0,6,8),(1,6,7), endpoint multiplicities 3,3
  line 8, seg 1: owners (0,6,8),(5,7,8), 3,3
  line 7, seg 7: owners (1,6,7),(2,7,8), 3,3
  line 8, seg 2: owners (2,7,8),(3,6,8), 3,3
  line 6, seg 1: owners (3,6,8),(4,6,7), 3,3
  line 7, seg 6: owners (4,6,7),(5,7,8), 3,3
```

This arrangement also has two parallel pairs: E = 199 = 224 − 21 − 4, and the corrected identity is w = 21 + 4 + 24 − 11 = 38. The six shared segments at P and the r = 6 count are unaffected by the parallels. The report’s post-audit correction cites this file; the correction is accurate.

### 3.3 The structural dilemma

The report’s verified r = 6 structure has **six distinct tangents**. In that structure the six hexagon vertices are intersections of two consecutive tangents with one diagonal; each is a **triple point**. Hence this form of r = 6 forces at least six additional triple points, so it cannot occur in an arrangement with exactly one triple point. The report applies this structure to the t₃ = 1 case, which is a contradiction:

- If “six distinct tangents” is a theorem for every r = 6 configuration, then r = 6 forces t₃ ≥ 7, so T ≥ 73 with t₃ = 1 is impossible — but the reason is the triple-point count, **not** sh = 0.
- If other r = 6 configurations exist (e.g. one closer line closing two adjacent sectors, giving a double far endpoint and fewer triple points), then the report’s “different closers” premise fails and the sh = 0 conclusion is unsupported.

Either way, the report’s r = 6 ⇒ sh = 0 argument cannot be used to close t₃ = 1. A correct proof would need a separate lemma (“r = 6 forces extra triple points” or “r = 6 forces sh ≥ 6”), which the report does not state or prove.

---

## 4. The case table: arithmetic check

Definitions: n = 16, `S = 224 − 3t₃` (no parallels, all multiple points triple — a point of multiplicity ≥ 4 contributes ≥ 8 > 5 to w, so it is excluded when w ≤ 5), `m = S + sh − 3T` = number of missing segments = u, `q` = number of imperfect lines ≤ m, `P₀ = 16 − 3t₃` = a lower bound on the number of lines avoiding all triple points.

### 4.1 The report’s table (T = 73, 3T = 219)

| t₃ | S | m = S + sh − 219 | sh ≤ 2t₃ ⇒ m ≤ | q ≤ m | P₀ | S_single ≥ P₀ − q | S_single ≤ 2m | contradiction |
|---|---|---|---|---|---|---|---|---|
| 1 | 221 | 2 + sh | 4 | 4 | 13 | 9 | 8 | yes |
| 2 | 218 | sh − 1 | 3 | 3 | 10 | 7 | 6 | yes |
| 3 | 215 | sh − 4 | 2 | 2 | 7 | 5 | 4 | yes |
| 4 | 212 | sh − 7 | 1 | 1 | 4 | 3 | 2 | yes |
| 5 | 209 | sh − 10 | 0 | 0 | 1 | 1 | 0 | yes |
| 6 | 206 | sh − 13 | −1 | — | — | — | — | only if sh ≤ 12; see §4.3 |

The report’s numbers are correct.

### 4.2 T = 74

For T = 74 (3T = 222):

| t₃ | S | m = sh + S − 222 | sh ≤ 2t₃ ⇒ m ≤ | P₀ | S_single ≥ P₀ − q ≥ P₀ − m | 2m | contradiction |
|---|---|---|---|---|---|---|---|
| 1 | 221 | sh − 1 | 1 | 13 | 12 | 2 | yes |
| 2 | 218 | sh − 4 | 0 | 10 | 10 | 0 | yes |
| 3 | 215 | sh − 7 | −1 | 7 | — | — | already m < 0 |
| 4 | 212 | sh − 10 | −2 | 4 | — | — | already m < 0 |
| 5 | 209 | sh − 13 | −3 | 1 | — | — | already m < 0 |

So T = 74 is excluded under the stated premises, but the report’s sentence “it requires m ≥ 5, i.e. sh ≥ 3 at t₃ = 1” is wrong: with S = 221, m = sh − 1, so m ≥ 5 means sh ≥ 6. The value 3 comes from using S = 224 (forgetting the triple-point correction). Since sh ≤ 2 either way, the conclusion is unaffected; the arithmetic statement is not.

### 4.3 The t₃ = 6 row is circular

For t₃ = 6, S = 206 and m = sh − 13. The report says “m < 0”, which requires sh ≤ 12 = 2t₃. But the same report’s census says sh reaches **14** at t₃ = 6 (`r_sh_census.py`: one sample with (t₃, sh) = (6, 14)). With sh = 14, m = 1 ≥ 0, so the contradiction disappears. The t₃ ≥ 6 exclusion therefore assumes the very bound it is trying to use, and that bound is false at t₃ = 6. No alternative argument is given for t₃ ≥ 6 or t₃ ≥ 7.

### 4.4 The parity defect and the corrected table

The report’s lower bound `S_single ≥ P₀ − q` assumes every perfect line avoiding the triple points has a single endpoint. If a shared segment has a double endpoint on a perfect line L, the sign-flip at that vertex fails; a perfect line with an odd number of such non-flips can have two double endpoints and no single endpoint. Each shared segment has at most one double endpoint, hence spoils at most one line. Therefore the correct worst-case bound is

> `S_single ≥ P₀ − q − sh ≥ P₀ − m − sh`.

Using `m = sh − 3t₃ + 5` (from S = 224 − 3t₃ and 3T = 219):

> `S_single ≥ (16 − 3t₃) − (sh − 3t₃ + 5) − sh = 11 − 2sh`.

The upper bound is `S_single ≤ 2m = 2(sh − 3t₃ + 5)`. The corrected comparison is:

| t₃ | P₀ | m | corrected S_single ≥ max(0, 11 − 2sh) | 2m | contradiction iff | observed max sh | contradiction at max? |
|---|---|---|---|---|---|---|---|
| 1 | 13 | 2 + sh | 11 − 2sh | 4 + 2sh | sh ≤ 1 | 2 | **no** (7 vs 8) |
| 2 | 10 | sh − 1 | 11 − 2sh | 2sh − 2 | sh ≤ 3 | 4 | **no** (3 vs 6) |
| 3 | 7 | sh − 4 | 11 − 2sh | 2sh − 8 | sh ≤ 4 | 5 | **no** (1 vs 2) |
| 4 | 4 | sh − 7 | 11 − 2sh | 2sh − 14 | sh ≤ 6 | 8 | **no** |
| 5 | 1 | sh − 10 | 11 − 2sh | 2sh − 20 | sh ≤ 7 | 8 | **no** |

The pattern is exact: the report’s contradictions survive only at the bottom of each empirical sh range. At the **observed extremal values** — t₃ = 1, sh = 2; t₃ = 2, sh = 4; t₃ = 3, sh = 5; t₃ = 5, sh = 8 (low-T census) — the corrected inequalities are all consistent, with no contradiction. For t₃ = 5 at T = 73, m ≥ 0 forces sh ≥ 10; with sh ≤ 10 this means sh = 10, m = 0, and the corrected lower bound is already negative, so there is again no contradiction (the report’s original “S_single ≥ 1 vs 2m = 0” relies entirely on the false parity premise). In particular, the 14 incidence-census cases with t₃ = 2 and sh = 4 (all split 2+2, both r = 4) are exactly the configurations that escape the report’s table. This is not a minor technicality; it is the boundary of the argument.

**Conclusion for Step 6:** the arithmetic is correct, but the table does not establish the contradiction because its parity premise is false in the presence of sharing, and the sharing values that actually occur are precisely the ones that remove the contradiction.

---

## 5. The sharing lemma (Step 7) and the t₃ ≥ 6 exclusion (Step 8)

### 5.1 What the scripts actually show

- `sharing_search.py` (exact `Fraction`, seed 2026, 1500 attempts): **1165 samples**, distribution includes t₃ = 1, 2, 3, 4. For t₃ = 1: sh ∈ {0,1,2} (max 2). For t₃ = 2: sh reaches 4 (4 samples). The report’s phrase “1165 arrangements with exactly one triple point” is inaccurate: 1116 of the 1165 have t₃ = 1, and the full sample reaches sh = 4.
- `sharing_rays.py` (exact, seed 77): **2935 samples** with exactly one triple point; sh ≤ 2; sh = 2 only on both opposite rays of a single line (line 13: 175, line 0: 93, line 1: 70). This exactly matches the report’s table.
- `incidence_census.py` (float, seed 707, 800 attempts): allows ≥ 2 triple points; it records only the first two triple points. Total sh distribution: 0:123, 1:299, 2:270, 3:94, 4:14, ≥5:0. The sh = 4 cases are all split (2,2), both r = 4, shared_line = 0. This matches the report. But the script does **not** enforce “exactly two triple points”, so the report’s “800 arrangements with exactly two triple points” is not literally what was measured.
- `r_sh_census.py` (float, seed 505, 462 samples with multiple triple points): (t₃, sh) distribution includes (2,4), (3,5), (5,8), (6,14). This reproduces the report’s table, including the failure at t₃ = 6.
- `two_tp_from72.py` reproduces the report’s high-T t₃ = 2 table: T = 72 with t₃ = 1 (6 cases), T = 71 with t₃ = 2 (10 cases), T = 70 with t₃ = 2 (4 cases), no T ≥ 72 with t₃ = 2. `two_tp_rc.py` (the narrower probe moving only line 15) finds max T = 67, which is consistent with the report’s claim that the extremal window is narrow but is not the source of the T = 71 table. Note also that the report’s §2 sentence for t₃ ≥ 2 — “handled by the window analysis (d = 2t₃, u ≥ 5, d ≤ 9 for t₃ = 2); these cases do not reach T = 73 in any computed record” (line 271) — is itself an empirical statement, and the equality d = 2t₃ is the old report’s unproven Lemma 2, not a theorem.

### 5.2 Status

The bound sh ≤ 2t₃ is **empirical** for t₃ = 1, 2, 3, 5 and **false** at t₃ = 6 in the sample. There is no t₃ = 4 data. The report itself says “the bound remains unproven” (line 205). Since the entire case analysis reduces to this bound (line 109: “the entire upper bound reduces to the **sharing lemma**”), the proof is empirical at its core.

### 5.3 The t₃ ≥ 6 exclusion

As shown in §4.3, the “m < 0” exclusion for t₃ = 6 uses sh ≤ 12, which the census contradicts (sh = 14). The report’s own text acknowledges the failure at t₃ = 6 while simultaneously claiming the counting excludes it. This is circular. For t₃ ≥ 7 there is no argument at all. A correct exclusion would need either a stronger universal bound on sh (not sh ≤ 2t₃) or a separate structural argument for many triple points.

---

## 6. The core-lemma route (the report’s stated “one remaining lemma”)

The final report’s §3–§6 pursue a different route: the 9-line core lemma `T_core ≤ 18` via the per-diagonal law `(2,1) = 6`. This is independent of the segment/parity chain, but it does not by itself prove N(16) ≤ 72:

1. **The per-diagonal law is empirical.** §5: “**Empirical**, with three structural proof routes falsified: — the per-diagonal law (2,1) = 6.” §6: “established modulo one lemma — the per-diagonal law”. The report’s own classification is EMPIRICAL.
2. **The core lemma bounds only the 9-line core.** A 16-line arrangement containing an r = 6 point has 7 additional lines. The report gives no bound on the gain contributed by those lines. In `report.md` §4.5 this is explicitly “the one quantitative lemma still needed”: `gain ≤ (2m−1)/3` for m ≥ 10, and gain ≤ 6 at m = 9. The final report dropped this lemma but did not replace it. So even a proof of `T_core ≤ 18` would not yield `T ≤ 72` without a gain bound.
3. **The core’s own statistics contradict the r = 6 ⇒ sh = 0 claim.** `report.md` §4.5: “E = 38, u = 1, d = 17, t₃ = 7, and w = 63 − 54 = 9 (the segment identity 3T = E − u + d reads 54 = 38 − 1 + 17).” The d = 17 is global sharing; six of those shared segments are at P. So the core route and the segment route are not independent: the core exhibits exactly the phenomenon that invalidates the segment route’s r = 6 step.

---

## 7. Internal inconsistencies in the report

These are not minor editing issues; they mean the document cannot be read as a single proof.

1. **Headline vs §0 vs §6 vs correction.** “N(16) = 72” (line 7) vs “72 ≤ N(16) ≤ 74, with 73 and 74 unexcluded” (line 39) vs “established modulo one lemma — the per-diagonal law” (line 379) vs “N(16) <= 72 is open again” (line 400).
2. **Two different “single remaining obligations”.** Line 109: “the entire upper bound reduces to the **sharing lemma**”. Line 379: “established modulo one lemma — the **per-diagonal law**”. These are different lemmas in different routes; the report never reconciles them. The post-audit correction withdraws the first route but leaves the second unproven and incomplete (no gain bound).
3. **Waste identity definitions.** Line 257: “u the number of unbounded regions, and d the number of double points”. Correct: u = unused bounded segments, d = segments used twice. With the literal definitions the identity is false.
4. **t₃ = 0 bound.** Line 269: “Blanc’s bound (T ≤ 71)”. The simple bound at n = 16 is 72 (BBL/Blanc), and 72 is attained.
5. **“Six lines through the triple point.”** Line 270: “the six lines through the triple point plus three diagonals”. A triple point has **three** lines, not six. The intended object is the 9-line core (three diagonals through P plus six tangents).
6. **“T ≥ 73 forces exactly one triple point.”** Line 37: “The reduction already shows that T ≥ 73 forces exactly one triple point.” This is only true if the case table (Steps 2, 3, 6, 7) and the t₃ ≥ 6 exclusion (Step 8) are valid. Neither is. The statement is conditional, not proven.
7. **“Verified in all r = 6 configurations (8/8 checked).”** The 8 checked objects are 9-line cores with t₃ = 7, not 16-line arrangements with t₃ = 1. The structural facts of the core (six distinct tangents, six hexagon vertices) cannot occur at t₃ = 1. The section applies a structure from a different case.

---

## 8. Minimal set of unproven statements

To make the report’s segment/parity chain work, the following would be needed. They are listed in order of logical dependency; the first four are the core gaps.

| ID | Statement | Status | Why it is needed |
|----|-----------|--------|------------------|
| U1 | **Sharing lemma:** sh ≤ 2t₃ for t₃ = 1..5 (sharper at t₃ = 1: sh ≤ 2, and sh = 2 only on the two rays of one line; at t₃ = 2: sh ≤ 4). | **EMPIRICAL**; false at t₃ = 6 (sh = 14 > 12); no t₃ = 4 data. | Supplies the m ≤ 4, 3, 2, 1, 0 bounds in the case table. |
| U2 | **Parity/witness lower bound:** every perfect line avoiding all multiple points has a single endpoint, or at least `S_single ≥ 16 − 3t₃ − q`. | **FALSE as a general lemma** (4-line counterexample: perfect L avoiding P, two double endpoints, no single endpoint); unproven for the T ≥ 73 configurations. | Supplies the lower bounds 9, 7, 5, 3, 1. Without it the table has no contradiction. |
| U3 | **Endpoint lemma:** at a single endpoint of a perfect line avoiding all multiple points, the crossing line has a missing segment at that vertex. | **PROVEN** by a short argument (supplied in §1, Step 3), but the report neither states the needed hypothesis nor proves it. | Supplies `S_single ≤ 2m`. |
| U4 | **Localized Blanc lemma:** every line not through the single triple point has an unused segment with an endpoint on it; hence u ≥ 7 at t₃ = 1. | **UNPROVEN and false in general** (4-line example: u = 0, the only line avoiding P has no witness). | Supplies the proposition T ≥ 73 (t₃ = 1) ⇒ r = 6. |
| U5 | **Proposition:** T ≥ 73 with t₃ = 1 forces r = 6 (and for T = 73, u = 8, d = 6, w = 5). | **CONDITIONAL** on U4 plus the correct d-classification (r = 4 → d ∈ {2,3}; r = 5 → d = 4; r = 6 → d = 6; d = 5 impossible). | Reduces t₃ = 1 to the r = 6 case. |
| U6 | **r = 6 handle:** either r = 6 ⇒ sh = 0, or r = 6 is impossible at t₃ = 1, or some other argument that closes the r = 6 case. | **FALSE as stated** (r = 6 ⇒ sh ≥ 6; exact 16-line example sh = 11). The report’s post-audit correction withdraws it. | Needed to close t₃ = 1. |
| U7 | **t₃ ≥ 6 exclusion.** | **CIRCULAR/UNPROVEN.** The m < 0 argument needs sh ≤ 2t₃ at t₃ = 6, which the census contradicts (sh = 14). | Needed to complete the case analysis. |
| U8 | **Per-diagonal law:** each of the three diagonals bounds exactly two (2,1) triangles, so (2,1) = 6; core T ≤ 18. | **EMPIRICAL** (the report’s own §5). Verified over 32 patterns / 26 r = 6 cells / 1,000,000 samples, but no proof. | The report’s alternative route to the core bound. |
| U9 | **Gain bound:** adding the seven outside lines to the 9-line core contributes at most `(2m−1)/3` (m ≥ 10) / 6 (m = 9), so w stays ≥ 8 at n = 16. | **MISSING** from the final report; explicitly “the one quantitative lemma still needed” in `report.md` §4.5. | Without it, T_core ≤ 18 does not bound the 16-line T. |
| U10 | **Correct waste identity:** u = number of unused bounded segments, d = number of segments used twice; `w = Σ m(m−2) + u − d`; with parallels, `+ Σ p(p−1)`. | **PROVEN** (standard counting), but **misstated** in `final_report.md` §1 (“unbounded regions”, “double points”). | Foundation of all counting. |

The **minimal set** that the report’s own segment route needs is roughly **U1 + U2 + U3 + U4 + U5 + U6(replaced) + U7**. Since U2 is false as a general lemma and U6 is false, the route cannot be completed by adding proofs of U1, U4, U5, U7 alone; it needs a new parity argument (U2) and a new r = 6 argument (U6). The alternative core route needs **U8 + U9**, and U8 is empirical and U9 is absent.

---

## 9. What would be needed for a repair

These are suggestions, not claims of proof.

1. **Replace the parity step with a defect-aware statement.** A perfect line L avoiding all multiple points can fail to have a single endpoint only if an odd number of shared segments have their double endpoint on L. Since each shared segment spoils at most one line, the report’s lower bound loses at most sh. A proof that the spoiling lines are always imperfect (or that the defect is even) would restore the bound. The n = 8 example shows this can happen; the r = 6 core shows it can fail. A structural characterization of the spoiling lines is needed.
2. **Replace r = 6 ⇒ sh = 0 with a triple-point count.** In the six-distinct-tangent form, r = 6 forces six hexagon vertices, each a triple point, hence t₃ ≥ 7; this immediately contradicts t₃ = 1. The remaining case (some adjacent sectors share a closer) needs a separate analysis; the census suggests it does not produce r = 6, but that is not proven.
3. **Prove the sharing bound or a weaker sufficient bound.** For the case table, the needed values are sh ≤ 1 at t₃ = 1 (if using the defect-aware parity bound), sh ≤ 3 at t₃ = 2, sh ≤ 4 at t₃ = 3, sh ≤ 6 at t₃ = 4, sh ≤ 7 at t₃ = 5. These are one below the observed maxima in each case; the census’s extremal configurations are exactly the obstruction. A proof must exclude the extremal sharing patterns, not just bound sh generically.
4. **Close t₃ ≥ 6 separately.** The m < 0 argument cannot work at t₃ = 6 because sh = 14 is observed. A structural argument (line incidences, sector counts, or a direct bound on d) is needed.
5. **If using the core route, prove both the per-diagonal law and the gain bound.** The current report proves neither; the per-diagonal law is empirical, and the gain bound is missing from the final report entirely.

---

## 10. Reproduction

All computations below were run in the workspace with Python 3 and exact `fractions.Fraction` arithmetic unless noted.

| Claim | Command | Result |
|---|---|---|
| 4-line parity counterexample | `python .openclaw/tmp/fourline.py` | T = 2, segments 5, used 5, 3T 6, sh 1, missing 0, imperfect none, all 4 lines perfect; line 0 perfect with two double endpoints and no single endpoint |
| 9-line r = 6 core | `python .openclaw/tmp/core_shared2.py` (uses `r6_core_analyze.py`) | T = 18, E = 38, u = 1, d = 17, t₃ = 7, w = 9, sh = 17; six shared segments at P |
| 16-line r = 6 arrangement | `python .openclaw/tmp/r6_16check.py` (uses `r6_exact_best8.json`) | T = 62, E = 199, u = 24, d = 11, t₃ = 7, w = 38, sh = 11; r = 6 at P = (1/3,1/6); six shared segments at P |
| t₃ = 1 sharing census | `python research/kobon16/sharing_rays.py` | 2935 samples, sh ≤ 2, sh = 2 only on both rays of one line (175/93/70) |
| t₃ = 2 incidence census | `python research/kobon16/incidence_census.py` | 800 samples, sh distribution 0:123, 1:299, 2:270, 3:94, 4:14, ≥5:0; sh = 4 all split (2,2), both r = 4 |
| multi-t₃ sharing census | `python research/kobon16/r_sh_census.py` | 462 samples; (t₃, sh) includes (6,14); t₃ = 3 max 5, t₃ = 5 max 8 |
| high-T t₃ = 2 search | `python research/kobon16/two_tp_from72.py` | T = 72/t₃ = 1: 6; T = 71/t₃ = 2: 10; T = 70/t₃ = 2: 4; no T ≥ 72 with t₃ = 2 |
| n = 8 and n = 16 segment counts | `python research/kobon16/segment_count.py`; `python research/kobon16/segment_count16.py` | n = 8: T = 15, segments 42, used 41, 3T 45, missing 1, sh 4; n = 16 simple: T = 72, segments 224, used 216, 3T 216, missing 8, perfect 14, single endpoints 14 |

The scratch scripts are in `.openclaw/tmp/` and use only the workspace’s exact-arithmetic helpers (`stats_exact.inter`, `stats_exact.crosses`) or the same segment/face logic as `segment_count.py`.

---

## 11. Five-line summary

1. The claimed N(16) ≤ 72 chain does **not** close: Step 2 (parity in non-simple arrangements) is false as a general lemma, Step 4 (r = 6 ⇒ sh = 0) is false, Step 8 (t₃ ≥ 6) is circular, and Steps 5–7 are conditional/empirical; the report’s own post-audit correction withdraws the t₃ = 1 closure.
2. Step 4 is refuted exactly: on the report’s `r6_exact_best8.json`, the r = 6 point has **six shared segments** at P (d = 11, u = 24, sh = 11); the 9-line core has d = 17, sh = 17 — the correct statement is r = 6 ⇒ sh ≥ 6, not 0.
3. The 2026 parity paper’s lemmas are proved for **simple** arrangements; Lemma 3.2 fails at a double vertex when the crossing line carries a triple point (4-line counterexample: T = 2, all lines perfect, L perfect avoiding P with no single endpoint, sh = 1), so “L avoids the triple points” is not a sufficient justification.
4. The case table’s arithmetic is correct, but its lower bound `S_single ≥ 16 − 3t₃ − q` ignores up to sh parity defects; with the corrected bound `S_single ≥ 16 − 3t₃ − q − sh = 11 − 2sh`, the contradictions vanish at the observed extremal values (t₃ = 1, sh = 2; t₃ = 2, sh = 4; t₃ = 3, sh = 5; t₃ = 5, sh = 8).
5. Minimal unproven obligations: sh ≤ 2t₃ for t₃ = 1..5; a defect-aware parity/witness lemma; the localized Blanc lemma u ≥ 7; a valid r = 6 handle (e.g. r = 6 forces extra triple points); and a t₃ ≥ 6 exclusion; the alternative core route additionally needs the empirical per-diagonal law and the missing gain bound.
