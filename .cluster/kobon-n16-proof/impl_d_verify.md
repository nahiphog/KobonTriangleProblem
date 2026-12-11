# impl_D_verify — Acceptance criteria, audit checklist, integration, milestones, Lean path

**Document control**
- Version: 1.0 (draft for review), 2026-12-05.
- Owner: impl_D (verification/integration workstream).
- Inputs: `brief5.md`, `plan_impl.md`, `ws_B_table.md`, `ws_D_parity.md`, `ws_C_t3six.md`, `subagent_01.md`, `subagent_04.md`, `research/kobon16/final_report.md` §7.
- Scope: acceptance criteria for the lemma ladder *sector counting `sh <= 3` -> exclude `sh = 3` -> exclude two-line `sh = 2` -> conclude `sh <= 2`*, plus audit, integration, milestones and Lean path for the `t3 = 1` case of the Kobon triangle problem at `n = 16`.
- Non-scope: proof of `sh <= 2*t3` for `t3 = 2..5`, and the `t3 >= 6` stratum. These are downstream gates (Section 5) but are not accepted here.

---

## 0. Purpose

This document answers one question: **when is a claimed proof of `sh <= 2` at an isolated triple point accepted, and where does it land?** It is deliberately stricter than the sketches in `brief5.md`: a sketch is not a definition of done. The acceptance unit is a lemma with an exact statement, explicit hypotheses, a specified evidence class, and an audit record.

The current published state is `72 <= N(16) <= 74`. Closing `t3 = 1` alone does **not** improve that interval; it removes one stratum. No summary claim of `N(16) <= 72` may be made until every `t3` stratum is closed (Section 5, M7).

---

## 1. Definitions frozen for acceptance

These definitions are normative for this document. A proof that uses a different meaning of any term fails audit (AC-1).

