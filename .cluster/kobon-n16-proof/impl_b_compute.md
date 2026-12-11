# Experiment design (mainline fallback after worker timeout)

## E1. Targeted search for sh = 3 (the crux)

Object: six lines A, B, C through P, plus D_A, D_B, D_C through points Q_A on A+, Q_B on B+, Q_C on C+.
Required: six triangles -- for each host ray, one on each side of the host line -- all empty with
respect to the six lines. This is exactly the configuration in which the three shared segments consume
all six sectors.

Step 1 (screen): random and quasi-random sampling of (Q_A, dir D_A, Q_B, dir D_B, Q_C, dir D_C);
count empty triangles; keep candidates with 5 or 6. Mainline run: 200,000 samples, maximum 3/6 empty
(script `.cluster/kobon-n16-proof/sh3_local.py`).

Step 2 (targeted): maximize the number of empty triangles by local optimization (Nelder-Mead or
coordinate ascent on the six parameters), starting from the best random samples. Success = 6/6, which
would REFUTE the lemma; failure across many restarts is evidence, not proof.

Step 3 (exhaustive): enumerate the order types of the six lines (orientation of the 15 pairwise
intersections along each line) consistent with the sector pattern, and check each symbolically. The
order type of six lines is a finite combinatorial object; the emptiness conditions become linear
inequalities in the line coefficients. This is the step that can produce a proof rather than evidence.

Step 4 (certification): any 6/6 candidate is converted to exact rationals (limit_denominator on the
float parameters, then Newton refinement over Q), and the six triple emptiness conditions plus the
three sharing conditions are verified with Fraction arithmetic.

## E2. Two-line sh = 2 search

Same machinery with two host rays instead of three; required: four empty triangles and at least one
shared segment on each of two different lines. Census says this never occurs; the search should
confirm and, if a candidate appears, certify it exactly.

## E3. Sector-pattern enumeration

For the 6 sectors at P, enumerate the 2^6 subsets that are occupied by triangles incident to P.
For each pattern, list the rays whose two adjacent sectors are free; the maximum number of disjoint
adjacent pairs is an upper bound on sh for that pattern. This gives a finite table: which patterns
allow sh = 3, which allow sh = 2, and which force sh <= 1. The sh = 3 patterns are exactly those where
the three pairs partition the six sectors.

## E4. The "m >= sh + 3" fallback: check before relying on it

At t3 = 1, m = S + sh - 3T = 221 + sh - 3T, hence m - sh = 221 - 3T identically. Therefore
m >= sh + 3 is EQUIVALENT to 221 - 3T >= 3, i.e. T <= 72. It is not an independent route: it is the
goal restated. Any plan that lists it as a fallback must say so, otherwise it hides a circularity.

## E5. Certification protocol

- Screen with floats at tolerance 1e-9; never report a result from floats alone.
- Convert candidates to Fractions (limit_denominator with growing bound, then exact rational solve).
- Verify: triangle emptiness (no line crosses any triangle interior), sharing (the same segment is
  used by two distinct triangles), and T count with the exact counter kobon.py.
- Record the exact coordinates and the exact triangle list in a JSON artifact.

## Success criteria

- Refutation: one certified sh = 3 configuration at an isolated triple point (T computed exactly).
- Proof support: exhaustive order-type check over the sh = 3 patterns with no admissible configuration.
- Either outcome updates FINAL_REPORT section 7 and the case table.
