# Kobon N(16): proof status after audit

## Executive summary

The upper bound N(16) ≤ 72 is **not proven**. The literature gives 72 ≤ N(16) ≤ 74, and this session's claimed closure of the one-triple-point case is **refuted**: the step "r = 6 forces sh = 0" is false — a direct exact-arithmetic check on the r = 6 core shows six shared segments, one on each diagonal ray.

What survives: the segment-counting bookkeeping, the computational evidence, and the literature map. What does not survive: the r = 6 argument, the parity/endpoint lemmas as stated, the case table that rested on them, and the t₃ ≥ 6 exclusion.

## Solid results

1. **Segment identity** (elementary, verified numerically): a k-fold point removes k(k−2) bounded segments, each parallel pair removes 2, so S = 224 − Σ m(m−2) − 2p for 16 lines.
2. **Sharing correction** (double counting): 3T = (used segments) + sh, and the number of missing segments is m = S + sh − 3T.
3. **Computational evidence** (exact arithmetic on certificates):
   - simple 16-line 72 arrangement: S = 224, used = 216, m = 8, sh = 0;
   - n = 8, T = 15, two triple points: S = 42, used = 41, sh = 4 (sharing at the triple points);
   - r = 6 core (16 lines, T = 62, seven triple points): at P, six sector triangles, **six shared segments** [P, v], one per ray;
   - high-T one-triple-point arrangements: T = 72 with sh = 2; no T = 73 found;
   - two-triple-point arrangements: max T = 71; incidence census (800 samples): sh ≤ 4, extremal (r, c) = (4, 2) + (2 or 3, 0).
4. **Literature** (verified this session):
   - Tamura: N(n) ≤ ⌊n(n−2)/3⌋, giving 74 at n = 16;
   - Clément–Bader (2007): improvement only for n ≡ 0, 2 (mod 6); at n = 16 the bound remains 74;
   - Bartholdi–Blanc–Loisel, Theorem 1.1: for **simple** arrangements a₃(16) ≤ 72, attained by Bader's construction;
   - the 2026 parity paper (K(28), K(22)) works with simple arrangements throughout;
   - MathWorld: 72 ≤ N(16) ≤ 74.

## The refuted step

Claim: at an isolated triple point with all six sectors triangular (r = 6), no segment is shared, hence sh = 0.

Refutation (exact arithmetic, r = 6 core): the six sector triangles are
(0,6,8), (1,6,7), (2,7,8), (3,6,8), (4,6,7), (5,7,8).
They share exactly six segments, all of the form [P, v] where P is the triple point and v is the first vertex on a ray:

| line | shared segment | triangles |
|---|---|---|
| 6 | [P, v6a] | (0,6,8), (1,6,7) |
| 6 | [P, v6b] | (3,6,8), (4,6,7) |
| 7 | [P, v7a] | (1,6,7), (2,7,8) |
| 7 | [P, v7b] | (4,6,7), (5,7,8) |
| 8 | [P, v8a] | (0,6,8), (5,7,8) |
| 8 | [P, v8b] | (2,7,8), (3,6,8) |

Reason: each sector triangle's side on a ray must end at the first vertex of the arrangement on that ray (a face edge cannot contain a vertex in its interior). The two sector triangles adjacent to the same ray therefore share [P, v]. Hence r = 6 forces sh = 6, not 0.

The same reasoning indicates r = 6 is unattainable at an isolated triple point (it would require a second triple point on every ray), which is consistent with the computational record: no 16-line arrangement with one triple point and r = 6 has been exhibited, and the extremal T = 72 configuration has sh = 2.

## Consequent gaps

- The t₃ = 1 closure fails: with r = 6 the count is m = 2 + sh = 8, and the endpoint counting no longer contradicts.
- The parity lemma ("a perfect line has a single endpoint") and the endpoint/sector lemma are used but never stated or proved; "single endpoint" is undefined; the implication "single endpoint ⇒ adjacent segment missing" is false as stated.
- The case table's inequalities rest on those lemmas and on the empirical bound sh ≤ 2t₃.
- The t₃ ≥ 6 exclusion is circular: the same census that supports sh ≤ 2t₃ for t₃ ≤ 5 shows sh = 14 at t₃ = 6, where m = 1, so that case is open.

## Revised state

| component | status |
|---|---|
| segment identity, sharing correction | proven |
| simple case (t₃ = 0) | proven: 72 (BBL) |
| t₃ = 1 | open; the r = 6 route is refuted |
| t₃ = 2…5 | open; sh ≤ 2t₃ empirical; max T = 71 found |
| t₃ ≥ 6 | open (m = 1 at t₃ = 6 is not excluded) |
| N(16) | 72 ≤ N(16) ≤ 74, upper bound open |

## Next steps

1. Prove or refute the parity lemma in the form actually needed; define the sign label rigorously for segments that carry two triangles.
2. Replace the r = 6 route with the corrected structure: at r = 6 sharing is maximal (sh = 6), and the counting must use m = 2 + sh.
3. Attack t₃ = 2 directly: the extremal (4, 2) + (2/3, 0) structure and the bound sh ≤ 4.
4. Re-examine t₃ = 6, where the census shows sh = 14 and m = 1; this case is currently open.
5. Keep the computational censuses as evidence, not proof.

## Files

- research/kobon16/FINAL_REPORT.md — the full research record (contains the refuted claims; read with this audit).
- research/kobon16/segment_count.py, segment_count16.py — exact segment/sharing counts.
- research/kobon16/sharing_rays.py, incidence_census.py, two_tp_rc.py — the sharing censuses.
- research/kobon16/highT_small.py, two_tp_from72.py — extremal searches.
- .cluster/kobon-n16-proof/subagent_02.md — the audit table.
