# A finite core with three spare incidence cycles

Date: 2026-12-10. Written conditional reduction, not formally verified or
independently peer reviewed.

The accounting in `five_cycle_one_core_proof.md` does not depend on the core
having four points or rank two. It gives the following general extension lemma.

Let C be a connected set of triple points on D supporting lines. Suppose:

* The full triple-point component has exactly three more incidence cycles
  than the C,D incidence graph.
* Each point of C has an actual shared connector to another point of C.
* Every outside point has connector degree at most two.
* Every connector leaving C and every shared leg at C closing outside D is
  opposite all internal connectors at its core endpoint. There is at most
  one virtual object per core point.
* The actual restriction to D, including any unselected multiple points,
  satisfies the finite premise `9|C|-|D|-3J-4v >= 0` for those virtual objects.

Then the full component has nonnegative charge `9t-c-3s-a+K`.

Indeed, the constant term outside the core is exactly 7r+3. The general
outside bend budget limits path bends, triangular cycles and four-cycles to
total cost three. The path estimates in `five_cycle_one_core_proof.md` bound
their combined deficit, after attachment credits, by three. An outside
four-cycle uses all three cycles and has charge at least -2 by the completed
six-line K4 premise. Isolated two-external-leg points are paid by their own
continuation credits. Summing proves the claim.

The last hypothesis is essential: an unselected triple point retained on D
cannot be silently deleted. The implementation accepts the completed finite
core sizes on at most nine lines only when the restriction has no extra triple,
or when the explicit four-point/seven-line extra-triple repair applies.

`analysis/three_spare_core_accounting.py` returns a certificate for a supplied C,
or searches for one. A failed or capped search means only that no certificate
was found. This is a sufficient structural class, not a theorem that every
component admits such a core, and not a solution of the unrestricted problem.

The implementation passed 1,694 qualifying wiring examples among 8,000 bounded
random-prefix examples at ranks six and seven. All two retained wiring branches
passed independent planar face tracing. A separate 2,400-trial integer-coordinate
test produced 428 qualifying arrangements, 109 rejected inputs and 1,863 outside
the sufficient hypotheses. All six retained geometric branches passed the
independent integer/rational face verifier. One generated candidate was the line
at infinity `(0,0,c)`; it is now explicitly rejected before affine verification.
No failed charge certificate was found. These are regression checks, not an
exhaustive classification of components.
