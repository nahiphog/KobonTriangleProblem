# Kobon N(16): integrated workstream and literature status

## Bottom line

N(16) = 72 is not proven. The published state is 72 <= N(16) <= 74: the lower bound is Bader's simple construction, the upper bound is only Tamura's general bound, and no published source excludes 73. The closest statement in the literature is Parpalak-Utkin's Conjecture 5.1, which at n = 16 predicts exactly 72.

## Workstream partition and status

| workstream | task | status |
|---|---|---|
| WS-A | Prove sh <= 2 at an isolated triple point | open (no artifact returned) |
| WS-B | Corrected case table for t3 = 1..6 | done (mainline) |
| WS-C | The t3 = 6 open case | done (analysis; case open) |
| WS-D | Parity lemma with shared segments | done (resolved by restriction) |
| WS-E | Adversarial search | completed; no artifact returned |
| WS-F | SAT encoding feasibility | completed; prior audit stands (KobonCNF pseudo-line table; multenum MAXN=14) |
| WS-L | Literature check | done (subagent_03.md) |

## WS-B: corrected case table

S = 224 - 3*t3, m = S + sh - 3T, and the endpoint count gives m >= (16 - 3*t3)/3.

| t3 | S | m(T=73) | m >= | T=73 excluded if |
|---|---|---|---|---|
| 1 | 221 | 2 + sh | 5 | sh <= 2 |
| 2 | 218 | sh - 1 | 4 | sh <= 4 |
| 3 | 215 | sh - 4 | 3 | sh <= 6 |
| 4 | 212 | sh - 7 | 2 | sh <= 8 |
| 5 | 209 | sh - 10 | 1 | sh <= 10 |
| 6 | 206 | sh - 13 | 0 | no constraint |

## WS-C: the t3 = 6 hole

T = 73 at t3 = 6 requires sh >= 13 and m = sh - 13 <= 1. Six triple points can cover all 16 lines, so no perfect line is guaranteed; lines through triple points have even flip counts, so parity gives nothing. The census found sh = 14 at t3 = 6, so the threshold is not impossible in principle. The empirical bound sh <= 2*t3 fails here (14 > 12). This case is genuinely open.

## WS-D: parity resolved by restriction

A shared segment lies on a line through a multiple point. Hence a line avoiding all multiple points carries no shared segment and has well-defined signs. On such lines the 2026 lemmas apply: adjacent segments alternate, double endpoints force equal extreme signs, and a perfect line (14 segments, 13 flips) has a single endpoint. This is exactly the domain used by the case table, so the audit's global objection is answered.

## WS-L: literature findings (subagent_03.md)

1. No published upper bound for triangular faces of non-simple affine line arrangements improves on Tamura's floor(n(n-2)/3). Parpalak-Utkin (arXiv:2611.03096, section 5.2) state that the literature gives no intermediate bound for non-simple arrangements.
2. Bartholdi-Blanc-Loisel is simple-only. The only non-simple generalization is Roudneff's projective bound; its affine adaptation is stated by Felsner-Kriegel Theorem 2(3) but the proof is omitted as obvious.
3. Clement-Bader's attempted improvement is invalid at triple points (their median argument fails with shared sides), and at n = 16 gives nothing new anyway (still 74).
4. Published status for N(16): 72 <= N(16) <= 74; nothing excludes 73.
5. Parpalak-Utkin Conjecture 5.1 at n = 16 predicts exactly 72, equivalently the waste w = n(n-2) - 3a3 >= 8 at n = 16. It is unproved; n = 16 is the smallest open case of that conjecture.

## Net proof state

- t3 = 0: proven (BBL, 72).
- t3 = 1: rigorous endpoint lemma and counting; closes if sh <= 2 (empirical, 2935 samples).
- t3 = 2..5: closes if sh <= 2*t3 (empirical: max 4, 5, 8).
- t3 >= 6: open.
- N(16): 72 <= N(16) <= 74; the upper bound is unproven.

## Next actions

1. Prove sh <= 2 at an isolated triple point (WS-A). This is the last gap in t3 = 1 and the most valuable single target.
2. Attack t3 = 6 near m = 0-1, structurally or by exhaustive search.
3. Only after those, extend to t3 = 2..5 via sh <= 2*t3.
4. Optionally, write out the affine adaptation of Roudneff's bound (Felsner-Kriegel's omitted proof) to make the 74 upper bound self-contained.
