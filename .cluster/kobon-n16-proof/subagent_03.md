# Subagent 03 — Literature report: upper bounds on triangular faces for non-simple line arrangements, and N(16)

Scope: arrangements of n straight lines in the real affine plane with few triple points.
Date of search: 2026-12-05. All sources below were actually retrieved in this session; URLs given.
Anything marked **[derived]** is my own arithmetic from a retrieved formula, not a published claim.

---

## 0. Bottom line

- The **only** upper bound in the literature that applies to arrangements with multiple points is
  **Tamura's bound** `N(n) ≤ floor(n(n−2)/3)`. For n = 16 this is **74**. There is **no** published
  improvement for non-simple arrangements, and the most recent (Nov 2026) survey-paper states this
  explicitly: *"For non-simple arrangements the only applicable upper bound is (1.2) … the literature
  gives no intermediate bound for non-simple arrangements."*
- The **only** published bound that is specific to *simple* arrangements and is **violated** by
  triple points is Blanc's `floor(n(n−5/2)/3)`; Parpalak–Utkin give infinite families with **two
  triple points** that beat it by exactly 1. So Blanc's bound is *not* a bound beyond simple arrangements.
- For **N(16)** the published state is `72 ≤ N(16) ≤ 74`. Lower bound 72 = Bader's 16-line
  construction (equals the simple/Blanc value). Upper bound 74 = Tamura. **No source gives 73.**
- **Nothing closes our gap.** The closest is Parpalak–Utkin's Conjecture 5.1, which — with their
  identity (C.2) — would give `N(16) = 72` exactly [derived], but it is explicitly a conjecture and
  their exhaustive verification stops at n = 14.
- The "k-sets / sector / empty triangles" strand produced **nothing transferable**: those are
  point-set or level-complexity results, and I found no paper that uses them to bound triangle
  counts in arrangements with multiple points.

---

## 1. Queries actually run

| # | Query |
|---|---|
| 1 | `Kobon triangles triple points bound arrangements of lines` |
| 2 | `Bartholdi Blanc Loisel bound triangular faces arrangements lines non-simple` |
| 3 | `Kobon N(16) 72 73 74 upper bound` |
| 4 | `Tamura bound improvement Kobon triangles arrangements` |
| 5 | `Felsner Kriegel "Triangles in Euclidean arrangements" bound n(n-2)/3 pseudolines` |
| 6 | `arrangements of lines with few triple points number of triangular faces bound` |
| 7 | `k-sets arrangements of lines triangles bound Edelsbrunner Welzl k-set problem` |
| 8 | `"empty triangles" arrangement of lines bound number` |
| 9 | `Roudneff "maximum number of triangles" arrangements of pseudolines reduced arrangements proof` |
| 10 | `Roberts theorem simple arrangements n-2 triangles Levi nonsimple at least n triangles survey` |
| 11 | `"sector" argument counting triangles arrangement of lines double counting vertices bound` |
| 12 | `Savchuk Constructing Optimal Kobon Triangle Arrangements SAT solving upper bound 16 lines` |
| 13 | `"Kobon" "16 lines" 73 triangles arrangement unknown exact value` |
| 14 | `arXiv line arrangement "triple points" triangular faces upper bound depends on number of triple points` |

Query 4 ("Tamura bound improvement") returned **entirely irrelevant** results (unrelated Tamura,
a different author). No paper titled or framed as an improvement of Tamura's bound exists in what
the engine surfaced; the only "improvement" document is Clément–Bader (see §4), which is a draft
and is known to be flawed.

Query 11 ("sector argument") returned only school-level triangle-counting pages. **No mathematical
use of a "sector argument" for line arrangements was found.**

---

## 2. Primary source: Parpalak & Utkin, *Non-simple Arrangements of Lines and Pseudolines with Many Triangles*

- Title: **Non-simple Arrangements of Lines and Pseudolines with Many Triangles**
- Authors: Roman Parpalak, Denis Utkin
- arXiv: **2611.03096v1** [math.CO], dated **2 November 2026**, 72 pages
- URLs: <https://arxiv.org/abs/2611.03096> · <https://arxiv.org/html/2611.03096v1> · <https://arxiv.org/pdf/2611.03096>
- Code/data: <https://github.com/parpalak/nonsimple-arrangements>