| Term | Definition used for acceptance |
|---|---|
| Arrangement `A` | A finite set of `n` pairwise distinct lines in `R^2`. Coincident lines are not allowed. |
| Vertex, multiplicity | A point where at least two lines meet; `mult(v)` is the number of lines through `v`. A *simple* vertex has multiplicity 2. |
| `t3` | The number of vertices of multiplicity **exactly** 3. A 4-fold point is **not** a `t3` point and changes both the local sector count and `S`; it must be excluded by hypothesis or handled as a separate case. |
| `p` | The number of unordered **parallel pairs** of lines (not the number of parallel directions). If three lines are mutually parallel, `p = 3`. |
| Bounded segment, `S` | A segment is the closure of a connected component of `L \ (vertices)` for a line `L`; it is bounded if both ends are vertices. `S` is the number of bounded segments. For `n = 16` with no multiple points and no parallels, `S = 16*14 = 224`. In general `S = 224 - 3*t3 - 2*p` (assuming all multiple points are triple; see AC-6). |
| `nu(s)`, `used`, `sh`, `m` | `nu(s)` = number of triangular faces having bounded segment `s` as a side. `used = #{s : nu(s) >= 1}`, `sh = #{s : nu(s) = 2}`, `m = S - used` (missing bounded segments). Lemma 0 (`nu(s) <= 2`) is required for `sh` to be well behaved. |
| Identity | `3T = used + sh`, hence `m = S + sh - 3T`. This is exact bookkeeping, not an estimate. |
| Perfect line | A line all of whose bounded segments are used (`nu >= 1`). A line is *imperfect* if at least one of its bounded segments is missing. |
| Extreme vertex | A vertex `v` on line `L` is extreme on `L` if one of the two open rays of `L` from `v` contains no vertex. Every line with at least one vertex has two extreme vertices (possibly the same only in degenerate cases that do not occur here). |
| Single endpoint | A vertex `v` that is extreme on a line `L` but **not** extreme on the other line `L'` through `v`. Equivalently: `v` is an end of `L`'s segment chain, but `L'` continues through `v` on both sides. |
| Double endpoint | A vertex extreme on both of its lines. |
| Shared segment | A bounded segment `s` with `nu(s) = 2`, i.e. used by two distinct triangles. Not a ray, not an ordered pair, not a vertex. |
| `c(P)` | The number of shared segments having `P` as an endpoint. If `P` and `Q` are both triple points on one line, the segment `[P,Q]` is counted in both `c(P)` and `c(Q)` but only once in the global `sh`. |
| `r(P)`, `gamma(P)` | `r(P)` = number of sectors at `P` that are triangular faces; `gamma(P)` = number of maximal cyclic runs of occupied sectors. |
| Break ray | A ray at `P` whose nearest vertex has multiplicity `>= 3`. At `t3 = 1` there are no break rays. |
| Isolated triple point (`t3 = 1`) | The arrangement has **exactly one** multiple point `P`, and `mult(P) = 3`. No other vertex is non-simple. |
| Line-isolated triple point | No other multiple point of `A` lies on any of the three lines through `P`. This is weaker than global isolation and is the natural hypothesis of the local sector lemma. |
| Locally isolated | "No other multiple point in some open neighbourhood of `P`." For a finite line arrangement this is automatic and therefore **useless** as a hypothesis. The phrase must not appear in an accepted statement. |

**Normative distinction.** `t3 = 1` implies line-isolation, but line-isolation does not imply `t3 = 1`. A proof that uses only line-isolation is stronger and may be reused at a point of a `t3 = 2..5` arrangement that is not joined to another triple point by a line; a proof that silently assumes global `t3 = 1` may not be reused there. The hypothesis actually used must be written in the lemma statement.

---

## 2. Definition of done for the four attack lemmas

### 2.1 Evidence classes

| Class | Meaning | May discharge a universal lemma? |
|---|---|---|
| **A** | Analytic proof, checkable line by line, with all hypotheses explicit; no appeal to computation. | Yes. |
| **E** | Exhaustive finite check over a **proved complete** list of combinatorial cases, with a certificate for completeness. | Yes, only if completeness is proved, not sampled. |
| **C** | Exact computation on explicit rational certificates (zero tolerance, independent engine). | No for a universal lemma; yes for existence/lower-bound and as corroboration/falsification. |
| **N** | Numerical/random census. | Never for a universal lemma; only discovery or falsification. |

A lemma is **accepted** only when its proof is class A or class E, the statement matches Section 2.2 verbatim (up to notation), and the audit checklist in Section 3 has no open item.

### 2.2 The four lemmas

#### L1 — Sector counting: `sh <= 3`

**Exact statement.** Let `A` be an arrangement of lines and `P` a point of multiplicity exactly 3. Assume no other multiple point of `A` lies on any of the three lines through `P` (line-isolation). Let `c(P)` be the number of shared segments incident to `P`. Then

```
c(P) <= 3.
```

**Proof obligations.**
1. `c(P) = r(P) - gamma(P)`: a shared segment on a ray exists iff both adjacent sectors at `P` are occupied (Lemma 2), and in a cyclic binary string of length 6 the number of adjacent occupied pairs is `r - gamma`.
2. `r(P) <= 4`: if `r = 6`, all six sectors are occupied, which is a cyclic run, impossible by Lemma 5 (or Lemma 4); if `r = 5`, the five occupied sectors form one run of length 5 (`gamma = 1`), while line-isolation gives `b = 0` and Lemma 5 gives `ell <= 2`, a contradiction.
3. Consequently `c(P) = r - gamma <= r - 1 <= 3` for `r >= 1`, and `c(P) = 0` for `r = 0`.

**Evidence required.** Class A. Class E is acceptable only if the finite case split over cyclic binary strings of length 6 is accompanied by a proof that every geometric configuration induces one of those strings and that the geometric exclusions (`r = 6` cyclic, `r = 5` run of 5) are themselves proved.

**Reject if.**
- The proof says "distinct shared segments consume disjoint sectors." This is **false**: shared segments on adjacent rays share the sector between them. A run of four occupied sectors gives three shared rays and only four sectors; the sector pairs overlap.
- The proof says "six sectors, so at most three" without proving that the relevant objects are disjoint. Six sectors alone gives `c <= 5` in a cyclic run (`r = gamma = 6` would give `c = 5`), so the bound is not automatic.
- The proof assumes `r <= 4` without deriving it, or imports Lemma 5 without auditing its hypotheses (`b = 0`).
- The proof uses "free sectors" where the correct notion is "occupied sectors." The withdrawn `r = 6 => sh = 0` error came from exactly this reversal (`subagent_01.md` §9.3).

**Status.** The repaired route (Lemma 1 + Lemma 2 + Lemma 5, no break rays) appears in `subagent_01.md` Corollary 5.3; it is a claim, not yet an accepted proof. The sketch in `brief5.md` Step 1 is **not** acceptable as written because of the disjointness error.

#### L2 — Exclusion of `sh = 3`

**Exact statement.** Under the same hypotheses as L1,

```
c(P) != 3;  equivalently  c(P) <= 2.
```

**Proof obligations.**
1. From L1, `c(P) = 3` forces `r(P) = 4` and `gamma(P) = 1`. (If `r = 4`, `gamma = 1` gives `c = 3`; `gamma >= 2` gives `c <= 2`. If `r <= 3`, `c <= 2`. If `r = 5`, `gamma = 1` and `c = 4` is already excluded by L1's `r <= 4`; if `r = 6`, cyclic, excluded.)
2. The unique run has length `ell = 4`.
3. Line-isolation gives `b = 0`, so Lemma 5 gives `ell <= 2`, contradiction.

**Evidence required.** Class A, with L1 and Lemma 5 already accepted. Class E is not appropriate here: the content is the geometric exclusion of a run of four, not a finite enumeration.

**Reject if.**
- The proof only treats "three disjoint adjacent pairs" of sectors (the `r = 6` picture) and misses the actual `c = 3` configuration, a **run of four** occupied sectors with overlapping adjacent pairs.
- The proof asserts that the middle ray of the run is a break ray and uses a second multiple point, without proving that such a point exists. At `t3 = 1` no break ray exists; the correct conclusion is that the run of four is impossible, not that it requires a break.
- The proof treats `c = 3` as equivalent to `sh = 3` without checking that no shared segment is counted twice. At a single triple point this is true, but the equality `sh = c(P)` must be stated (see L4).

**Status.** This is the step where `brief5.md`'s case description ("all six sectors are free and the three shared segments consume them in three adjacent pairs") is geometrically wrong: `c = 3` can also arise from one run of four sectors. The corrected obligation is the run-of-four exclusion above.

#### L3 — Exclusion of two-line `sh = 2`; structure of `sh = 2`

**Exact statement.** Under the same hypotheses as L1, if `c(P) = 2`, then the two shared segments lie on the **same** line through `P`, on **opposite rays**. In particular, there is no configuration with `c(P) = 2` split over two different lines through `P`.

**Proof obligations.**
1. `c = r - gamma = 2` leaves `(r, gamma) = (3,1)` or `(4,2)` (the cases `(2,0)` and `(5,3)` are impossible: `gamma = 0` only if `r = 0`; `r = 5` leaves one free sector, hence `gamma = 1`).
2. `(3,1)` is a run of length 3, contradicting `ell <= 2` at `b = 0`.
3. `(4,2)` is two runs of length 2 separated by two free sectors. In cyclic order the runs are `{i, i+1}` and `{i+3, i+4}`; their middle rays are `i+1` and `i+4 = (i+1)+3`, which are opposite rays of one line (the six rays alternate among the three lines, so ray index `+3` is the opposite ray on the same line).
4. Therefore `c(P) = 2` forces the two shared segments onto one line, opposite rays.

**Evidence required.** Class A. A finite check of the 64 cyclic binary strings is a useful sanity check (class E for the combinatorial part) but does not replace the geometric step that `(3,1)` is impossible.

**Reject if.**
- The proof says "two disjoint pairs" and stops; disjointness of the sector pairs is not the issue — the issue is that two length-2 runs must be separated by two free sectors, which forces the middle rays to differ by 3.
- The proof confuses "same line through `P`" with "same ray." The two segments are on opposite rays, not the same ray (a segment is bounded by `P` and a far vertex; two segments on the same ray would overlap near `P`).
- The proof ignores the `(3,1)` case. A run of three occupied sectors gives `c = 2` and would be a two-segment configuration on **one** line (middle ray), but it is geometrically excluded; if it were not excluded, the "same line" conclusion would still hold, but the run-length proof is the reason.

**Status.** `subagent_01.md` Corollary 5.3 asserts the full structure; `subagent_04.md` §4.3 gives a different free-line proof of `c <= 2` and the same opposite-ray conclusion. Both need audit; at least one must pass.

#### L4 — Conclusion: `sh <= 2` at an isolated triple point

**Exact statement.** Let `A` be an arrangement of lines with exactly one multiple point `P`, and `mult(P) = 3` (`t3 = 1`; parallels allowed). Then

```
sh(A) = c(P) <= 2.
```

Moreover, if `sh(A) = 2`, the two shared segments are the two opposite rays of a single line through `P`.

**Proof obligations.**
1. Every shared segment has at least one endpoint of multiplicity `>= 3` (Lemma A of `subagent_04.md`; also implicit in `subagent_01.md`). At `t3 = 1` the only such point is `P`, so every shared segment is incident to `P`; no shared segment is counted twice, and `sh(A) = c(P)`.
2. Apply L2 and L3 at `P`. Line-isolation is automatic from `t3 = 1`.
3. Parallel lines do not affect the local sector argument at `P`; the lemma is local and `p`-independent. This must be said explicitly, because the downstream counting uses `p = 0` separately.

**Alternative accepted route (free lines).** `subagent_04.md` §2.3 + §4.3: Lemma A (shared endpoint), Lemma B (`c(P)` = occupied-adjacent-pair count), Lemma C (a shared ray with double far vertex yields a free line through three consecutive nearest vertices), Lemma D (free lines' ray triples are disjoint unless they share an anchored ray; at `t3 = 1` there is no anchored ray). Six rays, disjoint consecutive triples, hence at most two free lines; two free lines partition the six rays into two complementary triples, whose middle rays are opposite rays of one line. This route bypasses L1-L3 and is acceptable if it passes audit; L1-L3 then serve as an independent cross-check.

**Evidence required.** Class A for one complete route; the other route, if available, is an independent consistency check, not a substitute for auditing the chosen route. Class C corroboration: the 2935-sample census (`sh in {0,1,2}`, 338 two-segment cases all on one line opposite rays, 99/99 structural check) is required as a regression test but is **not** part of the proof.

**Reject if.**
- `sh` is identified with the number of rays, ordered pairs, or `c(P) + c(Q)` without subtracting a shared `[P,Q]`. At `t3 = 1` there is no `Q`, so `sh = c(P)`, but this must be argued, not assumed.
- The proof assumes every shared segment has a **double** far vertex. At `t3 = 1` every vertex other than `P` is simple (double), so this is true, but it follows from the hypothesis; it is not true at `t3 >= 2`.
- The proof assumes `p = 0` without saying so. The local lemma is true with parallels; the counting is not (`S` changes by `-2p`).
- The proof uses "locally isolated" in the vacuous neighbourhood sense, or proves only "no other multiple point on the rays" rather than on the full three lines. State line-isolation.

**Status.** Open as an *accepted* lemma. Two candidate proofs exist (`subagent_01.md` Corollary 5.3, `subagent_04.md` §4.3); neither is yet audited against Section 3. The statement is also supported by 2935 exact samples and the known `T = 72`, `t3 = 1`, `sh = 2` certificate.

### 2.3 Supporting lemmas that must be audited with L1-L4

The four attack lemmas are not self-contained. At least one route uses the following; each must be accepted or the route that depends on it fails.

| ID | Statement (abbreviated) | Where claimed | Evidence needed | Used by |
|---|---|---|---|---|
| S1 | A sector triangle at `P` has its far side joining the nearest vertices of the two bounding rays; in particular a shared ray's segment ends at the nearest vertex. | `subagent_01.md` Lemma 1 | A | L1, L2, L3, free-line route |
| S2 | A segment `[P, v]` on a ray is shared iff both adjacent sectors at `P` are occupied; hence `c(P) = r(P) - gamma(P)`. | `subagent_01.md` Lemma 2; `subagent_04.md` Lemma B | A | L1, L2 |
| S3 | Along a maximal run of occupied sectors, the closing line is constant between break rays; a change forces a break ray. | `subagent_01.md` Lemma 3 | A | S5 |
| S4 | A piece with `k` sectors has `k+1` bounding rays on pairwise distinct lines; a line meets each of the three lines through `P` once, so `k+1 <= 3`. | `subagent_01.md` Lemma 4 | A | S5 |
| S5 | For a maximal run of length `ell` with `b` interior break rays, `ell <= 2(b+1)`; a cyclic run of six is impossible. | `subagent_01.md` Lemma 5 | A | L1, L2, L3 |
| S6 | Every shared segment has an endpoint of multiplicity `>= 3`. | `subagent_04.md` Lemma A | A | L4, free-line route |
| S7 | A shared ray at `P` with double far vertex gives a free line through `u_{i-1}, u_i, u_{i+1}`; free lines' ray triples are disjoint unless they share an anchored ray. | `subagent_04.md` Lemmas C-D | A | L4 alternative route |

**Acceptance rule for routes.** L4 is accepted if either (Route S) S1-S5 + L1-L3 + L4 is complete, or (Route F) S6-S7 + the free-line counting + L4 is complete. The other route is optional corroboration. Do not mix lemmas from the two routes selectively without checking that each used lemma's hypotheses hold in the setting of L4.

---

## 3. Audit checklist for a claimed proof

Apply every item; record pass/fail and the exact line of the proof. A single fail blocks acceptance.

### AC-1 — Quantifiers and scope

Check the statement begins with "for every arrangement" (or "let `A` be an arbitrary arrangement"), not "for a generic arrangement" or "for a random sample." Check `n = 16` is not used in the local lemma (the local lemma should hold for any `n >= 3`; if the proof uses `n = 16`, verify where). Check "exactly one triple point" vs "at most one" vs "at least one"; `t3 = 1` means exactly one multiple point and it is a triple. Check "multiplicity exactly 3" vs "multiplicity at least 3": a 4-fold point has eight sectors, changes `r`, `gamma`, `c`, and `S`, and is not covered by L1-L4.

**Most common failure:** proving a statement about a *generic* arrangement (no parallels, no triple points except `P`, no line through two multiple points) and then applying it to all arrangements.

### AC-2 — Isolated vs locally isolated

Check the hypothesis is one of:
- global: `P` is the only multiple point of `A` (`t3 = 1`);
- line-isolated: no other multiple point lies on any of the three lines through `P`;
- explicitly stated stronger/weaker variant.

Reject "locally isolated" if it means "no other multiple point in a small disc" — that is automatic and proves nothing. Reject a proof that uses "there are no break rays" without deriving it from the stated hypothesis. At `t3 = 1` there are no break rays; at `t3 = 2` a triple point `Q` on a line through `P` makes the ray toward `Q` a break ray, and the sector bounds of L1-L3 can fail (`c(P) = 3` occurs in the anchored case). If the proof only proves "no other multiple point on the three lines through `P`", it is stronger than `t3 = 1` and should be recorded as line-isolated, not silently weakened.

**Most common failure:** a proof that says "since `P` is isolated, its nearest vertex on every ray is a simple vertex" without noting that isolation is global, or a proof that uses this at a `t3 = 2` point where it is false.

### AC-3 — `p = 0` and the `S` formula

Check `p` is the number of **parallel pairs**, not directions. Check `S = 224 - 3*t3 - 2*p` is derived, not assumed: each triple point merges three double points into one, reducing `sum_L k_L` by 3 and hence `S` by 3; each parallel pair removes one intersection, reducing `S` by 2. Check the proof states whether `p = 0` is assumed.

For `t3 = 1`, the local lemma `sh <= 2` is `p`-independent, but the counting is not:
- with `p = 0`: `S = 221`, `m = 2 + sh`;
- with `p > 0`: `S = 221 - 2p`, `m = 2 + sh - 2p`.

The contradiction with `m >= 5` survives for `p > 0` (`m <= 4 - 2p`), but the endpoint bound `m >= 5` itself must be re-proved in the presence of parallels, or a reduction `p > 0 -> p = 0` must be supplied. Do not silently set `p = 0`.

**Most common failure:** using the numerical value `224` and then applying the result to an arrangement with parallels, or counting `p` as the number of directions.

### AC-4 — Shared segment definition and the `c(P)` vs `sh` distinction

Check a shared segment is a **bounded segment** with `nu(s) = 2`. Check Lemma 0 (`nu(s) <= 2`) is stated; otherwise `3T = used + sh` fails if a segment has three triangles (impossible for a straight segment, but the proof should say why: only two sides of a line). Check `sh` is the global count of shared segments, while `c(P)` is the count incident to `P`. At `t3 = 1`, `sh = c(P)` because every shared segment has a multiple endpoint (S6) and `P` is the only multiple point. At `t3 = 2`, if `P` and `Q` lie on a line, the segment `[P,Q]` is counted in both `c(P)` and `c(Q)`; the correct global count is `sh = c(P) + c(Q) - epsilon`, where `epsilon = 1` if `P,Q` share a line and `[P,Q]` is shared, else 0. A proof that writes `sh = c(P) + c(Q)` without this correction fails.

**Most common failure:** treating "shared" as "two triangles share a vertex" or counting a shared segment twice when it is incident to two triple points.

### AC-5 — Injectivity of single endpoints and the `2m` count

Check the endpoint lemma produces, for each perfect line avoiding all multiple points, a **single endpoint** `v` (extreme on that line, not extreme on the crossing line). Check distinct perfect lines give distinct single endpoints: if `v` is a single endpoint of `L`, then `v` is not extreme on `L'`; it cannot simultaneously be a single endpoint of `L'`, because that would require `v` extreme on `L'`. If `v` is extreme on both, it is a double endpoint, not a single one. Hence the map from perfect lines to single endpoints is injective.

