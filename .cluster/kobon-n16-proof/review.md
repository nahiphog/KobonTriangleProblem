# Review of the four plan sections

Reviewed: impl_A_proof.md, impl_B_compute.md, impl_C_risk.md, impl_D_verify.md, plus
mainline_sh3_check.md and plan_impl.md.

## Consistency checks

1. **Target and payoff: consistent.** All sections use the same reduction: at t3 = 1, S = 221,
   T = 73 requires m = 2 + sh, the endpoint bound gives m >= 5, so sh >= 3 is needed; sh <= 2 closes
   the case.

2. **Circularity of m >= sh + 3: correct and consistently flagged.** Since m - sh = 221 - 3T
   identically, m >= sh + 3 is equivalent to T <= 72. It is a restatement of the goal, not a fallback.
   The final document must not present it as an independent route.

3. **Sector argument: corrected, but earlier documents still carry the old version.** impl_A and
   impl_C both identify the adjacent-ray double-charge problem with the disjoint-pair argument. The
   earlier brief5.md and ws_B_table.md describe the sector count as "disjoint pairs"; the final plan
   supersedes them and must say so.

4. **p = 0: flagged by impl_C and impl_D, absent from impl_A.** The T = 73 identity assumes no
   parallels. The final plan needs a work package that either proves p = 0 at T = 73 or carries p
   through the case table.

5. **Quantifier: flagged by impl_C and impl_D.** "Isolated triple point" must mean globally unique for
   the counting lemma; the final plan must state the global version and treat the locally isolated
   case separately.

6. **Numerical evidence: consistently labelled as a screen.** The 200,000-sample local search (max 3/6
   empty) appears in A, B, C and is never presented as proof. Correct.

## Conflicts

None on the mathematical target. The only conflicts are with earlier documents (disjoint-pair sector
count; m >= sh + 3 as fallback), and they are resolved in favor of the corrected versions above.

## Verdict

The plan is coherent and ready to be written up. The gating item is L2 (no sh = 3). The highest-value
rigorous step is the order-type exhaustion of the six-line configuration, because it can produce a
proof rather than evidence. L1 must be restated with double-charge bookkeeping before it is used.
