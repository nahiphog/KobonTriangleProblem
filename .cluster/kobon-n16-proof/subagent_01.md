# The sharing lemma at two triple points: `sh <= 4`

**Subagent 01 - Kobon n = 16 upper-bound workstream**
Status: the main lemma is **proved**, subject to the hypotheses listed in §1.2.
The proof also yields the `t3 = 1` lemma (`sh <= 2`, with equality only on the two
opposite rays of one line) which `FINAL_REPORT.md` §7 left open, and it explains
the whole local census of `FINAL_REPORT.md` §"Local census". Lemma 2, the point
where the brief's rule is corrected, is checked independently on the exact `r = 6`
core in §8.1.

Everything labelled **[PROVED]** is a complete argument from the stated hypotheses.
**[SKETCH]** marks a step whose idea is clear but whose detail is not carried out.
**[EMPIRICAL]** marks computer evidence. §9 lists the gaps explicitly.

---

## 0. Result

> **Theorem A.** Let `A` be an arrangement of `n >= 3` lines with exactly two
> triple points `P`, `Q` (each of multiplicity exactly 3) and with every other
> intersection point of multiplicity 2. Let `sh(A)` be the number of bounded
> segments of `A` that are sides of two distinct triangular faces. Then
>
> **`sh(A) <= 4`.**
>
> Moreover `sh = c(P) + c(Q) - eps` where `c(X)` is the number of shared segments
> incident with `X` and `eps = 1` iff the segment `[P,Q]` is shared, and
>
> `c(P) <= 2` in case B, `c(P) <= 3` in case A, with `c(P) = 3` only in the rigid
> configuration of Lemma 8, in which `eps = 1`; and `c(P) = 3 = c(Q)` is
> impossible.

> **Corollary B (`t3 = 1`).** If `P` is the unique triple point and all other
> vertices are double, then at `P` at most four sectors are triangular, `c(P) <= 2`,
> and `c(P) = 2` only when the two shared segments lie on the two opposite rays of
> a single line through `P`. (This is the "local confinement lemma" of
> `FINAL_REPORT.md`, now proved.)

> **Corollary C (conditional).** With Theorem A and the endpoint lemma of
> `FINAL_REPORT.md` §7 (which is *not* proved here, see §9), a 16-line arrangement
> with `t3 = 2` satisfies `T <= 72`, hence `N(16) <= 72` once `t3 = 1` and `t3 >= 3`
> are settled.

The proof is purely combinatorial-local: it never uses the absence of parallel
lines, never counts segments, and never uses the value of `n` except `n >= 3`.
The count `S = 224 - 3 t3` enters only in Corollary C.

---

## 1. Setting and definitions

### 1.1 Segments, faces, sharing

Let `A` be an arrangement of `n` lines. The **vertices** are the intersection points
of pairs of lines; the **multiplicity** `m(v)` is the number of lines through `v`.

A **segment** of `A` is the closure of a connected component of
`L \ (vertices)` for a line `L in A`; it is **bounded** if both ends are vertices.
Write `Seg(A)` for the set of bounded segments.

A **triangular face** (a "triangle") is a bounded face of `A` whose boundary has
three edges. For a segment `s` let

> `nu(s)` = number of triangular faces having `s` as a side.

**Lemma 0 (multiplicity bound). [PROVED]** `nu(s) <= 2` for every segment `s`.

*Proof.* A face that has `s` as an edge lies locally on one side of the line
containing `s`. Two distinct faces having `s` as an edge therefore lie on opposite
sides; there are only two sides. ∎

Define

> `sh(A) = #{ s in Seg(A) : nu(s) >= 2 }`, `used(A) = #{s : nu(s) >= 1}`,
> `T(A)` = number of triangular faces.

Then `3T = used + sh` exactly (each triangle has 3 sides, and `nu(s) - 1` is the
excess contribution of `s`; by Lemma 0 each `s` with `nu >= 2` contributes exactly
1). This is the bookkeeping used in `FINAL_REPORT.md`.

### 1.2 Hypotheses of Theorem A

(H1) Exactly two points of multiplicity `>= 3`, namely `P` and `Q`, and
`m(P) = m(Q) = 3`.
(H2) Every other vertex has multiplicity 2.
Nothing else. No genericity of directions, no condition on `n` beyond `n >= 3`,
no condition on parallels.

Since `P != Q`, the line `PQ` is well defined. Exactly one of:

* **Case A** - `PQ` is a line of `A` (the two triple points share a line);
* **Case B** - `PQ` is not a line of `A` (they share no line).

`P` and `Q` cannot share two lines, since two distinct lines meet in one point.

### 1.3 Sector data at a triple point

Fix a triple point `P` with lines `A1, A2, A3`. The six **rays** at `P` are the
six half-lines of `A1, A2, A3` from `P`; they cut a small disc around `P` into six
open **sectors** `S0, ..., S5`, cyclically ordered, sector `Si` lying between rays
`rho_{i}` and `rho_{i+1}` (indices mod 6). The **nearest vertex** of a ray `rho` is
the vertex of `A` on `rho` closest to `P`; it exists unless every line crossing the
supporting line `L(rho)` crosses it on the opposite ray.