Check the conversion from single endpoints to missing segments: at a single endpoint `v` of `L`, at least one of the two segments of the crossing line `L'` adjacent to `v` is missing (FINAL_REPORT §7 endpoint lemma). Distinct single endpoints are distinct vertices, but two distinct single endpoints may be the two ends of the **same** missing segment. Therefore the correct inequality is

```
#single endpoints <= 2m,
```

not `<= m`. A proof that claims `<= m` without proving that no missing segment has two single endpoints is too strong. (It may be true in the specific configuration, but it needs proof.) The case table only needs `<= 2m`; do not accept an unproved sharpening that changes the arithmetic.

**Most common failure:** claiming "each single endpoint gives a distinct missing segment" and counting `<= m`, or forgetting that a missing segment has two endpoints.

### AC-6 — The identity `m = S + sh - 3T` and the per-case arithmetic

Check: each triangle has three sides; a used-once segment contributes 1 to `3T`; a shared segment contributes 2; hence `3T = used + sh`; `used = S - m`; therefore `m = S + sh - 3T`. Check `S` includes only bounded segments. Check the arithmetic for each `(t3, T)`:
- `t3 = 1`, `T = 73`: `S = 221`, `3T = 219`, `m = 2 + sh`.
- `t3 = 1`, `T = 74`: `m = sh - 1`.
- `t3 = 2`, `T = 73`: `S = 218`, `3T = 219`, `m = sh - 1`.
- `t3 = 2`, `T = 74`: `m = sh - 4`.
- `t3 = 6`, `T = 73`: `S = 206`, `m = sh - 13`; `T = 74`: `m = sh - 16`.

