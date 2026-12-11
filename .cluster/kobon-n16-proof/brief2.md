# Kobon N(16): revised route after the audit

## Status

The upper bound N(16) ≤ 72 is **not proven**. The literature gives 72 ≤ N(16) ≤ 74. The previously claimed r = 6 closure is withdrawn: an exact-arithmetic check on the r = 6 core shows six shared segments, one [P, v] per diagonal ray, so r = 6 forces sharing, not its absence.

Two things survive and improve the position:

1. the segment bookkeeping is solid: S = 224 − Σ m(m−2) − 2p and m = S + sh − 3T;
2. the endpoint/parity machinery can be put on a rigorous footing, and with it the t₃ = 1 case reduces to a single clean hypothesis.

## The corrected endpoint lemma (proved)

**Lemma.** Let ℓ be a perfect line not through the unique triple point P, and let v be a single endpoint of ℓ (v extreme on ℓ, not extreme on the crossing line ℓ′). Then at least one of the two segments of ℓ′ adjacent to v is missing.

**Proof.** v is a simple vertex: the only multiple point is P, and P ∉ ℓ. Suppose both ℓ′ segments at v were used. A triangle using an ℓ′ segment at v has v as a vertex, and its two sides at v lie on ℓ′ and on the only other line through v, namely ℓ. So both triangles use ℓ, and since v is extreme on ℓ they use the same ℓ-segment [v, Q]. Two distinct triangles sharing [v, Q] would need two distinct third lines through Q; but Q ≠ P (ℓ avoids P) and Q is a simple vertex. Hence the two triangles coincide, a contradiction. So at least one ℓ′ segment at v is unused; sharing there would need the same impossible configuration, so it is missing. ∎

A line avoiding P carries no shared segment at all (a shared segment needs a multiple point at one end, and P is the only one), so the sign-parity argument applies without ambiguity: 14 segments, 13 flips, hence a perfect ℓ has a single endpoint.

## The repaired t₃ = 1 counting

With q imperfect lines, q ≤ m, at least 13 − q lines avoid P and are perfect; each contributes a single endpoint, and each single endpoint is an endpoint of a missing segment. Distinct perfect lines give distinct vertices, so 13 − q ≤ 2m, hence m ≥ 5.

For T = 73: m = 221 + sh − 219 = 2 + sh.
For T = 74: m = sh − 1.
Both are excluded as soon as **sh ≤ 2** at the isolated triple point.

## The remaining hypothesis

**sh ≤ 2 at an isolated triple point**, with equality only as the two sides of a single line through P.

Evidence: the one-triple-point census (2935 exact samples) found sh ∈ {0,1,2}; the extremal T = 72 configuration has sh = 2; the r = 6 core (which has seven triple points) is the only place where larger sharing appears, and it is outside the t₃ = 1 case.

This is now the last gap in the t₃ = 1 case. The case t₃ ≥ 2 remains open: the census bound sh ≤ 2t₃ is empirical and fails at t₃ = 6, where sh = 14 and m = 1.

## Next steps

1. Prove sh ≤ 2 at an isolated triple point. The sharing must sit on the three lines through P; a second shared segment on a different line forces a sector conflict at P, and a third forces a common line to cross a triangle. This is the same local analysis as before, now with the corrected accounting (m = 2 + sh) and the corrected endpoint lemma in hand.
2. If that lands, t₃ = 1 is closed rigorously; then attack t₃ = 2 with the extremal (4, 2) + (2/3, 0) structure.
3. Keep the censuses as evidence, not proof.

## Files

- research/kobon16/FINAL_REPORT.md — full record, including the post-audit correction (section 7).
- research/kobon16/endpoint_test.py, endpoint_test_many.py — the corrected endpoint tests.
- .cluster/kobon-n16-proof/subagent_02.md — the audit table.
