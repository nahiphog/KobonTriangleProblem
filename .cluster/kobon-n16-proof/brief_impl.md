# Implementation plan: proving sh <= 2 at an isolated triple point

## 1. Objective and payoff

Prove: at an isolated triple point P, the total number of shared segments is at most 2, and sh = 2 only
as the two sides of one line through P.

Payoff: at t3 = 1, S = 221 and T = 73 requires m = 2 + sh. The endpoint lemma gives m >= 5, hence
T = 73 requires sh >= 3. The lemma therefore closes the whole t3 = 1 case, which is the last
single-triple-point gap in the proof of N(16) <= 72.

## 2. What is already in place

- t3 = 0: N(16) <= 72 proven (Bartholdi-Blanc-Loisel, simple arrangements).
- t3 = 1: segment identity S = 224 - 3*t3; missing-segment formula m = S + sh - 3T; corrected endpoint
  lemma (proved); counting m >= (16 - 3*t3)/3, hence m >= 5; T = 73 requires sh >= 3.
- t3 = 2..5: the same counting closes the case provided sh <= 2*t3 (empirical: max 4, 5, 8).
- t3 >= 6: open; no endpoint or parity handle.
- Literature: no published bound better than Tamura for non-simple arrangements; 72 <= N(16) <= 74.

## 3. The lemma ladder

**L1 (sector count).** Each shared segment on a ray r has its two triangles in the two sectors adjacent
to r. At most one shared segment per ray. The naive "disjoint pairs" argument is invalid: two shared
segments on adjacent rays both use the face between them, and along the common line the edges can be
ordered without overlap. The rigorous version needs double-charge bookkeeping: charge each shared
segment to its host ray, and count how many sectors are charged twice. Deliverable: a proved bound
sh <= 3 (the expected outcome), with the double-charge structure described explicitly.

**L2 (no sh = 3).** sh = 3 forces the three host rays to be one per line (A+, B+, C+, or all negative)
and all six sectors to be filled by the six triangles of the three shared segments. This is a six-line
configuration (A, B, C, D_A, D_B, D_C). Prove it infeasible by order-type exhaustion: enumerate the
order types of the six lines compatible with the sector pattern, express emptiness of the six triangles
as linear inequalities, and show each system infeasible exactly.

**L3 (no two-line sh = 2).** If sh = 2 on two different lines, the four triangles occupy four sectors;
split by whether the two remaining sectors are adjacent, and show a common line must cross a triangle.

**L4 (conclusion).** L1-L3 give sh <= 2, with equality only as both rays of one line, which is the
observed T = 72 configuration.

## 4. Work packages

**WP1 - Theory (highest priority).**
- W1.1: restate and prove L1 with double-charge bookkeeping.
- W1.2: L2 order-type exhaustion: enumerate types, write the emptiness inequalities, run exact
  feasibility (linear programming over the reals, then rational certification).
- W1.3: L3 case split on the adjacency of the two remaining sectors.
- W1.4: p = 0: prove that a T = 73 arrangement at t3 = 1 has no parallel pair, or extend the table to
  p >= 1.
- W1.5: quantifier: prove that a locally isolated triple point in a T = 73 arrangement is globally
  isolated, or adapt the counting.

**WP2 - Computation.**
- E1: targeted search for sh = 3 (screen; already 200k samples, max 3/6 empty).
- E2: exhaustive order-type enumeration (this is the rigorous core, shared with W1.2).
- E3: sector-pattern table (2^6 patterns, which allow sh = 3, 2, 1).
- E4: two-line sh = 2 search.
- E5: exact certification protocol (rational reconstruction, emptiness and sharing checks, JSON output).

**WP3 - Risk and robustness.**
- Report the adjacent-ray double charge, the p = 0 assumption, the isolated/global quantifier, and the
  degenerate-configuration policy.
- No independent fallback exists: m >= sh + 3 is equivalent to T <= 72.

**WP4 - Acceptance and integration.**
- Definition of done per lemma; audit checklist; integration into FINAL_REPORT section 7 and the case
  table; versioned delivery documents; Lean path (segment identity, counting, endpoint lemma
  formalizable now; N16 <= 72 needs the t3 >= 6 case).

## 5. Milestones

1. M1: L1 proved with double-charge bookkeeping. Go/no-go: if the bound degrades to sh <= 4, re-plan.
2. M2: order-type exhaustion for L2 complete and certified. This is the gating milestone.
3. M3: L3 settled; L4 assembled.
4. M4: t3 = 1 closed; update the case table and FINAL_REPORT.
5. M5: t3 = 2..5 via sh <= 2*t3; then t3 >= 6.

## 6. What would refute the plan

- A certified sh = 3 configuration at an isolated triple point (the lemma is false; the t3 = 1 route
  must be abandoned).
- An order-type enumeration that finds an admissible type for L2 (same consequence).
- A proof that p >= 1 is forced at T = 73 (the identity m = 2 + sh fails; the table needs rework).

## 7. Honest assessment

The plan is executable, but L2 is a genuine proof obligation, not a formality. The local search is
encouraging (never more than 3 of 6 triangles empty), but only the order-type exhaustion can turn that
into a theorem. Until L2 and L3 are proved, N(16) <= 72 remains open.