Check `m >= 0` always; a negative `m` already excludes the case (this is why `t3 = 6`, `T = 74` needs `sh >= 16`, etc.). Check the endpoint bound `m >= (16 - 3*t3)/3` is applied only when `16 - 3*t3 > 0`; at `t3 = 6` it gives no constraint (`16 - 18 = -2`).

**Most common failure:** a factor-of-2 error between `m` and `2m` in the endpoint bound, or using `3T` as `T` in the identity.

### AC-7 — Endpoint lemma hypotheses

Check the endpoint lemma is applied only to a **perfect** line that **avoids every multiple point**. Its proof (FINAL_REPORT §7) uses:
- `v` is a simple vertex (so the only other line through `v` is `L`);
- both `L'`-segments at `v` used implies both triangles use the same `L`-segment `[v,Q]`;
- two distinct triangles sharing `[v,Q]` need two distinct third lines through `Q`;
- `Q` is a simple vertex, so there is only one third line. This requires `Q != P`, i.e. `L` avoids `P`.

If `L` passes through `P`, `Q` could be `P` or another multiple point and the argument fails. If the line is not perfect, a segment may be missing and the parity argument does not apply. If `v` is not a single endpoint (extreme on both lines), the two triangles may use different `L`-segments and the contradiction disappears.

**Most common failure:** applying the lemma to a line through `P` because "`P` is the only triple point"; the lemma explicitly needs the line to avoid `P`.