A **sector is occupied** if it is a triangular face of `A`. Write

> `r(P)` = number of occupied sectors,
> `gam(P)` = number of maximal cyclic runs of occupied sectors,
> `c(P)` = number of shared segments `s` with `P` an endpoint of `s` and `nu(s) = 2`.

A ray `rho` at `P` is a **break ray** if its nearest vertex has multiplicity
`>= 3`. By (H2) a break ray at `P` has nearest vertex `Q`.

---

## 2. Part I - the local lemmas

### Lemma 1 (sector triangles end at nearest vertices). [PROVED]

Let `P` be a multiple point and `S` a sector at `P` bounded by rays `rho`, `rho'`.
If `S` is occupied then `rho` and `rho'` have nearest vertices `v(rho)`, `v(rho')`,
and the triangle occupying `S` has sides

> `[P, v(rho)]` on `L(rho)`, `[P, v(rho')]` on `L(rho')`, and `[v(rho), v(rho')]`
> on a single line `D(S)` not through `P` (`D(S)` is the **closing line** of `S`).

*Proof.* Faces are components of the complement of the union of the lines, hence
open cells; no line meets the relative interior of a face edge, so every edge is
contained in a segment. Let `C` be the face equal to `S`. Points of `S` near `P`
belong to `C`. The part of `bd C` on `L(rho)` is a maximal sub-segment of the ray
`rho` containing no vertex; since `C` is a face adjacent to `P`, that part starts
at `P` and therefore ends at the nearest vertex `v(rho)` of `rho`. Hence `v(rho)`
exists. If `C` is a triangle, its boundary consists of the two pieces
`[P,v(rho)]`, `[P,v(rho')]` and one more edge, which must join `v(rho)` to
`v(rho')` and lies on one line `D(S)`. Since `v(rho), v(rho') != P` and both are on
lines through `P`, `D(S)` does not pass through `P`. ∎

Note that Lemma 1 also shows: if a ray has no nearest vertex then both sectors at
it are unbounded and hence unoccupied. So parallels cause no difficulty.

### Lemma 2 (sharing <=> both adjacent sectors occupied). [PROVED]

Let `P` be a triple point and `rho` a ray at `P` with nearest vertex `v`.
Then

> `nu([P,v]) = #{ sectors at P adjacent to rho that are occupied }`,

and consequently

> `c(P) = #{ rays rho at P : both sectors adjacent to rho are occupied }`
> `     = r(P) - gam(P)`   if `r(P) < 6`,  and `c(P) = 6` if `r(P) = 6`.

