# WS-D (mainline): parity lemma restricted to lines avoiding multiple points

> **Withdrawn, 2026-12-10.** The proposed restriction does not fix sign alternation:
> a shared segment on a crossing line can cause a non-flip. Exact 72-triangle
> counterexamples are saved in `analysis/out/runpod-probe-20261210.json`.
> The replacement proof is [parity_repair.md](../../research/kobon16/parity_repair.md).
> The text below is retained as a record of the invalid argument.

The audit's objection was that the 2026 sign-parity lemma assumes a simple arrangement, while our
arrangement has a triple point, and that a segment carrying two triangles has no well-defined sign.

Resolution: restrict the parity argument to lines that avoid every multiple point.

Fact 1. A shared segment lies on a line through a multiple point. Proof: a shared segment is used by
two triangles (A,B,D) and (A,C,D) whose two lines B,C meet at a multiple point P at one end of the
segment; the segment lies on A, and A passes through P. Hence every line carrying a shared segment
passes through a multiple point.

Fact 2. Let L be a line avoiding all multiple points. Then no segment of L is shared, so every used
segment of L has a single, well-defined sign (the side of L on which its unique triangle lies).

With Fact 2, the 2026 lemmas apply at every vertex of L:
- adjacent used segments at a simple vertex have opposite signs;
- if both endpoints of L are double endpoints (L extreme on both crossing lines), the first and last
  segments have the same sign;
- if L is perfect and avoids all multiple points, it has 14 segments and 13 sign flips (odd), so the
  first and last signs differ; hence L cannot have two double endpoints, i.e. it has a single endpoint.

This is the rigorous form needed by the case table: the perfect lines used there avoid all triple
points, so they carry no sharing and the parity argument is legitimate.

The corrected endpoint lemma (section 7 of FINAL_REPORT) then converts each single endpoint into an
endpoint of a missing segment, giving the counting m >= (16 - |union|)/3.

Conclusion: the parity foundation is sound on the restricted domain. The audit's objection is
answered by the restriction, not by a repair of the lemma on shared lines (where it is genuinely
ill-defined and not needed).