### AC-8 — Sector definitions and `c = r - gamma`

Check `r` counts **occupied** sectors (triangular faces incident to `P`), not free sectors. Check `gamma` counts maximal cyclic runs; if all six sectors are occupied, `gamma = 1` (one cyclic run), not 6. Check `c(P) = r - gamma` is derived by counting adjacent occupied pairs in a cyclic string, not assumed. Check a "sector" is an open angular region at `P` cut by the six rays; a triangular face incident to `P` occupies exactly one sector. Check `c(P)` counts shared segments `[P, u_i]` where `u_i` is the nearest vertex on ray `i`; a face edge cannot contain a vertex in its interior, so the shared segment ends at the nearest vertex.

**Most common failure:** using "free sectors" (the error that produced the withdrawn `r = 6 => sh = 0` claim), or counting `gamma` as the number of occupied sectors rather than runs.

### AC-9 — The structural conclusion for `sh = 2`

Check the proof shows the two shared rays are **opposite rays of one line**, not merely "the same line" or "not two different lines." The six rays at `P` alternate between the three lines: if the rays are indexed cyclically `0..5`, then rays `i` and `i+3` lie on the same line and are opposite. Check the `(r, gamma) = (4,2)` runs are `{i, i+1}` and `{i+3, i+4}`; this uses maximality of runs (a free sector separates them) and the cyclic count. Check the `(3,1)` case is excluded, not silently omitted.

**Most common failure:** concluding "same line" from "the two shared segments are not on different lines" without identifying the rays; or allowing a run of three and thus a third combinatorial possibility.

### AC-10 — Computational evidence classification

For every computational claim, check:
- exact rational arithmetic, no floating-point tolerance in the certificate;
- concurrency checked exactly (determinant `= 0` as a rational identity), not `|det| < eps`;
- independent engine or independent audit script;
- the sample construction is described (seeds, number of lines, constraints), and the sample cannot contain a 4-fold point unless filtered;
- the claim is labeled `C`/`N`, not `A`;
- a census reporting `max sh = 2` is not used as a universal proof; it can only refute `sh >= 3` if a counterexample is found, or corroborate a proof.

**Most common failure:** a float file that is not an exact certificate (e.g. `best72_tp1.json` stores a line with a 1e-16 concurrency error; see `subagent_04.md` §1.3) being cited as an exact witness. Any certificate used in the final report must be regenerated with rational coordinates.

### AC-11 — Case table completeness

Check:
- the number of lines avoiding the triple points is at least `16 - 3*t3`; if triple points share lines, `16 - |union| >= 16 - 3*t3`, so the bound is conservative;
- `q <= m`: every imperfect line has at least one missing segment, and distinct imperfect lines have distinct missing segments? **No** — two imperfect lines can share a missing segment only if the segment is on both lines, impossible for distinct lines; a missing segment lies on exactly one line, so the map imperfect line -> one of its missing segments is injective. Check this is stated.
- distinct perfect lines give distinct single endpoints (AC-5);
- each single endpoint is an endpoint of a missing segment (AC-7);
- the count is `#single endpoints <= 2m`, and `#perfect lines >= (16 - 3*t3) - q >= (16 - 3*t3) - m`;
- the resulting inequality `16 - 3*t3 - m <= 2m`, i.e. `m >= (16 - 3*t3)/3`, with integer rounding: `m >= ceil((16 - 3*t3)/3)`.

**Most common failure:** using `m >= 16 - 3*t3 - m` (forgetting the factor 2 on the missing-segment side), which would give `m >= (16 - 3*t3)/2` and a different table.

### AC-12 — Claim discipline

