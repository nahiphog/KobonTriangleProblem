# Current research status: sixteen lines and linked triple points

Updated during the seven-hour research session beginning 10 December 2026,
15:29:59 UTC. This document supersedes the conclusions in the historical
`final_report.md`. Written proofs and computer-assisted certificates below have
exact regression checks; they have not been formally verified or peer reviewed.

## Main answer

For sixteen distinct, pairwise nonparallel real affine lines whose only multiple
vertices are exactly three linked triple points, the written argument proves
**at most 72 bounded triangular faces**. All three connected incidence types—
collinear, path, and triangle—have exact integer-coordinate examples with 71.
Their maxima therefore remain **71 or 72**. No universal 71 bound or exact
72 example in this three-point class has been established in this session.

The proof is in [three_linked_triples_proof.md](three_linked_triples_proof.md).
The constructions and precise search scopes are in
[three_triple_71_constructions.md](three_triple_71_constructions.md).
An exact 72 construction with **two** linked triple points is already known in
this repository; it rules out a proposed 71 bound for that larger two-point case.

## What the exact searches establish

For each of the three published 71 seeds, the complete permissible one-line
replacement neighborhood has maximum 71. Every candidate was checked by two
different exact counting methods, with independent coverage counts. This rules
out a single-line improvement from those particular seeds, not a different
arrangement of the same incidence type.

For each fixed projective seed, every admissible affine chart also has maximum
71. Each has 73 projective triangular faces. Again this is an obstruction for
the fixed projective arrangement, not a universal bound on the incidence type.

Successive line changes, chart changes, plateau walks, and restarts from
high-projective-face arrangements are bounded heuristic searches. Their retained
candidates are checked exactly, but their sign-pattern pruning and sampling
do not exhaust all coordinate realizations. A timeout or a failed search is
not an upper-bound proof.

## Additional upper-bound classes

The repaired component argument extends the upper bound of 72 to the following
stated subclasses, under the hypotheses in the linked documents:

* All triple-only components with at most six multiple points:
  [at_most_six_triples_proof.md](at_most_six_triples_proof.md).
* All triple-point cores on at most nine supporting lines, using completed
  finite catalogs: [nine_line_core_catalog.md](nine_line_core_catalog.md).
* Ten-line triple-point cores with at least eleven triple points:
  [ten_line_dense_catalog.md](ten_line_dense_catalog.md). The eleven- and
  twelve-point counts are 5,941,480 and 111,060; thirteen points are impossible
  in the completed census, and fourteen or more are excluded by line capacity.
* The analytic incidence-tree and cycle-rank-one-through-four classes linked
  from the status correction in `final_report.md`.
* Further conditional classes with a supported dense core and controlled
  exterior, including [three_spare_cycle_core_lemma.md](three_spare_cycle_core_lemma.md).
* Separated multiple points of arbitrary multiplicity:
  [separated_multiple_points_proof.md](separated_multiple_points_proof.md).

These results do not cover every sixteen-line arrangement. In particular,
unrestricted higher multiplicities, parallel classes, and all remaining larger
linked triple-point components have not been disposed of.

## Stronger constraints developed in the final part of the session

A hypothetical 72 arrangement has m=s-1 unused segments. The collinear and
path types require 3<=s<=6; the triangle type requires 4<=s<=6.
For s=3, equality in the endpoint argument forces exactly one external leg
at each triple point, three distinct clean closing lines, and extreme far
endpoints on the dirty hosts. There are exactly two imperfect clean lines,
each containing one unused segment. See
[three_shared_equality_case.md](three_shared_equality_case.md).

All safe legs, including internal ones, have distinct simple far endpoints.
Let a count external legs, K bounded safe-tail incidences, and H their distinct
dirty hosts. Necessary conditions for T>=72 are

    3s+a-K-H >= 19-c,
    6s+2a-3K >= 38-2c.

Safe-tail pairings also give `3s+a-2K >= 19-c-p_max`, where p_max is two
for collinear incidence and one otherwise. This proves a conditional upper
bound of 71 when all shared segments are safe legs with bounded continuations
and s<=4, or s=5 in either noncollinear type. The unrestricted 71 question
remains open.

All three published 71 constructions satisfy the four-safe-leg hypothesis,
so this conditional 71 bound is sharp for each incidence type. The broader
[safe-tail forest lemma](safe_tail_forest_lemma.md) supplies the credit
`m_D >= K-t+tau`, where tau is the minimum supporting-line cover of the triple
points; its exact audit includes examples with seven, eight, and nine triples.
The reusable `analysis/safe_tail_bound.py` checker turns these data into a
structural bound and passes sharp 71/72 fixtures. Exact examples with a
disconnected triple-point set and with four connected triples have negative
sufficient margin, so the new criterion
cannot replace the eligible-line repair; the forest lemma documents this
obstruction explicitly.

The proof and SAT implementation are described in
[three_triple_tail_cuts.md](three_triple_tail_cuts.md). Five pinned internal-safe-leg
fixtures matched every semantic count and every CNF clause. The unrestricted
SAT queries require a complete, independently checked UNSAT proof before they
can establish a stronger upper bound. A satisfying determinant-sign model would
still require straight-line realization and exact face verification.

## Unfinished finite searches

The ten-line cores with seven through ten triple points remain incomplete.
The five no-private-line seven-point/ten-line projected searches visited
1,607,087 kernels with no negative margin, but none exhausted its search space.
The [monotone cover method](monotone_kernel_cover_method.md) compresses families
of kernels into independently auditable dominance cuts. Its bounded pilots
and partial runs are evidence about the implementation, not completed catalogs.

## Most promising next work

1. Finish the s=3 equality branches, splitting further by the external hosts
   and the two imperfect clean lines. Preserve an explicit covering argument
   for every branch and check the resulting UNSAT proofs independently.
   The local encoder now also forces each triple point to be extreme on exactly
   one non-host support. The two regenerated `next-equality-*` CNFs include this
   final strengthening; unlike the earlier cloud queries, they are unrun.
2. Apply the safe-tail inequalities to the remaining sharing/connector cases.
   A proof-producing SAT search should prioritize smaller structurally fixed
   branches over another unconstrained long run.
3. Complete the five seven-point/ten-line no-private-line kernel covers, with
   a full independent DP-and-clause audit followed by a checked coverage proof.
   Extend to the remaining incidence types only after the first cases close.
4. On the construction side, investigate simultaneous changes of two lines
   and paths through lower-triangle intermediates. Fixed one-line and chart
   neighborhoods are already exact local obstructions, so repeating them on
   the same seeds adds no information.

Runpod execution records, costs, and cleanup are tracked in
`analysis/out/runpod-budget-ledger.json`; the chronological work record is
[seven_hour_research_log.md](seven_hour_research_log.md). Final cloud artifact
manifests distinguish complete enumerations, bounded searches, and unfinished
solver proofs.

All final unrestricted SAT queries returned UNKNOWN. All task pods were deleted
after archive verification; estimated total Runpod spend is about $2.59 of the
$10 authorization. Details are in
[runpod_execution_report.md](runpod_execution_report.md), with reproduction
instructions in [reproduce_session.md](reproduce_session.md).
