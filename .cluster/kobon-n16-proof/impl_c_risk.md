# Adversarial risk (mainline fallback after worker timeout)

## Counterexample attempts

- sh = 3: local search over the six-line configuration (A, B, C, D_A, D_B, D_C) with 200,000 random
  samples found at most 3 of the 6 required empty triangles, never 4-6 (sh3_local.py). No candidate.
- Two-line sh = 2: never observed in the 2935-sample census; no targeted construction attempted yet.
- Conclusion: no counterexample found, but random search cannot prove impossibility.

## Failure modes of the planned lemmas

1. **Sector counting is invalid as usually stated.** The "disjoint sector pairs" argument fails when two
   shared segments sit on adjacent rays: both use the face in the sector between them, and along the
   common line the edges can be ordered without overlap. Consequence: L1 must be restated with
   double-charge bookkeeping, or replaced by a different count. This is the most serious internal
   correction found in this pass.

2. **"Isolated" versus "locally isolated".** The counting lemma needs a globally unique triple point:
   the perfect lines must avoid ALL multiple points, and the count 16 - 3*t3 assumes the three lines
   through P are not shared with another triple point. If the lemma is only local, the global count
   changes. The plan must state and use the global version, or prove that a locally isolated triple
   point in a T = 73 arrangement is globally isolated.

3. **p = 0 is assumed, not proved.** S = 224 - 3*t3 ignores parallel pairs. If a parallel pair exists,
   S = 221 - 2p and the T = 73 identity becomes m = 2 - 2p + sh; the endpoint count also changes because
   parallel lines have no intersection and the single-endpoint argument needs adjustment. The plan must
   either prove p = 0 at T = 73 or carry p through the table as a separate case.

4. **Shared segment used by three triangles.** At an isolated triple point a segment on line A has one
   end at P (three lines) and one end at a simple vertex (two lines), so at most two triangles can use
   it; but the proof should state this rather than assume it.

5. **Degeneracies.** Coincident intersections, a line through a vertex, and near-parallel lines can make
   numerical searches and exact counters disagree. The certification protocol must either exclude them
   by genericity or handle them explicitly; the local search used floating point with 1e-9 tolerance.

6. **The equality case.** sh = 2 is attained (best72_tp1, both rays of one line), so the lemma's
   "only" clause is essential: a proof that only gives sh <= 2 without the equality structure is enough
   for the counting, but the plan should record which statement is actually needed.

## Strongest objection

L2 (no sh = 3) is not supported by a proof, only by a screen. The order-type exhaustion is the only
rigorous route currently identified, and its size is unknown: the six-line configuration has finitely
many order types, but the emptiness conditions are semi-algebraic, so each type needs an exact
feasibility check. If the number of types is large, this becomes a computational proof requiring
certification (exact rational or interval arithmetic with proof).

## Alternative routes

- None independent: m >= sh + 3 is equivalent to T <= 72 (m - sh = 221 - 3T), so it is the goal
  restated, not a shortcut.
- A direct bound on T at t3 = 1 that avoids sharing entirely would be preferable, but no such bound is
  currently known; the literature has nothing between Tamura and the conjecture.