This is the single most relevant paper and it is essentially *about our exact question*. I read the
abstract, §1.1, §3.6, §5.2, Appendix C.1–C.2 and the reference list from the HTML full text.

### 2.1 What it establishes (theorems)

1. **Construction beating Blanc's bound with only two triple points.**
   For `n = 6·2^t + 2` (8, 14, 26, 50, …) there are straight-line arrangements with **exactly two
   triple points** and `(n(n−5/2)+1)/3` triangles — **one more than Blanc's simple bound allows**.
   This is an adaptation of the **Bartholdi–Blanc–Loisel doubling** to the even case.
   (For n = 14 this is 54 vs Blanc's 53; Maiorana found it independently.)
   → This is the only "generalization of BBL beyond simple arrangements" that exists, and it is a
   **lower-bound / construction** result, not an upper bound.

2. **Exhaustive enumeration, simple or not, for even n ≤ 12**, plus n = 14:
   `K(n) = K_ps(n) = 7, 15, 25, 38, 54` for `n = 6, 8, 10, 12, 14` (Theorem 3.11). Here `K_ps` is the
   pseudoline (non-stretchable-in-general) maximum with **vertices of arbitrary multiplicity**.
   For n = 8, 12, 14 **every** optimum has multiple points. n = 14 cost ~700 vCPU-hours.

3. **n = 11 is settled even with multiple points**: no arrangement of 11 pseudolines has 33
   triangles, so `K(11) = 32` (Theorem 3.12).

4. **Conjecture 5.1** (explicitly a conjecture): for even n, an arrangement of n pseudolines has at most
   `floor(n(n−2)/3) − floor(n/6)` triangles. Equivalently, with the *waste*
   `w := n(n−2) − 3a₃`, the conjecture is `w ≥ n/2 − 1`.

### 2.2 The exact sentence about our gap

From §5.2, verbatim (HTML text):

> "For non-simple arrangements the only applicable upper bound is (1.2). It is often referred to as
> Tamura's bound [23]. For even n ≥ 6 it is attained by no known arrangement, from the literature or
> from this paper. The gap is at least floor(n/6), and we conjecture that this holds in general."

and from §1.1:

> "Still, none of these examples attains the general bound (1.2), and **the literature gives no
> intermediate bound for non-simple arrangements**."

That second sentence is a direct, citable confirmation that our target — an upper bound strictly
between Blanc's simple bound and Tamura's bound for arrangements with a few triple points — **does
not exist in the published literature as of Nov 2026**.

### 2.3 The technical tool that *is* available (Appendix C.1, Lemma C.1)

For every arrangement of n ≥ 3 pseudolines:

```
w := n(n−2) − 3·a₃  =  u − d + Σ_v m(v)(m(v) − 2)          (C.2)
```

where `u` = number of unused segments, `d` = number of double segments, `m(v)` = multiplicity of
vertex v. If all multiple points are triple points this is `w = 3t₃ + u − d`.

Also **Corollary C.6**: `u ≤ w + (3/2)·t₃`.

Everything is proved by a **discharging / charge-conservation** argument: charge
`m(v)(m(v)−2)` per vertex, `+1` per unused segment, `−1` per double segment; total = w.

This is the correct modern formalisation of the "segment accounting" that Tamura/Roudneff/Blanc
use, and it is the natural starting point for any t₃-dependent bound.

### 2.4 What it does NOT do

- It gives **no theorem** of the form `a₃ ≤ f(n, t₃)` for fixed small t₃. Search of the full text
  found no such statement.
- It does **not** touch n = 16 at all. Enumeration stops at 14; the constructed series are
  8, 14, 26, 50, … and 18·2^t+2, 30·2^t+2 (38, 74, …). 16 is in none of them.
- Conjecture 5.1 is unproven; the paper is candid that they "have no such guarantee".

---

## 3. The general non-simple bound: Tamura, Roudneff, Felsner–Kriegel

### 3.1 Tamura's bound = the only applicable one

- **Wikipedia, "Kobon triangle problem"** — <https://en.wikipedia.org/wiki/Kobon_triangle_problem>
  (retrieved). States: *"Saburo Tamura proved that the number of nonoverlapping triangles realizable
  by k lines is at most ⌊k(k−2)/3⌋"*, and gives the table row `Tamura's upper bound` = **74 at k = 16**.
  Also lists the "best known solution" = 72 at k = 16.
  Note: this page also asserts *"the upper bound for even values k can be improved: ⌊k(k−7/3)/3⌋.
  This bound can be reached for 10, 12 and 16"* — that is **Blanc's simple-arrangement bound**, and
  the claim "can be reached for 10, 12" is only true via **non-simple** arrangements (Parpalak–Utkin
  Thm 3.11). The page's phrasing blurs simple/non-simple; do not rely on it for the non-simple case.

- **Wolfram MathWorld, "Kobon Triangle"** — <https://mathworld.wolfram.com/KobonTriangle.html>
  (retrieved, full text). Explicit: *"Bader's 16-line construction with 72 triangles reaches the
  simple bound … For unrestricted arrangements, these results give 72 ≤ N(16) ≤ 74, using Tamura's
  bound for the upper limit."* Its comparison table gives, at n = 16: Tamura 74, Clément–Bader
  proposed 74, Bartholdi et al. 72, Blanc 72.
  **This is the cleanest published statement of the exact state of N(16).**

- **OEIS A006066** — <https://oeis.org/A006066> (retrieved). Table row: `16  >= 72  74  [Bader]`.
  Upper-bound column is `A032765(n−2) = floor(n(n−2)/3)`. Also records (comment by P. Savchuk,
  Oct 09 2026) that **Clément–Bader Lemma 1 Step 3 is false**, and (comment by R. Parpalak,
  Nov 22 2026) that `a(11) = 32` now holds for arbitrary multiplicity.

### 3.2 Roudneff 1996 — the projective bound for *arbitrary* arrangements

- J.-P. Roudneff, *The maximum number of triangles in arrangements of pseudolines*,
  J. Combin. Theory Ser. B **66** (1996) 44–74.
  URL (publisher PDF, surfaced by search): <https://www.sciencedirect.com/science/article/pii/S0095895696900064/pdf>
  (I did **not** open the PDF; content below is from Felsner–Kriegel's detailed summary, which I did read.)
- Result: `p₃(A) ≤ floor(N(N−1)/3)` for **every** projective arrangement of N pseudolines, N ≥ 9 —
  simple or not. This is the only *proved* bound in the literature that genuinely handles multiple
  points at general multiplicity.
- **Method (important for us):** perturb high-degree vertices; `p₃` is maximised by a **"reduced
  arrangement"**, which has **no vertex of degree > 4** (i.e. only double, triple, quadruple points).
  The crux is the weighted inequality
  `3p₃ ≤ 2(t₂ + 3t₃ + 6t₄)`,
  combined with `Σ_k C(k,2) t_k = C(n,2)`.
  This is precisely a *charging/sector* argument in which a **triple point is worth 3** and a
  **quadruple point worth 6** — i.e. higher multiplicities are *cheap*, which is exactly why the
  argument cannot be tightened by counting triple points.

### 3.3 Felsner–Kriegel 1999 — the affine bound, asserted not written

- S. Felsner, K. Kriegel, *Triangles in Euclidean Arrangements*, Discrete Comput. Geom. **22** (1999) 429–438.
  URLs: <https://link.springer.com/article/10.1007/PL00009471> ·
  author PDF <https://page.math.tu-berlin.de/~felsner/Paper/tri.pdf> (downloaded and text-extracted).
- **Theorem 2(3):** for every arrangement B of n pseudolines in E², `p₃(B) ≤ (1/3)n(n−2)`, equality
  for infinitely many n. Stated for **arbitrary** (non-simple) arrangements.
- **But:** the paper says verbatim
  > "The upper bound … claimed in (3) of Theorem 2 can be proved along the lines of Roudneff's upper
  > bound for the projective case. The proof is long and the changes necessary to adapt it to the
  > Euclidean case are obvious. Therefore, we will refrain from elaborating on it and refer to
  > Roudneff's original paper."

  So the affine non-simple bound is **asserted by adaptation, never written out**. Parpalak–Utkin
  echo this: *"Felsner and Kriegel claim that the proof can be adapted to the affine case."*
  → Flag for us: the literature's `floor(n(n−2)/3)` for non-simple **affine** arrangements rests on
  a proof sketch. That is a soft spot, but it works *against* us (it is the bound we want to beat).
- Other content of the paper is about **minima**: `p₃ ≥ n−2` for simple, `p₃ ≥ 2n/3` for non-simple
  (best possible). Not useful for upper bounds.
- Also gives **Corollary 3**: if `p₃(B) < n−2` then B is non-stretchable — an angle for lower-bound
  arguments, irrelevant here.

### 3.4 Bartholdi–Blanc–Loisel and Blanc

- N. Bartholdi, J. Blanc, S. Loisel, *On simple arrangements of lines and pseudo-lines in P² and R²
  with the maximum number of triangles*, Contemp. Math. 453 (2008) 105–116.
  PDF: <https://algebra.dmi.unibas.ch/blanc/articles/simplearrangements.pdf> (surfaced by search; I
  did not extract it, but its scope is fixed by the title and by Parpalak–Utkin's citations).
  **Simple arrangements only.** Its "doubling" is the engine Parpalak–Utkin adapt.
- J. Blanc, *The best polynomial bounds for the number of triangles in a simple arrangement of n
  pseudo-lines*, Geombinatorics **21** (2011) 5–17.
  Bound: `a₃ ≤ floor(n(n−5/2)/3)` — **only for simple arrangements**.
  For n = 16: floor(16·13.5/3) = **72**.
  **This bound is false in general**: Parpalak–Utkin's two-triple-point family exceeds it by 1 at
  n = 8, 14, 26, 50, …, and Kabanovich's 12-line arrangement attains 38 where no simple one does.

---

## 4. Clément–Bader 2007 — the one attempt to tighten Tamura, and it is broken

- G. Clément, J. Bader, *Tighter Upper Bound for the Number of Kobon Triangles*, draft,
  timestamp 21 Dec 2007. **URL: <https://oeis.org/A006066/a006066.pdf>** (downloaded, text-extracted,
  full 3 pages read).
- Claim (their Theorem 1): `K(n) ≤ floor(n(n−2)/3) − 1{n mod 6 ∈ {0,2}}`.
  Their Table I row for n = 16 is **74** — i.e. for `n ≡ 4 (mod 6)` their "improvement" gives nothing.
- **The proof is invalid, and it fails exactly at multiple points.** Their Lemma 1, step 3 asserts:
  > "every intersection point with more than two corresponding lines is part of at most two pairs of
  > triangles that share a common side."

  This is false. Counterexample (recorded by Savchuk on OEIS, Oct 2026, and by MathWorld): the
  6 lines consisting of the 3 sides and the 3 medians of a triangle; the centroid belongs to **six**
  pairs of side-sharing triangles. Parpalak–Utkin also flag it. MathWorld: *"Their proof has a gap.
  The common point of the three medians of a triangle belongs to six pairs of triangles sharing a
  side … whereas their argument allows at most two."*
- **Relevance:** this is the *only* published attempt to convert "triple points do not pay for
  themselves" into a numerical bound, and it is exactly the step that is wrong. It is evidence that
  a naive local charging at a triple point cannot work; any successful argument must handle
  multiplicity-3 vertices globally.

---

## 5. N(16): the published state, precisely

| Item | Value | Source |
|---|---|---|
| Lower bound | 72 (Bader, 16-line construction) | MathWorld; OEIS A006066 row `16 >= 72` |
| Upper bound (unrestricted) | 74 = ⌊16·14/3⌋ = ⌊224/3⌋ | Tamura; Wikipedia table; MathWorld table |
| Upper bound, simple only | 72 = ⌊16·13.5/3⌋ | Blanc 2011; MathWorld table |
| Clément–Bader "improvement" | 74 (no change for 16 ≡ 4 mod 6) | Clément–Bader Table I |
| Exact value | **unknown** | all of the above |

No source I retrieved asserts `N(16) ≤ 73`, and none asserts `N(16) = 72`.

**Derived reformulation [my arithmetic, from Parpalak–Utkin (C.2) and Conjecture 5.1]:**
For n = 16, `n(n−2) = 224`, so `w = 224 − 3a₃` and `w ≡ 2 (mod 3)`. Hence

| a₃ | w = 224−3a₃ |
|---|---|
| 74 | 2 |
| 73 | 5 |
| 72 | 8 = n/2 |

Conjecture 5.1 says `w ≥ n/2 − 1 = 7`, which with `w ≡ 2 (mod 3)` forces `w ≥ 8`, i.e. **a₃ ≤ 72**,
i.e. (with Bader's construction) **N(16) = 72 exactly**. So *the conjecture, if proved only for n = 16,
settles our problem.* Equivalently, in the form used in §5.2: one must rule out `w = 2` and `w = 5`,
i.e. prove `d ≤ 3t₃ − 5` (using `w = 3t₃ + u − d` with u = 0 at w ≤ 5).

This is the sharpest published-adjacent target I found. It is a **conjecture**, not a theorem, and
the authors' own verification stops at n = 14.

---

## 6. Strand (b): k-sets / sector / empty triangles — NEGATIVE RESULT

I searched this deliberately and found **nothing usable**. Details, so the project does not re-search:

- **k-sets / levels.** The relevant literature is Edelsbrunner–Welzl, *On the number of line
  separations of a finite set in the plane*, JCTA **38** (1985) 15–29
  (<https://pub.ista.ac.at/~edels/Papers/1985-03-LineSeparations.pdf>) and Agarwal–Aronov–Sharir,
  *On levels in arrangements of lines, segments, planes, and triangles*
  (<https://users.cs.duke.edu/~pankaj/publications/papers/plane-level.pdf>;
  <https://tmc.web.engr.illinois.edu/kset.pdf>). These bound the **complexity of the k-level** of an
  arrangement (dual to k-sets of a point set). **No paper was found that uses a k-set/level bound to
  bound the number of triangular faces of an arrangement with multiple points.** The objects are
  different: a triangle is a *face*, not a level vertex.
- **"Sector" arguments.** Query 11 returned only elementary triangle-counting worksheets. The nearest
  thing to a genuine angular argument I hit was **arXiv:1907.08121**
  (<https://arxiv.org/abs/1907.08121>), which proves *"each triangular face subtends a total angle of
  size at least π/2; this gives an upper bound of 4n on the number of triangular faces"* — but I
  opened its abstract and it is about **arrangements of orthogonal circles**, not lines. Not applicable.
- **Empty triangles.** Query 8 returns the point-set literature (Bárány's empty-triangle problem,
  Horton-set constructions, coloured/rainbow variants: e.g. <https://www.renyi.hu/~barany/cikkek/97.pdf>,
  <https://arxiv.org/html/2601.18951v1>). These count triangles spanned by **points**, with no lines
  involved. The one directly on-topic item is the MathOverflow question
  *"n lines in a general position and the number of empty triangles"*
  (<https://mathoverflow.net/questions/105141/...>) — I could only see the search snippet (the page
  returned HTTP 403 when fetched), and the snippet confirms it is the **general-position (simple)**
  Kobon count, i.e. not the multiple-point case.

**Conclusion for (b):** no published k-set, sector, or empty-triangle argument bounds triangle counts
in arrangements with multiple points. If our proof needs such a tool, it must be built, not imported.

---

## 7. Also checked, and why they do not help

- **Savchuk, arXiv:2507.07951** (<https://arxiv.org/abs/2507.07951>, HTML full text retrieved and
  grepped). Table-encoding + SAT + heuristic straightening; solves n = 17, 21, 23, 27 etc. **No
  statement about n = 16, no upper-bound theorem, no treatment of multiple points** (its tables are
  simple arrangements of pseudolines). Not relevant to our gap.
- **Parpalak–Utkin, arXiv:2607.29236** (<https://arxiv.org/abs/2607.29236>, abstract retrieved) —
  exhaustive enumeration/classification of **simple** arrangements for odd n. Simple-only. Its
  machinery is the base that 2611.03096 extends to multiple points.
- **Parpalak–Utkin, arXiv:2604.22035** (<https://arxiv.org/abs/2604.22035>, abstract via search) —
  the `18·2^t+1` triangle-maximal series; constructions, lower bounds.
- **Grünbaum, "How many triangles?"**
  (<https://faculty.washington.edu/moishe/branko/BG223.How.many.triangles.pdf>) — survey of Roberts'
  theorem and minimum counts; **minimum** side, not maximum.
- **Roberts' theorem (Wikipedia)** — simple arrangements have ≥ n−2 triangles. Lower bound, simple only.
- **Roudneff 1988, "Arrangements of lines with a minimum number of triangles are simple"**
  (<https://link.springer.com/article/10.1007/BF02187900>) — minima again.
- **Felsner & Goodman, Handbook ch. 5** (<https://www.csun.edu/~ctoth/Handbook/chap5.pdf>) — general
  pseudoline-arrangement background; no triangle-maximum bound for non-simple affine arrangements
  surfaced in the snippet.

---

## 8. Does any of this close our gap?

**No.** Explicitly:

1. No published theorem gives an upper bound better than `floor(n(n−2)/3)` for non-simple affine
   arrangements, for any n, with or without a bound on the number of triple points. Confirmed by
   direct statement in the newest paper (2611.03096, §1.1 and §5.2).
2. No published bound of the form `a₃ ≤ f(n, t₃)` exists, even for `t₃ = 1` or `2`. The nearest
   structural statements are the identity (C.2) and `u ≤ w + (3/2)t₃`, both of which are
   *rearrangements* of `a₃`, not bounds on it.
3. N(16) is published only as `72 ≤ N(16) ≤ 74`. The 74 is Tamura and is the generic bound; the 72
   is Bader's construction and coincides with Blanc's simple bound.
4. The most promising route the literature offers: prove Parpalak–Utkin Conjecture 5.1 at n = 16,
   i.e. prove `w ≥ 8` (equivalently rule out `w = 2, 5`, i.e. `d ≤ 3t₃ − 5`). Their exhaustive
   verification covers n ≤ 14 only; n = 14 already cost ~700 vCPU-hours, so n = 16 is out of
   computational reach by their method.
5. Negative: Clément–Bader's attempted tightening fails precisely at a triple point (centroid of
   triangle + medians), which is a warning that local charging at multiplicity-3 vertices is not
   sufficient.

---

## 9. Full source list (title · URL · one-line relevance)

1. Parpalak & Utkin, *Non-simple Arrangements of Lines and Pseudolines with Many Triangles*, arXiv:2611.03096 — <https://arxiv.org/abs/2611.03096> — the only paper squarely on non-simple affine arrangements with many triangles; states no intermediate bound exists; gives Conjecture 5.1 and the charge identity (C.2).
2. Same, HTML full text — <https://arxiv.org/html/2611.03096v1> — where §5.2, Thm 3.11, Thm 3.12, Lemma C.1, Cor. C.6 were read.
3. Same, PDF — <https://arxiv.org/pdf/2611.03096> — (search hit; PDF fetch via tool failed, HTML used instead).
4. Clément & Bader, *Tighter Upper Bound for the Number of Kobon Triangles*, draft 2007 — <https://oeis.org/A006066/a006066.pdf> — the only attempted improvement of Tamura; flawed at triple points; gives 74 for n=16.
5. MathWorld, *Kobon Triangle* — <https://mathworld.wolfram.com/KobonTriangle.html> — states `72 ≤ N(16) ≤ 74`, explains the Clément–Bader gap, tabulates Tamura/CB/Bartholdi/Blanc at n=16.
6. Wikipedia, *Kobon triangle problem* — <https://en.wikipedia.org/wiki/Kobon_triangle_problem> — Tamura bound table (74 at k=16), best known 72, Blanc-type even bound.
7. OEIS A006066 — <https://oeis.org/A006066> — `16 >= 72, U = 74`; records the Clément–Bader Lemma 1 counterexample and the n=11 arbitrary-multiplicity result.
8. Felsner & Kriegel, *Triangles in Euclidean Arrangements*, DCG 22 (1999) — <https://page.math.tu-berlin.de/~felsner/Paper/tri.pdf> — Theorem 2(3) affine `p₃ ≤ n(n−2)/3` for arbitrary arrangements, with the proof only sketched ("we refrain from elaborating"); summarises Roudneff's reduced-arrangement method.
9. Same, Springer record — <https://link.springer.com/article/10.1007/PL00009471> — bibliographic confirmation.
10. Roudneff, *The maximum number of triangles in arrangements of pseudolines*, JCTB 66 (1996) — <https://www.sciencedirect.com/science/article/pii/S0095895696900064/pdf> — projective `p₃ ≤ ⌊N(N−1)/3⌋` for arbitrary arrangements, via reduced arrangements and `3p₃ ≤ 2(t₂+3t₃+6t₄)`.
11. Bartholdi, Blanc & Loisel, *On simple arrangements of lines and pseudo-lines in P² and R² with the maximum number of triangles* — <https://algebra.dmi.unibas.ch/blanc/articles/simplearrangements.pdf> — the BBL simple-arrangement doubling that Parpalak–Utkin adapt to the non-simple even case.
12. Savchuk, *Constructing Optimal Kobon Triangle Arrangements…*, arXiv:2507.07951 — <https://arxiv.org/abs/2507.07951> — SAT/table method; no n=16 claim, no non-simple bound.
13. Parpalak & Utkin, *Enumeration and Classification of Triangle-Maximal Pseudoline Arrangements*, arXiv:2607.29236 — <https://arxiv.org/abs/2607.29236> — simple, odd-n exhaustive enumeration; background only.
14. Parpalak & Utkin, *The 18·2^t+1 Triangle-Maximal Series of Straight Lines*, arXiv:2604.22035 — <https://arxiv.org/abs/2604.22035> — construction series.
15. Edelsbrunner & Welzl, *On the Number of Line Separations of a Finite Set in the Plane*, JCTA 38 (1985) — <https://pub.ista.ac.at/~edels/Papers/1985-03-LineSeparations.pdf> — k-set/level background; no triangle-count transfer found.
16. Agarwal, Aronov, Sharir, *On Levels in Arrangements of Lines, Segments, Planes, and Triangles* — <https://users.cs.duke.edu/~pankaj/publications/papers/plane-level.pdf> — level complexity; not triangle counts.
17. MathOverflow 105141, *n lines in a general position and the number of empty triangles* — <https://mathoverflow.net/questions/105141/n-lines-in-a-general-position-and-the-number-of-empty-triangles> — snippet only (403 on fetch); general-position (simple) setting.
18. arXiv:1907.08121 — <https://arxiv.org/abs/1907.08121> — the "triangular face subtends angle ≥ π/2 ⇒ 4n" argument; but for **orthogonal circles**, not lines. Rejected.
19. Grünbaum, *How many triangles?* — <https://faculty.washington.edu/moishe/branko/BG223.How.many.triangles.pdf> — minima / Roberts' theorem survey.
20. Roudneff, *Arrangements of lines with a minimum number of triangles are simple*, DCG (1988) — <https://link.springer.com/article/10.1007/BF02187900> — minima, not maxima.
21. Wikipedia, *Roberts's triangle theorem* — <https://en.wikipedia.org/wiki/Roberts%27s_triangle_theorem> — simple arrangements have ≥ n−2 triangles.