Check the document does not infer `N(16) <= 72` from `t3 = 1` alone. The strata are:
- `t3 = 0`: published BBL bound `T <= 72`;
- `t3 = 1`: closed by L4 + endpoint counting (this document's target);
- `t3 = 2..5`: conditional on `sh <= 2*t3`, which is empirical;
- `t3 >= 6`: open; endpoint and parity arguments give no constraint.
The upper bound remains 74 until `t3 >= 6` is also excluded. The lower bound 72 is the BBL construction and is independent.

**Most common failure:** a summary sentence "the sharing lemma closes the upper bound" that glosses over `t3 = 2..5` and `t3 >= 6`.

### 3.1 The three audit checks most likely to catch errors

1. **AC-8/AC-4 — the sector-disjointness error.** The natural but false claim "six sectors, each shared segment uses two, so at most three" fails because adjacent shared rays share a sector. If a proof contains the words "disjoint sectors" or "consume," stop and require the `c = r - gamma` run analysis. This error already caused one withdrawn proof (`r = 6 => sh = 0`).
2. **AC-6 — the `m = 2 + sh` arithmetic.** For `t3 = 1`, `T = 73`: `S = 221`, `3T = 219`, so `m = 2 + sh`, not `1 + sh` or `2 + 2sh`. A factor-of-2 error here changes `m <= 4 < 5` into a false contradiction or a vacuous one. Recompute from `S = 224 - 3*t3 - 2p` every time.
3. **AC-5/AC-7 — injectivity and the endpoint lemma's avoidance hypothesis.** The endpoint lemma is valid only on a perfect line avoiding **all** multiple points. Applying it to a line through `P` (or counting single endpoints as `<= m` instead of `<= 2m`) is the most likely way a correct-looking `t3 = 1` proof silently fails, and the same mistake becomes fatal at `t3 = 2..5`.

---

## 4. Integration plan

### 4.1 What lands in `FINAL_REPORT.md` §7

The current §7 ends with:

> "The one remaining hypothesis is therefore: **sh <= 2 at an isolated triple point**, with equality only as the two sides of a single line through P. The census found sh in {0,1,2} over 2935 samples; this is the last gap in the t3 = 1 case."

After L4 is accepted, replace that paragraph with a theorem and proof, and add a short "7.1" subsection. The replacement text should read (notation adapted to the report):

> **Theorem (isolated triple point).** Let `A` be an arrangement of lines with exactly one multiple point `P`, of multiplicity 3. Then `sh(A) <= 2`; if `sh(A) = 2`, the two shared segments are the two opposite rays of one line through `P`.
>
> **Proof.** [Insert the accepted route: either the sector-run proof via Lemmas 1-5, or the free-line proof via Lemmas A-D. State the route explicitly; do not mix.] ...
>
> **Corollary (t3 = 1 excluded for T >= 73).** For `T = 73`, `m = 2 + sh <= 4`, contradicting the endpoint bound `m >= 5`. For `T = 74`, `m = sh - 1 <= 1 < 5`. Hence no 16-line arrangement with exactly one triple point has `T >= 73`. The census (2935 exact samples, `sh in {0,1,2}`) is corroboration only.

Also update:
- §7 opening: keep the audit correction (the `r = 6 => sh = 0` step remains withdrawn), but add that the replacement `sh <= 2` is now proved by a different route; do not restore the withdrawn step.
- §5 "What is proven and what remains empirical": move `sh <= 2 at t3 = 1` from empirical to proven; keep `sh <= 2*t3` for `t3 = 2..5` empirical; keep `t3 >= 6` open.
- §6 "Conclusion": keep `72 <= N(16) <= 74` as the unconditional claim; add "the `t3 = 1` stratum is excluded for `T >= 73`" as a separate, weaker unconditional statement. Do not write `N(16) <= 72`.
- Top "Result" section (lines 3-10): same change; the headline interval stays 74 until M7.

### 4.2 What lands in the case table (`ws_B_table.md`)

Add a `Status` column and a version header. Recommended rows:

| t3 | S | m (T=73) | m (T=74) | m >= | T=73 excluded if | T=74 excluded if | Status |
|---|---|---|---|---|---|---|---|
| 1 | 221 | 2 + sh | sh - 1 | 5 | sh <= 2 | sh <= 5 | **closed (L4; m <= 4 < 5)** |
| 2 | 218 | sh - 1 | sh - 4 | 4 | sh <= 4 | sh <= 7 | conditional on `sh <= 4` (empirical) |
| 3 | 215 | sh - 4 | sh - 7 | 3 | sh <= 6 | sh <= 9 | conditional on `sh <= 6` (empirical) |
| 4 | 212 | sh - 7 | sh - 10 | 2 | sh <= 8 | sh <= 11 | conditional on `sh <= 8` (empirical) |
| 5 | 209 | sh - 10 | sh - 13 | 1 | sh <= 10 | sh <= 13 | conditional on `sh <= 10` (empirical) |
| 6 | 206 | sh - 13 | sh - 16 | 0 | never | never | **open (no constraint)** |

Header note: "Version 2 (2026-12-05): `t3 = 1` closed by Theorem L4; all other rows unchanged. The table assumes `p = 0`; with `p > 0`, replace `S` by `224 - 3*t3 - 2p` and re-check." Footnote: the `t3 = 1` row now uses the proved `sh <= 2`; the `t3 = 2..5` rows still use the empirical bound, and their status must not be upgraded to "closed."

### 4.3 Summary claims matrix

| Claim | Now (v1.0) | After L4 (v1.1) | After t3 = 2..5 (v1.2) | After t3 >= 6 (v2.0) |
|---|---|---|---|---|
| `N(16) >= 72` | 72 (BBL) | 72 | 72 | 72 |
| `N(16) <= 74` | 74 | 74 | 74 | 74 |
| `N(16) <= 73` | open | open (t3 >= 2 open) | open (t3 >= 6 open) | 72 if all strata excluded |
| `N(16) <= 72` | open | **not yet** | **not yet** (t3 >= 6 open) | 72 |
| `t3 = 1` excluded for `T >= 73` | conditional | **proved** | proved | proved |
| `t3 = 2..5` excluded for `T >= 73` | conditional on empirical `sh <= 2*t3` | same | **proved** | proved |
| `t3 >= 6` excluded for `T >= 73` | open | open | open | **proved / exhausted** |

The transition from v1.1 to v2.0 is the only one that changes the headline from `72 <= N(16) <= 74` to `N(16) = 72`. Do not collapse v1.1 and v2.0 in the delivery.

### 4.4 Versioning of delivery documents

- `research/kobon16/final_report.md`: current v1.0; v1.1 after L4; v2.0 after all strata. Add a changelog block at the top of the file (version, date, change, reviewer). Keep old versions in `research/kobon16/archive/`; never edit an accepted version in place.
- `.cluster/kobon-n16-proof/ws_B_table.md`: v1 (current), v2 after L4. The table is an internal artifact; if it is quoted in the report, quote the versioned copy.
- Accepted proofs: copy the audited proof to `research/kobon16/proofs/L4_isolated_triple.md` (or `proofs/L4_...`), with a sign-off line: "Audited by ___, date ___, checklist version 1.0, verdict ___." `FINAL_REPORT.md` cites that file, not the working note.
- Delivery DOCX: `DELIVERY/Kobon-N16-sh2-implementation-plan-v1.0.docx` for the plan set; `DELIVERY/Kobon-N16-final-report-v1.1-2026-12-05.docx` after L4; `DELIVERY/Kobon-N16-final-report-v2.0-YYYY-MM-DD.docx` after all strata. Each DOCX contains a "supersedes" line and the source commit/hash. Do not overwrite v1.0.
- Changelog: `DELIVERY/CHANGELOG.md` with one line per version: date, version, claim delta, files changed, reviewer.

---

## 5. Milestones, ordering, and stop/go criteria

### M0 — Freeze definitions and audit existing candidates

- Entry: this document accepted; `subagent_01.md` Corollary 5.3 and `subagent_04.md` §4.3 available.
- Work: apply AC-1..AC-12 to both candidate proofs; record pass/fail per item.
- Exit: one route passes all items (or a concrete repair list exists).
- Stop/go: if both routes fail on the same item (most likely AC-2 or AC-5), do not start L1 from scratch; repair the shared lemma first. If one route passes, proceed to M1; the other route becomes an independent check.

### M1 — L1 `sh <= 3` (sector counting)

- Entry: M0 pass on S1, S2, S5 (or the free-line route declared primary and L1 optional).
- Work: write the analytic proof of `c(P) <= 3` with the run analysis; explicitly refute the disjoint-sector shortcut.
- Exit: proof accepted under AC-4/AC-8; reviewer confirms `r <= 4` derivation and `b = 0`.
- Stop/go: do not proceed if the proof still contains "disjoint sectors" or assumes `r <= 4`.

### M2 — L2 exclude `sh = 3`

- Entry: L1 accepted; S5 accepted.
- Work: prove `c = 3 => r = 4, gamma = 1`, hence a run of four, hence `ell <= 2` contradiction.
- Exit: all `c = 3` combinatorial cases covered; no "three disjoint pairs" shortcut.
- Stop/go: if the proof only rules out `r = 6`, it is incomplete; do not mark L2 done.

### M3 — L3 structure of `sh = 2`

- Entry: L2 accepted (or the free-line route's L4 directly).
- Work: prove `c = 2 => (r,gamma) = (4,2)` and the opposite-ray conclusion; exclude `(3,1)`.
- Exit: statement includes both "same line" and "opposite rays"; the `(3,1)` case is explicitly excluded.
- Stop/go: do not accept "same line" without the ray-index argument.

### M4 — L4 and the `t3 = 1` counting (the close of `t3 = 1`)

- Entry: L2, L3 accepted; endpoint lemma (FINAL_REPORT §7) re-audited under AC-5/AC-7; `m = 2 + sh` recomputed from `S = 224 - 3*t3 - 2p` with `p = 0`.
- Work: assemble `sh = c(P) <= 2`; compute `m = 2 + sh <= 4` for `T = 73` and `m = sh - 1 <= 1` for `T = 74`; compare with `m >= 5`.
- Exit:
  - one complete route accepted, with the other as an independent check;
  - arithmetic verified by a second person or a short exact script;
  - case table row `t3 = 1` marked closed;
  - `FINAL_REPORT.md` v1.1 drafted.
- Stop/go: **this is the gate for moving to `t3 = 2..5`.** Do not move if:
  - L4 is proved only under global `t3 = 1` and cannot be restated in line-isolated form (M5 needs the line-isolated form at points not joined to another triple point);
  - the endpoint lemma is still conditional;
  - `sh = c(P)` is not justified (S6 unaudited);
  - any arithmetic is only checked numerically.
- At M4, the claim is **only** "`t3 = 1` is excluded for `T >= 73`." It is not `N(16) <= 72`.

### M5 — `t3 = 2..5`: `sh <= 2*t3`

- Entry: M4 passed; L4 restated in line-isolated form; convention for a shared `[P,Q]` fixed.
- Work: for each triple point, bound `c(P)`. At a point with no other multiple point on its three lines, `c(P) <= 2`; at an anchored point (a line through another triple point), `c(P)` can be 3, so the global bound `sh <= 2*t3` needs a separate accounting of anchored points and of shared segments `[P,Q]` counted twice.
- Exit: a proof for all configurations with `t3 = 2..5`, including points on common lines and shared `[P,Q]`; no census-only step; the bound is exactly `sh <= 2*t3` (or stronger).
- Stop/go: do not accept a proof that simply applies L4 at each point and sums `2*t3` without handling:
  - anchored rays / break rays;
  - a shared segment `[P,Q]` incident to two triple points (double counting);
  - a line through two triple points that is also a host line for a shared segment.
  These are the known failure modes of the naive extension.
- If M5 succeeds, `T = 73` and `T = 74` are excluded for `t3 = 2..5`, but the headline remains 74 because `t3 >= 6` is open.

### M6 — `t3 >= 6`: the genuine hole

- Entry: M5 passed (or in parallel, but no claim depends on it until M7).
- Work: one of:
  (a) a structural inequality `sh < 13` for `T = 73` (and `sh < 16` for `T = 74`) at `t3 >= 6`;
  (b) an exhaustive search over the `t3 = 6` stratum near `m = 0..1` with a proved completeness/coverage argument;
  (c) a different global inequality that does not rely on lines avoiding all triple points.
- Exit: `T >= 73` excluded for `t3 >= 6`, or a proof that `t3 >= 6` cannot occur for 16 lines (if true).
- Stop/go: do not accept a random search as a proof; do not accept `sh <= 2*t3` (it fails at `t3 = 6`, where `sh = 14 > 12`). If no mechanism is found, record `t3 >= 6` as the blocking stratum and stop before any `N(16) <= 72` claim.

### M7 — Final claim `N(16) <= 72`

- Entry: M4 + M5 + M6 all passed; `p` handled; lower bound 72 (BBL) cited.
- Exit:
  - `FINAL_REPORT.md` v2.0 with the unconditional theorem `N(16) = 72`;
  - independent audit of the whole chain (not just L4);
  - delivery DOCX v2.0 and changelog;
  - machine-checkable artifacts (at minimum the case-table arithmetic and the finite combinatorial lemmas) or a clear statement of what is not machine-checked.
- Stop/go: no claim of `N(16) <= 72` at M4 or M5. No use of "empirical `sh <= 2*t3`" in a theorem statement. No upgrade of the upper bound while `t3 >= 6` is open.

---

## 6. Lean formalization path

### 6.1 What is formalizable now

| Item | Content | Effort (person-days) | Dependencies | Value |
|---|---|---|---|---|
| Lean-0 | Case-table arithmetic: `m = S + sh - 3T`, `S = 224 - 3*t3 - 2*p`; for `t3 = 1`, `T = 73`, `sh <= 2 -> m <= 4`; `m >= 5`; contradiction. | 1-2 | none (integer arithmetic) | High: certifies the final counting step independently of geometry. |
| Lean-1 | Cyclic binary strings of length 6: `r`, `gamma`, `c = r - gamma`; classify `c = 3` (run of 4), `c = 2` (two runs of 2); finite `decide`/`fin_cases`. | 2-4 | Lean-0 | High: certifies the combinatorial core of L1-L3. |
| Lean-2 | `3T = used + sh` for a finite arrangement, assuming `nu(s) <= 2`. | 3-7 | basic finite counting | Medium: needed for the identity. |
| Lean-3 | Sector geometry: rays, sectors, nearest vertex, sector triangle ends at nearest vertices (S1). | 7-14 | line/ray/order definitions | Medium-high: the first genuinely geometric lemma. |
| Lean-4 | Run-length lemma (S5), including break rays and the closure-propagation argument (S3-S4). | 14-28 | Lean-3 | High: the load-bearing geometric combinatorics. |
| Lean-5 | Endpoint lemma and parity: perfect line avoiding all multiple points has a single endpoint; single endpoint -> missing segment. | 21-42 | Lean-3, orientation/sign | High: needed for the endpoint bound. |
| Lean-6 | Full arrangement/face library: bounded faces, triangular faces, Euler/rotation system. | 2-4 months | Mathlib geometry | Prerequisite for the full theorem. |

### 6.2 Minimum formal statement that would certify the final result

For `n = 16`, the minimum upper-bound certificate is:

```lean
theorem kobon_N16_le_72 :
    ∀ A : Arrangement 16, triangleCount A ≤ 72
```

where `Arrangement n` is a finite set of `n` pairwise distinct lines in `ℝ²`, and `triangleCount` counts bounded faces with three sides. Combined with the known construction (`kobonNumber 16 ≥ 72`, BBL), this gives `kobonNumber 16 = 72`.

The smallest useful interim theorem is the `t3 = 1` close:

```lean
theorem t3_one_excluded :
    ∀ A : Arrangement 16, triplePointCount A = 1 → triangleCount A ≤ 72
```

and the local lemma, stated independently of `n`:

```lean
theorem isolated_sh_le_two :
    ∀ (A : Arrangement n) (P : Point),
      IsolatedTriplePoint A P → sharedCount A ≤ 2
```

If `Arrangement`/`triangleCount` are not yet available, the minimum *conditional* certificate is:

```lean
theorem t3_one_excluded_of_local :
    (∀ A P, IsolatedTriplePoint A P → sharedCount A ≤ 2) →
    ∀ A : Arrangement 16, triplePointCount A = 1 → triangleCount A ≤ 72
```

This separates the geometric lemma (the hard part) from the counting (Lean-0/Lean-2), and is the recommended first Lean milestone.

### 6.3 Strategy and effort

1. **Start with Lean-0 and Lean-1.** They are independent of the geometry library, can be done immediately, and catch the two most common arithmetic/combinatorial errors (AC-6, AC-8). A `#print axioms` check should show only standard axioms.
2. **Then Lean-2/Lean-3.** Define lines as `ℝ × ℝ × ℝ` with a nonzero normal, vertices via determinants, and use `LinearOrderedField` for exact arithmetic. Avoid analytic topology: define faces combinatorially via the cyclic order of vertices on each line, or via a rotation system. This is the main design choice; document it.
3. **Then Lean-4/Lean-5.** These are the load-bearing geometric lemmas. Lean-5 (parity/sign) is the hardest; if it stalls, formalize the free-line route (S6-S7) instead, which avoids sign alternation but needs the `u_{i-1}, u_i, u_{i+1}` collinearity argument.
4. **Full `kobon_N16_le_72`** requires Lean-6 and the `t3 = 2..5`, `t3 >= 6` strata; estimate 6-12 months for one experienced Lean person, or 3-6 months if the `t3 >= 6` case is settled by a small verified case analysis. A complete formalization is not on the critical path for the paper; the paper can rely on the analytic proof plus exact certificates, with Lean-0/Lean-1 as machine-checked sanity.

### 6.4 Acceptance for Lean artifacts

- `lake build` succeeds; no `sorry`, no `admit`, no `axiom` beyond Lean/Mathlib standard.
- `#print axioms` on the final theorem lists only standard axioms.
- The theorem statement is reviewed against the definitions in Section 1 by someone other than the author.
- The Lean statement matches the paper statement (same `Arrangement` notion, same `triangleCount`); if the paper counts only bounded triangular faces, the Lean definition must too.

---

## 7. Sign-off record (to be filled)

| Lemma | Route | Proof file | Reviewer | Date | Verdict | Residual risk |
|---|---|---|---|---|---|---|
| L1 | S1-S5 | | | | | |
| L2 | S1-S5 | | | | | |
| L3 | S1-S5 | | | | | |
| L4 | S or F | | | | | |
| Endpoint lemma | §7 | | | | | |
| `t3 = 1` counting | Lean-0/AC-6 | | | | | |

**Verdict rule.** A row is `PASS` only if every applicable AC item is `PASS` and the proof file is frozen. `PASS (conditional)` is allowed only for a lemma whose hypothesis is another accepted lemma; it is not allowed for L4 when claiming `t3 = 1` closed.

---

## Appendix A — Claim wording (use verbatim, adapt notation)

**A.1 (local lemma, unconditional).**
> Let `A` be an arrangement of lines and `P` a point of multiplicity exactly 3. If no other multiple point of `A` lies on any of the three lines through `P`, then at most two shared segments are incident to `P`; if exactly two, they are the two opposite rays of one line through `P`.

**A.2 (`t3 = 1` close, unconditional).**
> Let `A` be an arrangement of 16 lines with exactly one multiple point, of multiplicity 3. Then `A` has at most 72 triangles.

**A.3 (conditional, `t3 = 2..5`).**
> If `sh <= 2*t3` for every arrangement of 16 lines with `t3` in `2..5`, then no such arrangement has 73 or 74 triangles.

**A.4 (final, only after M7).**
> `N(16) = 72`.

Do not use A.4 while `t3 >= 6` is open. Do not use A.2 to imply A.4.

---

## Appendix B — Known traps found in the existing artifacts

1. **`brief5.md` Step 1:** "distinct shared segments consume disjoint sectors" — false; adjacent shared rays share a sector. Use `c = r - gamma`.
2. **`brief5.md` Step 2:** "all six sectors are free and the three shared segments consume them in three adjacent pairs" — the actual `c = 3` case is a run of four occupied sectors, not three disjoint pairs. Use L2's run-of-four exclusion.
3. **`subagent_01.md` §9.3:** explicitly records that the "free pair" rule is false; the correct rule is "both adjacent sectors occupied." This is the same trap in a different phrasing; do not reintroduce it.
4. **`FINAL_REPORT.md` §7:** the endpoint lemma requires the perfect line to avoid **all** multiple points; at `t3 = 1` this means avoiding `P`. A line through `P` is not eligible. The proof's `Q != P` step is load-bearing.
5. **`subagent_04.md` §1.3:** `best72_tp1.json` is not an exact certificate as stored (1e-16 concurrency error). Use the rational line `(15, -15, -361)` or regenerate exact coordinates before citing it.
6. **`subagent_04.md` §1.4:** `c1 + c2` is not always `sh`; `[P,Q]` is double-counted when `P,Q` share a line. At `t3 = 1` this is moot, but the same convention is needed at `t3 = 2..5`.
7. **`subagent_01.md` §9.2:** the endpoint lemma is used, not proved, in the `t3 = 2` section; do not import that section's conclusion as unconditional.