*Proof.* A triangle having `[P,v]` as a side has `P` as a vertex, and its interior
angle at `P` is a sector at `P`; that sector must be adjacent to `rho` (the
triangle's interior near `P` lies on one side of `L(rho)`). Conversely, if a
sector adjacent to `rho` is occupied, Lemma 1 shows its side on `rho` is exactly
`[P,v]`. Different triangles occupy different sectors (they would overlap near
`P`). This gives the displayed identity. The count of rays with both neighbours
occupied in a cyclic word of length 6 is `r - gam` when the word is neither empty
nor full, and `6` in the full case. ∎

Lemma 2 is the precise form of the heuristic "a shared segment at `P` is a
by-product of two triangular sectors meeting along a ray". **It is the opposite of
the rule stated in the brief** ("a shared segment on a ray needs both adjacent
sectors *free*"). The brief's rule is false, and it is exactly the error that
produced the withdrawn step "`r = 6 => sh = 0`" of `FINAL_REPORT.md`; the correct
statement (Lemma 2) gives `r = 6 => c = 6`.

### Lemma 3 (closure propagation; break rays). [PROVED]

Let `S`, `S'` be two occupied sectors at `P` adjacent to a common ray `rho`, with
closing lines `D`, `D'`. If `D != D'` then the nearest vertex `v(rho)` of `rho` is
a multiple point, i.e. `rho` is a break ray. If `D = D'` there is no such
conclusion and `v(rho) = D ∩ L(rho)` is a double point.

*Proof.* By Lemma 1 both third sides end at `v(rho)`: one is `[v(rho), v(rho_1)]`
on `D`, the other `[v(rho), v(rho_2)]` on `D'`. So the three lines `L(rho)`, `D`,
`D'` pass through `v(rho)`; if `D != D'` they are distinct, so `m(v(rho)) >= 3`. ∎

**Corollary 3.1.** Under (H1),(H2): a break ray at `P` has `Q` as its nearest
vertex, hence lies on a line through both `P` and `Q`. Therefore

* in case B there are **no** break rays at `P` (no line of `A` contains both);
* in case A the only possible break ray at `P` is the ray of `PQ` pointing to `Q`,
  and it is a break ray iff `Q` is the nearest vertex on it, i.e. iff `P` and `Q`
  are consecutive vertices of the line `PQ`.

In particular there is at most **one** break ray at each of `P`, `Q`.

### Lemma 4 (pieces: distinct lines). [PROVED]

Let `S_1, ..., S_k` be consecutive occupied sectors at `P` all with the same
closing line `D`. Then their `k+1` bounding rays lie on pairwise distinct lines,
hence `k + 1 <= 3`, i.e. `k <= 2`.

*Proof.* `D` passes through the nearest vertex of each of those rays (Lemma 1).
If two of the rays were the two opposite rays of one line `L`, then `D` would
contain the two distinct points `D ∩ rho` and `D ∩ rho'` of `L`, forcing `D = L`,
contrary to Lemma 1. ∎

---

## 3. Part II - the run-length lemma

### Lemma 5 (run length versus breaks). [PROVED]

Let `R` be a maximal cyclic run of occupied sectors at a triple point `P`, of length
`ell(R)`, and let `b(R)` be the number of break rays of `R` (for a linear run: the
break rays other than its two end rays). Then

> `ell(R) <= 2 (b(R) + 1)`.

*Proof.* Cut `R` at its break rays. By Lemma 3 the closing line is constant on each
resulting piece (a change of closing line between two consecutive occupied sectors
would make the intermediate ray a break ray).

*Linear run.* If `b(R) = b`, the `b` interior break rays cut the run into `b+1`
linear pieces. A piece with `k` sectors has `k+1` bounding rays, and its closing
line passes through the nearest vertex of each of them; by Lemma 4 those rays lie
on pairwise distinct lines, so `k+1 <= 3` and `k <= 2`. Summing, `ell(R) <= 2(b+1)`.

*Cyclic run* (all six sectors occupied, `ell = 6`). If `b = 0` the closer is constant
on the whole cycle, and Lemma 4 applied to the six bounding rays (which lie on only
three lines, so some line contributes an opposite pair) is violated. If `b = 1`,
cutting at the single break ray gives one linear piece of six sectors with a
constant closer, and Lemma 4 is violated in the same way. Hence a cyclic run cannot
occur at all, and the bound `ell <= 2(b+1)` is never needed in the cyclic case. ∎

**Corollary 5.1 (case B).** No break rays at `P` (Corollary 3.1), so every run has
`ell <= 2`. The `gam(P)` maximal runs are separated by at least one free sector, so
`gam(P) <= 6 - r(P)`; and each run has length `<= 2`, so `r(P) <= 2 gam(P)`. Hence
`r(P) <= 2(6 - r(P))`, i.e. `r(P) <= 4`, and `c(P) = r(P) - gam(P) <= r(P)/2 <= 2`.
Same at `Q`. **[PROVED]**

**Corollary 5.2 (case A).** `b(R) <= 1` (Corollary 3.1), so `ell <= 4`. If `r(P) = 5`
the five occupied sectors form a single run of length 5 (only one free sector
remains, so `gam = 1`), contradicting `ell <= 4`; if `r(P) = 6` the run is cyclic,
which Lemma 5 excludes. Hence `r(P) <= 4` and `c(P) = r(P) - gam(P) <= 3`.
Moreover `c(P) = 3` forces `r(P) = 4`, `gam(P) = 1`, `ell = 4`, i.e. a *single* run
of four sectors with its middle ray a break ray. **[PROVED]**

**Corollary 5.3 (`t3 = 1`).** If `P` is the only triple point there are no break
rays at all, so Corollary 5.1 applies verbatim: `r(P) <= 4` and `c(P) <= 2`.
If `c(P) = 2` then `r(P) = 4`, `gam(P) = 2`, and the two runs have 2 sectors each;
the runs are `{0,1}` and `{3,4}` in a suitable cyclic numbering, whose interior
rays are `rho_1` and `rho_4 = rho_{1+3}`, i.e. **the two opposite rays of one
line**. Hence `sh <= 2` and equality only on one line. **[PROVED]**
(This proves the "local confinement lemma" of `FINAL_REPORT.md` and explains the
census 2935 samples, `sh in {0,1,2}`, `sh = 2` only on one line. It also proves
the audit's remark that `r = 6` is unattainable at an isolated triple point.)

---

## 4. Part III - case B

### Theorem B. [PROVED]

In case B, `c(P) <= 2` and `c(Q) <= 2`.

*Proof.* Corollary 5.1 at each point. ∎

### Lemma 6 (no segment joins the two triple points). [PROVED]

In case B no shared segment has both `P` and `Q` as endpoints, so
`sh = c(P) + c(Q)`.

*Proof.* A segment with both endpoints `P, Q` lies on the line `PQ`, which by case
B is not a line of `A`. ∎

### Corollary 6.1.

In case B, `sh = c(P) + c(Q) <= 4`. **[PROVED]**

---

## 5. Part IV - case A

In case A the line `L = PQ` belongs to `A`; let `A`, `B` be the other two lines
through `P` and `C`, `E` the other two lines through `Q`.

### Lemma 7 (counting identity). [PROVED]

`sh = c(P) + c(Q) - eps`, where `eps = 1` if the segment `[P,Q]` is shared and
`eps = 0` otherwise. Every shared segment has at least one endpoint at `P` or `Q`.

*Proof.* Let `s = [u,v]` be a bounded segment with `nu(s) = 2`, on line `L0`, and
let `tau, tau'` be the two triangles. Both have vertices `u` and `v`; `tau` uses
`L0` and one further line through `u` and one through `v`. If `m(u) = 2` then the
only line through `u` other than `L0` is common to both triangles, and then the
same holds at `v`, so `tau = tau'` - absurd. Hence `m(u) >= 3` or `m(v) >= 3`.
By (H1) the multiple points are exactly `P`, `Q`, so `u` or `v` is `P` or `Q`.
A segment with both endpoints among `{P,Q}` is `[P,Q]`, on the line `PQ`; there is
at most one such segment. Counting incidences `(s, X)` with `X in {P,Q} ∩ ends(s)`
gives the identity. ∎

### Lemma 8 (rigidity of `c = 3`). [PROVED]

Assume case A and `c(P) = 3`. Then, in the cyclic order of the rays at `P`
`L+ , A , B , L- , A- , B-` (where `L+` is the ray of `L` towards `Q`):

1. `r(P) = 4` and the occupied sectors are
   `(A-,B-) , (B-,L+) , (L+,A) , (A,B)` - one run of length 4; the free sectors
   are `(B,L-)` and `(L-,A-)`;
2. `Q` is the nearest vertex of `L+`; in particular `[P,Q]` is a segment and
   `eps = 1`;
3. writing `v(rho)` for nearest vertices,
   `v(A-) = A ∩ C`, `v(B-) = B ∩ C`, `v(A) = A ∩ E`, `v(B) = B ∩ E`,
   and the closing lines are `D = C` for the pair `(A-,B-) , (B-,L+)` and `D = E`
   for the pair `(L+,A) , (A,B)`.

*Proof.* (1) By Corollary 5.2, `c(P) = r - gam = 3` forces `r = 4`, `gam = 1` and
a single run of `ell = 4` sectors. By Lemma 5 with `ell = 4` we need `b(R) = 1`, and
the two pieces must have 2 sectors each (`L1 + L2 = 4`, `Lj <= 2`), so the break
ray is the middle ray of the run. By Corollary 3.1 that ray is the ray `L+` of
`PQ` towards `Q`, and the run consists of the two sectors on each side of `L+`,
namely `(B-,L+), (L+,A)` plus one more on each side, i.e. `(A-,B-)` and `(A,B)`.
(2) Because `L+` is a break ray, its nearest vertex has multiplicity `>= 3` and is
therefore `Q`; two consecutive points of the line `L` being vertices, `[P,Q]` is a
segment. It is shared because both sectors adjacent to `L+` (`(B-,L+)` and
`(L+,A)`) are occupied (Lemma 2), so `eps = 1`.
(3) The four closing lines: the piece `(A-,B-), (B-,L+)` has a common closing line
`D` through `v(A-), v(B-), v(L+) = Q`, and the piece `(L+,A), (A,B)` has a common
closing line `D'` through `Q, v(A), v(B)`. Since `L+` is a break ray, `D != D'`.
Both `D`, `D'` pass through `Q` and neither is `L` (Lemma 1: a closing line does
not pass through `P`, whereas `L` does), so `{D, D'} = {C, E}`. With `D = C` we get
`v(A-) = A ∩ C`, `v(B-) = B ∩ C`; with `D' = E` we get `v(A) = A ∩ E`,
`v(B) = B ∩ E`. ∎

### Lemma 9 (`c(P) = c(Q) = 3` is impossible). [PROVED]

Under (H1),(H2) in case A, `c(P) = 3` and `c(Q) = 3` cannot both hold.

*Proof.* Assume both. Apply Lemma 8 at `Q`: `r(Q) = 4`, one run of four sectors,
its middle ray is the ray `mu` of `L` towards `P`, and the two pieces of the run are
closed by the two lines through `P` other than `L`, i.e. by `A` and `B`
(Lemma 8(3) with `P` and `Q` interchanged: the closing lines of the two pieces are
the two lines through the *other* triple point).

Coordinates: `L` is the `x`-axis, `P = (0,0)`, `Q = (d,0)`, `d > 0`; `mu` points in
the direction `-x`. By Lemma 8(1) the rays `A+`, `B+` at `P` are the two rays of
`A`, `B` adjacent to `L+`, and they lie in one open half plane bounded by `L`;
reflect in the `x`-axis if necessary so that this is the half plane `{y > 0}`. Then
by Lemma 8(3)

> `v(A) = A n E` and `v(B) = B n E` lie on `A+`, `B+`, hence have `y > 0`;
> `v(A-) = A n C` and `v(B-) = B n C` lie on `A-`, `B-`, hence have `y < 0`.

Let `E-` be the ray of `E` from `Q` with `y > 0` and `C-` the ray of `C` from `Q`
with `y < 0`; let `E+`, `C+` be the opposite rays. Both `v(A)` and `v(B)` are points
of `E` with `y > 0`, so **both lie on `E-`**; in particular the nearest vertex
`v(E-)` is whichever of `v(A)`, `v(B)` is nearer to `Q`. Similarly `v(A-)`, `v(B-)`
both lie on `C-`.

At `Q` the six rays split by the line `L`: `mu` and its opposite `mu'` lie on `L`,
the rays `E-`, `C+` lie strictly above, `C-`, `E+` strictly below. Hence in the
cyclic order the two rays immediately on one side of `mu` are `E-` and `C+` (in
some order) and on the other side `C-` and `E+` (in some order). By Lemma 8(1)
applied at `Q` the run of four occupied sectors has `mu` as middle ray, so its
pieces are `{rho'_0, rho'_1, mu}` and `{mu, rho'_3, rho'_4}` with
`{rho'_0, rho'_1} = {E-, C+}` and `{rho'_3, rho'_4} = {C-, E+}`.

The first piece is closed by a single line `D1`. Its second sector has rays `rho'_1`
and `mu`, so its third side is `[v(rho'_1), v(mu)]` on `D1`; since `mu` is a break
ray at `Q`, `v(mu)` is a multiple point other than `Q`, hence `v(mu) = P`
(Corollary 3.1 / Lemma 8(2)). Therefore `D1` passes through `P`. Moreover
`D1 != L`, because `L` passes through `Q` and a closing line of a sector at `Q`
does not (Lemma 1). So `D1 in {A, B}`. The sector bounded by the two rays `E-` and
`C+` - a sector of the first piece - is occupied, so its third side is the segment
`[v(E-), v(C+)]` on `D1` (Lemma 1).

* If `D1 = A`: `v(E-) = E n A = v(A)` and `v(C+) = C n A = v(A-)`. The third side
  is `[v(A), v(A-)]`, a segment of the line `A` joining the nearest vertices of the
  two *opposite* rays `A+`, `A-`; it therefore contains `P` in its relative
  interior. But an edge of a face cannot contain a vertex in its relative interior.
  Contradiction.
* If `D1 = B`: identically `v(E-) = v(B)`, `v(C+) = v(B-)`, third side
  `[v(B), v(B-)]` contains `P`. Contradiction.

Hence `c(Q) != 3`. ∎

Two remarks. (i) The proof is deliberately order-free: the ambiguity of the cyclic
order of `E-` and `C+` at `Q` (which depends on whether `v(A), v(B)` lie to the
left or to the right of `Q`) is irrelevant, because only the *set* of rays of each
piece enters. (ii) A shorter route to the same contradiction is available in case
`D1 = A`: `v(C+) = A n C = v(A-)` must lie on the ray `A-`, but the ray of `C` from
`Q` that contains `A n C` is `C-`, not `C+`. The version above avoids any appeal to
such positional intuition.

### Theorem A, case A. [PROVED]

Assume case A. By Corollary 5.2, `c(P), c(Q) <= 3`. If `c(P) = 3` then `eps = 1`
(Lemma 8(2)) and `c(Q) <= 2` (Lemma 9), so
`sh = 3 + c(Q) - 1 <= 4`. If `c(P) <= 2` and `c(Q) <= 2`, then
`sh = c(P) + c(Q) - eps <= 4`. If `c(Q) = 3` and `c(P) <= 2`, symmetrically
`sh <= 2 + 3 - 1 = 4`. In every case `sh <= 4`. ∎

### Proof of Theorem A

Combine Theorem B / Corollary 6.1 (case B) and the case A argument. ∎

---

## 6. The sharp form, and what it does and does not give

From Lemma 2 and Corollary 5.1-5.2:

| | case B | case A |
|---|---|---|
| `r(P)` | `<= 4` | `<= 4` |
| run lengths | `<= 2` | `<= 4`, and `4` only with the break ray in the middle |
| `c(P)` | `<= 2`, and `= 2` forces `(r,gam) = (4,2)` with runs `(2,2)` | `<= 3`, and `= 3` only in Lemma 8's rigid configuration |
| `sh` | `<= 4` | `<= 4` |

So the brief's sharper target, *"at high triangle count one point has
`(r,c) = (4,2)` and the other `c = 0`"*, is **partly** reduced:

* `c(P) >= 2` with `c(P) = r(P) - gam(P)` and `r(P) <= 4` forces `r(P) >= 3`; in
  case B it forces `r(P) = 4` exactly. So "a point with two shared segments has
  four triangular sectors" is **[PROVED]** in case B and nearly so in case A
  (`r = 3` possible only in the special run-of-3 configuration). **[PROVED]**
* The *concentration* half - that the sharing sits at one point and the other point
  has `c = 0` when `T` is large - is **not proved**. Theorem A only gives
  `c(P) + c(Q) - eps <= 4`; it does not exclude `(2,2)`. And `(2,2)` does occur:
  see §8, where `sh = 4` arises in both cases, predominantly with split `2 + 2`
  (`eps = 0`) and `r(P) = r(Q) = 4`; case A also produces `3 + 2 - 1` with
  `eps = 1` (`c = 3` at one point). **[EMPIRICAL / OPEN]**

A note on the incidence census of `FINAL_REPORT.md`: it recorded "the `sh = 4`
cases all have the split `2 + 2`, both points `r = 4`, and the two triple points
share no line". The generator `incidence_census.py` builds `P1` from lines
`(0,1)` + a new line and `P2` from lines `(2,3)` + a new line, so its triples are
`{0,1,10}` and `{2,3,11}` - **case A is never generated**. The clause "share no
line" is therefore an artifact of the generator, not a theorem. My case A
generator produces `sh = 4` with a shared line; in the recorded 3000-sample run all
such samples had `eps = 0`, but the `3 + 2 - 1` shape (also `sh = 4`, `eps = 1`) was
found in a later re-run (1 in 400 case A samples), so `sh = 4` in case A occurs in
both shapes.

---

## 7. Consequences for `N(16)`

These are stated for completeness; the endpoint lemma they use is discussed in
§9.2 and is **not** proved in this note.

For 16 lines, no parallels, `t3 = 2`: `S = 224 - 3*2 = 218` bounded segments, so

> `m := 218 + sh - 3T`, i.e. `m = sh - 1` for `T = 73`, `m = sh - 4` for `T = 74`.

With Theorem A: `T = 73 => m <= 3`; `T = 74 => m <= 0`.

Now let `q` be the number of *imperfect* lines (lines with at least one missing
segment). Lines avoiding both `P` and `Q`: `16 - 6 = 10` in case B, `16 - 5 = 11`
in case A; so at least `10 - q` lines avoid `P, Q` and are perfect. A perfect line
avoiding `P` and `Q` has all vertices double, so the endpoint lemma of
`FINAL_REPORT.md` §7 applies *verbatim* (its proof only needs that the far vertex
of the shared segment is a double point) and gives at least one single endpoint
per such line; distinct perfect lines give distinct vertices, and each single
endpoint is an endpoint of a missing segment. Hence `m >= 10 - q >= 10 - m`, i.e.
`m >= 5`. Contradiction with `m <= 3` (resp. `m <= 0`). So

> **`T <= 72` for `t3 = 2`**, conditional on the endpoint lemma. `[PROVED modulo §9.2]`

Together with Corollary B (`t3 = 1`, `sh <= 2`, which repairs `FINAL_REPORT.md` §7's
`t3 = 1` counting to `m = 2 + sh <= 4 < 5`) this leaves only `t3 >= 3` open.

---

## 8. Numerical validation

Two scripts were written and run (**not** proofs; they test the lemmas' predictions
and look for counterexamples).

`research/kobon16/sharing_bound_test.py` - implements Lemma 2's `c(P)` from sector
occupancy, the cyclic-run decomposition, the shared-segment count by exact double
counting of triangle sides, and checks the identities. 3000 samples per case
(6000 point instances), all random line coefficients in float:

```
samples per case: 3000
case/eps counts: {('A',0): 2968, ('A',1): 32, ('B',0): 3000}
sh distribution:  A: 0:315  1:968  2:1210  3:445  4:62
                  B: 0:215  1:837  2:1179  3:651  4:118
violations: 0        (checked: c(P)=#shared at P; c=r-gam; sh=cP+cQ-eps;
                      sh<=4; r<=4; caseB c<=2; caseA c<=3; no (3,3) in A;
                      c=3 in A implies eps=1; no shared segment with both
                      endpoints outside {P,Q}; run lengths 2 in B, 4 in A)
```

`research/kobon16/sharing_structure_probe.py` - same, printing the joint
`(r, gam, run lengths, c)` distribution:

```
case A (6000 point instances)          case B (6000 point instances)
(3,2,(2,1),1) 2678                     (3,2,(2,1),1) 2727
(2,2,(1,1),0) 1437                     (2,2,(1,1),0) 1219
(4,2,(2,2),2)  968                     (4,2,(2,2),2) 1218
(2,1,(2,),1)   391                     (2,1,(2,),1)   395
(1,1,(1,),0)   249                     (3,3,(1,1,1),0) 236
(3,3,(1,1,1),0) 237                    (1,1,(1,),0)   197
(4,2,(3,1),2)   15                     (0,0,(),0)       8
(0,0,(),0)      12
(4,1,(4,),3)     7     <-- the rigid case, c = 3
(3,1,(3,),2)     6
anomalies: 0                           anomalies: 0
```

```
t3 = 1, 4000 samples: (3,2,(2,1),1) 1869 | (2,2,(1,1),0) 835 | (4,2,(2,2),2) 769
                      (2,1,(2,),1) 266 | (3,3,(1,1,1),0) 139 | (1,1,(1,),0) 119
                      (0,0,(),0) 3        anomalies: 0
```

Reading of the data:

* `c = 3` occurs (7 times in case A) and **always** with `(r, gam) = (4,1)` and a
  single run of four sectors, and always with `eps = 1` - Lemma 8 confirmed.
* `(3,3)` never occurs; `sh` never exceeds 4. `sh = 4` is realised as `2 + 2` with
  `eps = 0` (both cases) and as `3 + 2 - 1` with `eps = 1` (case A); in all
  observed `sh = 4` instances both points had `r = 4`.
* Case B never shows a run longer than 2 and never `c > 2`; case A shows runs of
  3 and 4 exactly as Lemma 5 predicts, and never longer.
* `t3 = 1`: `r <= 4`, `c <= 2`, `c = 2` only in the `(4,2,(2,2))` shape, and in all
  769 instances the two shared rays were the opposite rays of one line (the probe
  tests this explicitly; 0 anomalies) - Corollary 5.3 confirmed.

Honest limits of this evidence: random float coordinates only; the check for
"opposite rays of one line" used a 1e-7 tolerance; quadruple points were rejected
by construction; no parallel lines were sampled (the argument does not need them,
§2, Lemma 1).

### 8.1 Independent check of Lemma 2 on the `r = 6` core

The corrected rule of Lemma 2 has a decisive test in the exact `r = 6` core of
`FINAL_REPORT.md` (`r6_exact_best8.json`: 16 lines, seven triple points, `T = 62`,
`S = 199`, `used = 175`, `sh = 11`, and `3T = used + sh` checked exactly). At
`P = (1/3, 1/6)`, the common point of lines 6, 7, 8, all six sectors are occupied,
with sector triangles

> `(0,6,8)`, `(1,6,7)`, `(2,7,8)`, `(3,6,8)`, `(4,6,7)`, `(5,7,8)`,

exactly the list recorded in `brief.md`. Direct exact enumeration
(`research/kobon16/check_r6_sharing.py`) gives **six shared segments at `P`**, one
on each ray, each used by the two sector triangles adjacent to that ray:

| line | far vertex of `[P,v]` | adjacent sector triangles |
|---|---|---|
| 6 | `(1/3, -1)` | `(0,6,8)`, `(1,6,7)` |
| 7 | `(1, -1/2)` | `(1,6,7)`, `(2,7,8)` |
| 8 | `(1, 1/2)` | `(2,7,8)`, `(3,6,8)` |
| 6 | `(1/3, 1)` | `(3,6,8)`, `(4,6,7)` |
| 7 | `(-1/2, 1)` | `(4,6,7)`, `(5,7,8)` |
| 8 | `(-2, -1)` | `(5,7,8)`, `(0,6,8)` |

This is exactly `c(P) = 6 = r(P)`, as Lemma 2 predicts, and it is the decisive
counterexample to the rule "`r = 6` forces `sh = 0`" used in `FINAL_REPORT.md` §7
(and to the "free pair" rule of the brief). The same rebuild contains a point with
`r = 5` (lines 1, 2, 7) and exactly 4 shared segments, matching `c = r - gam =
5 - 1`; this is the `r = 5` case that cannot occur under (H1),(H2) but is allowed
here because the core has other triple points. The core has `t3 = 7` and parallel
pairs, so it lies outside (H1),(H2): it validates Lemma 2, not the bound of
Theorem A. The same configuration was reached independently by the mainline audit
(`brief.md`, `subagent_02.md` row 4) and by `subagent_04.md`.

### 8.2 Second proof and second census

`subagent_04.md` §2.3 gives an independent proof of `sh <= 4` by a different route:
it counts the `free lines` that close pairs of adjacent sectors (each such line
crosses three consecutive rays) instead of runs of occupied sectors. The two
arguments share the two basic lemmas (our Lemmas 2 and 7) but organise the counting
differently; both reach the same bound. The exact census recorded there (4200
samples, max `sh = 4`, no `(3,3)`, `c = 3` only together with a shared `[P,Q]`)
agrees with §8 and with the extremal structures found there.

---

## 9. Gaps, hypotheses and what remains open

### 9.1 What is genuinely proved

* Lemmas 0-5, Corollaries 3.1, 5.1-5.3: local structure of a triple point under
  hypothesis (H2) - no counting, no genericity of directions.
* Theorem A / Corollary 6.1: `sh <= 4` under (H1),(H2).
* Corollary B: `t3 = 1 => r <= 4, c <= 2, c = 2` only on the opposite rays of one
  line. (This is the lemma `FINAL_REPORT.md` §7 lists as "the one remaining
  hypothesis" for `t3 = 1`.)

### 9.2 Gaps and hypotheses

1. **(H1)/(H2) are assumed, not derived.** The argument uses them essentially:
   Lemma 3 identifies the break vertex with `Q`, and Lemma 7 uses that every
   multiple point is `P` or `Q`. If a *quadruple* point is allowed, Corollary 3.1
   fails: a break ray's nearest vertex need no longer be `Q`, and a triple point
   may have several break rays (one on each line that also passes through another
   multiple point), so the bounds of Corollaries 5.1-5.2 and Theorem A no longer
   follow. A quadruple point also changes the segment count (`S = 224 - 3t3 - ...`
   is no longer valid), which weakens the counting of §7 rather than strengthening
   it. Nothing in this note covers that case.
2. **The endpoint lemma is used, not proved.** §7 invokes `FINAL_REPORT.md` §7's
   "a perfect line avoiding the triple points has a single endpoint, and each
   single endpoint is an endpoint of a missing segment". The audit
   (`subagent_02.md`, rows 3-4) rightly rejects the versions stated there: the sign
   label on a used segment is undefined when the segment is shared, and "single
   endpoint => adjacent segment missing" is false as written. In the `t3 = 2`
   setting both objections *are* repairable and the repairs are short: a line
   avoiding `P` and `Q` carries no shared segment at all (Lemma 7: both endpoints
   of any of its segments are double points, and a shared segment needs a multiple
   endpoint), so the `+/-` side label of every used segment of such a line is
   well defined (it is the unique triangle using it), and the endpoint argument is
   the one written in `FINAL_REPORT.md` §7. What is still missing is (a) the
   alternation/parity step producing a *single* endpoint on a perfect line, and
   (b) the injectivity of single endpoints into missing segments. Both are
   plausible and both are stated without proof in `FINAL_REPORT.md`. Until they
   are written down, Corollary C is conditional. **This is the load-bearing gap.**
3. **`t3 >= 3` is untouched.** Theorem A is a two-triple-point statement. The
   framework extends: at a triple point `P` with `t` other triple points, the
   number of break rays is at most the number of lines through `P` that also pass
   through another multiple point, so `b(P) <= 3`, giving `ell <= 8` and a much
   weaker bound. Nothing here bounds `sh` for `t3 >= 3`, where the census even
   shows `sh = 14` at `t3 = 6` (`FINAL_REPORT.md`), i.e. any `sh <= 2 t3` type
   statement fails there.
4. **The sharper structural target is not proved.** That at high `T` one point has
   `(r,c) = (4,2)` and the other `c = 0` is not a consequence of Theorem A. What is
   proved is the local half: `c = 2` forces `(r,gam) = (4,2)` (case B) or
   `(4,2)/(3,1)` (case A). The concentration statement would need an argument that
   `(2,2)` configurations have low `T` - the searches suggest exactly that
   (`two_tp_from72.py`: max `T = 71` for `t3 = 2`, all extremal ones with
   `(4,2)+(2..3,0)`) but no proof.
5. **Parallel lines.** The proof never uses their absence and each lemma is stated
   so that it survives (Lemma 1's remark, and Lemma 4 has no parallelism
   hypothesis). The numerical validation, however, sampled only non-parallel
   arrangements, and every *counting* statement in §7 changes by `-2p`. No gap in
   the lemma itself; an untested-but-analysed extension in the counts.
6. **`n` does not enter.** Theorem A is really a statement about two-triple-point
   arrangements of any size `n >= 3`. This is a feature, not a gap, but it means
   the lemma cannot by itself distinguish `n = 16`; the `N(16)` content is entirely
   in the counting of §7.

### 9.3 Relation to the brief's suggested route

The brief proposed: "6 sectors, `r` occupied; a shared segment on a ray needs both
adjacent sectors **free**; distinct shared segments consume disjoint adjacent free
pairs". That rule is **false**: Lemma 2 shows sharing requires both adjacent
sectors **occupied**, and the shared segment is `[P, v(rho)]` where `v` is the
nearest vertex of the ray. The "free pair" rule is precisely the error behind the
withdrawn `r = 6 => sh = 0` step (audit F1). With the corrected rule the counting
becomes `c(P) = r(P) - gam(P)`, and the whole difficulty moves to bounding the
lengths of runs of occupied sectors - which is what Lemmas 3-5 do, via the
observation that a *change* of closing line along a run forces a multiple point
(Lemma 3), and there is at most one available multiple point per triple point
(Corollary 3.1).

---

## 10. Summary of the proof in five lines

1. A triangular sector at `P` on ray `rho` has side `[P, v(rho)]`, `v(rho)` the
   nearest vertex (Lemma 1).
2. Hence `[P,v(rho)]` is shared iff both sectors at `rho` are occupied, so
   `c(P) = r(P) - gam(P)` (Lemma 2).
3. Two adjacent occupied sectors with different closing lines force `v(rho)` to be
   a triple point (Lemma 3); the closing line is constant on each "piece", and a
   piece spans at most 3 rays on distinct lines (Lemma 4), so a run of `ell` sectors
   needs `ell/2 - 1` break rays (Lemma 5).
4. Case B (no common line): no break ray, runs `<= 2`, so `r <= 4`, `c <= 2` each,
   `sh = c(P) + c(Q) <= 4`. Case A: at most one break ray, so `c <= 3` each;
   `c = 3` at one point forces the rigid four-sector fan about the ray `PQ`, which
   makes `[P,Q]` shared (so `sh = c(P) + c(Q) - 1`) and forbids `c = 3` at the
   other point - giving `sh <= 4` in every case.
5. The same argument with no second triple point gives `r <= 4`, `c <= 2`, equality
   only on the two opposite rays of one line - the `t3 = 1` lemma. Remaining: the
   endpoint lemma (§9.2), `t3 >= 3`, and the concentration statement.

---

## 11. Files

* `research/kobon16/sharing_bound_test.py` - sector-occupancy vs. shared-segment
  identity, `sh = c(P)+c(Q)-eps`, hypothesis checks; 3000 + 3000 samples, 0
  violations (re-run at 1000 + 1000 in this session, 0 violations).
* `research/kobon16/sharing_structure_probe.py` - joint `(r, gam, run lengths, c)`
  distributions for case A, case B and `t3 = 1`.
* `research/kobon16/check_r6_sharing.py` - exact rebuild of the `r = 6` core
  `r6_exact_best8.json`; reports `T`, `S`, `used`, `sh`, and the six sector
  triangles and six shared segments at `P = (1/3, 1/6)` (used in §8.1).
* `research/kobon16/incidence_census.py`, `two_tp_rc.py`, `sharing_rays.py`,
  `segment_count16.py` - the earlier censuses this note explains (see §6 for the
  case-B-only artifact of `incidence_census.py`).
* `.cluster/kobon-n16-proof/subagent_02.md` - the audit whose F1 correction
  (sharing comes from *occupied* adjacent sectors) is Lemma 2 here.
