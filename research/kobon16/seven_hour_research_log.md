# Seven-hour research session: linked triple points

User authorization: work continuously for seven hours; if a target is completed,
formulate and execute the next research step. No new approval is needed for those
follow-ups. Runpod remains limited by the unused portion of the original $10.

Start: 2026-12-10 15:29:59 UTC (23:29:59 Asia/Kuala_Lumpur).
Deadline: 2026-12-10 22:29:59 UTC (2026-12-11 06:29:59 Asia/Kuala_Lumpur).

Initial target: arrangements of sixteen nonparallel lines with exactly three
triple points, no higher intersections, and connected supporting-line incidence.
The three connected types are collinear, a two-edge path, and a triangle.

Known input: the written 72 bound for two linked triple points, now sharp by
`linked72_counterexample.md`. The endpoint-charge inequality is retained with
its parity-defect correction. No inference from random non-discovery will be
promoted to a universal upper bound.

Planned sequence:

1. Classify the local shared-segment patterns for all three incidence types.
2. Test candidate inequalities by exact arithmetic and retain counterexamples.
3. Prove the necessary component charge estimates or identify an exact failure.
4. Independently check any construction and each new proof lemma.
5. Continue to further components or higher multiplicities when the first target
   closes, recording the new objective and its relation to the general bound.

## First local census and Runpod start

The initial local BigInt census evaluated 99,522 candidates, with 86,416 valid
connected-three-triple arrangements. Maximum sharing observed: six. The retained
records include all three incidence types. These are sampled results, not a
proof that sharing is at most six.

At the user's explicit request to use Runpod for this phase, created pod
`5x7mtm15y2pp93` at 2026-12-10 15:41:21 UTC: CPU3 compute, 8 vCPUs, 16 GB RAM,
2 GB ephemeral disk, EU-RO-1, `node:24.23.0-bookworm-slim`, $0.24/hour compute.
Planned first workload: eight ten-minute exact-arithmetic searches. No exposed
ports or persistent volume. The pod will be deleted after result retrieval.

The preceding two Kobon pods have billed $0.01799121521435154 and
$0.02306621529533004, totaling $0.04105743050968158 before this phase.
Unrelated Erdos pods seen in the account inventory are outside this chat's scope.

## Connected three-point result and next implementation

Completed the written component proof in `three_linked_triples_proof.md`.
It proves the 72 upper bound for all three connected incidence patterns.
The Runpod workload evaluated 45,084,777 candidates, 39,155,364 satisfying the
target hypotheses. All 1,154 retained records passed the independent Fraction
checker, and all 144 admissible six-sector masks passed the finite local check.
The pod was deleted and its absence confirmed. Final billing was not yet posted
at the immediate post-deletion query.

Follow-up implementation, proceeding without waiting for approval as instructed:

1. Extend the proof and checker to a linked pair plus an isolated triple point.
   This should cover every arrangement with at most three triple points.
2. Develop an incidence classifier and targeted experiments for four triple
   points, paying particular attention to four-point configurations that allow
   three legs at one point (a step excluded in the three-point proof).
3. Search for sharp examples and exact obstructions to the extended charge
   inequalities; verify every retained candidate independently.

## Further results during the same session

The linked-pair-plus-isolated case is now written in
`at_most_three_triples_proof.md`. Together with the earlier cases it covers
all arrangements with at most three triple points and no higher points.
A targeted exact fixture exercises the exceptional eligible-connector step.

`separated_multiple_points_proof.md` extends the separated-point theorem to
arbitrary multiplicities. All 1,436 matching exact random examples passed, as
did the cyclic-sector enumeration for multiplicities 3 through 8. A separate
coarse sufficient condition covers arbitrary linkage when
sum k_P(k_P-5) >= 0.

The first four-point census found an exact nine-shared-segment arrangement,
refuting the proposed intermediate bound s<=2t at t=4. Its independent
certificate is `analysis/out/four-triple-nine-shared-obstruction.json`.
This is not a counterexample to T<=72.

A second Runpod experiment, pod `txmiflyyeswqm5`, began at
2026-12-10 16:17:45 UTC: eight workers, 30 minutes, $0.24/hour total compute.
It samples all ten connected four-point incidence types. Cleanup is required
after retrieval; see the budget ledger for resource attribution.

Two independently written canonical wiring enumerators agree, including
normalized-output SHA256, on 8,554 seven-line cores and 1,817,136 eight-line
cores. The smaller six-line enumeration has 16 cores. A finite relaxation
for adding clean lines passes every six- and seven-line core; the full
eight-line relaxation check has now passed all 1,817,136 cores, with minimum
margin zero. A separate audit passed 17,558,264 Cartesian local choices and
independent planar face counts. The completed argument is in
`four_linked_triples_proof.md`.

The second Runpod job finished with 124,084,794 candidates, 110,375,691 valid
arrangements, and 7,879 retained records (6,259 distinct). Every retained record
passed the independent Fraction checker. The pod was deleted and get-pod
returned 404. Its complete results were downloaded with SHA256 verification.

The incidence-tree argument generalizes to arbitrary triple-point tree
components, and the same connector-path charge handles unicyclic components.
These are written in `tree_components_proof.md` and
`unicyclic_components_proof.md`. An exact cross-component fixture verifies that
defects on auxiliary eligible lines must be counted from other components.
The targeted tree/unicyclic check passed 5,046 arrangements, including components
with eight triple points.

Next follow-up: five-triple dense cores. Complete enumeration has produced
770 seven-line and 680,688 eight-line cores. All 770 seven-line relaxations
passed, minimum margin 3; the eight-line relaxation check is running.

The nine-line five-point exhaustive Runpod job completed: 330,113,934 connected
cores, minimum margin zero, with independently matching coverage counts on all
16 shards. The five-point proof is complete as a written computer-assisted
argument. Its independent geometry/Cartesian audit passed 1,842 words and
23,866,514 local choices.

The same Runpod pod completed all nine-line cores with six through ten triple
points: 130,720,986; 23,233,770; 1,996,776; 70,866; and 240 respectively. Every
shard completed and matched independent coverage counts. The minimum margins
were 1, 0, 2, 4, 6. All 389 retained extrema passed separate face tracing and
Python DP, with 9,675,942 additional Cartesian choices checked. Empty higher
rows and smaller dense rows complete the catalog for at most nine core lines.

The written bicyclic and tricyclic component arguments now extend the charge
bound to arbitrary triple-point components of incidence cycle rank at most
three. The tricyclic structural audit passed all 680,688 eight-line/five-point
words plus 95 ten-line extrema, and 5,490 exact geometric examples across two
suites. This closes components with at most six triple points using the dense
catalog and the tree/unicyclic/bicyclic/tricyclic split. None of this settles
arbitrary higher cycle rank or linked higher-multiplicity components.

At 17:47:47 UTC, the existing $0.48/hour 16-core Runpod pod began a bounded
experiment on ten-line/six-point cores. Each of 16 search shards is capped at
30 minutes, followed by a similarly bounded independent count. Partial counts
are not treated as exhaustive. Exact executed sources and all results are
preserved separately from earlier runs.

At 18:49 UTC the 16-core pod 0b1fi39g7cjqie was deleted after downloading all
results; get-pod confirmed 404. Its ten-line/six-point search reached
1,401,356,322 cores without a negative margin but was incomplete. The independent
count also hit its separate time limit at a different prefix; therefore these
partial counts do not establish exhaustive coverage or independently matching
prefix counts. Earlier completed nine-line results remain independently matched.

Two attempted 32-vCPU creates were rejected by the account-wide 64-vCPU cap.
No resources were created by those requests and unrelated workloads were not
changed. Replacement pod nsb1sx9bqj4c61 has 16 vCPUs at $0.48/hour and started
its hybrid exact-core workload at 18:51:41 UTC, with a hard job deadline of
22:15 UTC. It uses the exact canonical cache tested against complete prior
histograms. The first row, ten lines/twelve triples, completed all 111,060 cores
and independently matched all sixteen shard counts; minimum margin six.

The four-cycle proof is now written, with the two-cycle quotient bend lemma
and two-bicyclic-core accounting. An audit found that a selected four-point
core could retain an unselected triple on its seven lines. This was repaired
by checking all 770 five-point/seven-line cores, preserving the actual selected
star and deleting forbidden connectors: all 10,080 choices passed, minimum
margin four. The general four-cycle reductions passed 154,125 prefix words,
30,000 independent random words, and 2,578 exact geometric examples. These
checks do not replace the written structural proof or prove arbitrary rank.

Next follow-up: dense ten-line catalog rows and the five-cycle component case.
The smallest remaining triple-only component class has seven points on ten
supporting lines (cycle rank five). Higher-multiplicity linked components and
parallel-line cases also remain outside the proved scope.

At 19:15 UTC, Runpod completed all 5,941,480 ten-line/eleven-triple cores,
minimum margin four. All sixteen shards completed and matched the independent
coverage counts. The separate retained-extremum audit is running locally.
The twelve-triple row's independent face/DP audit passed all 74 retained words.

A new necessary-condition SAT encoding uses determinant signs, three-term
determinant identities, exact triple-point/support counts, and triangle-face
predicates. Its first consistency test evaluated every one of 980,373 clauses
on the known exact linked 72-triangle arrangement; all passed, with the same
face count as the independent rational geometry engine. On Runpod, CaDiCaL
returned SAT for six simple lines with at least seven triangles and UNSAT for
at least eight. Proof checking and the larger seven-triple/ten-supporting-line
73-triangle query are in progress. No new upper bound follows from a timeout,
and a SAT sign model alone would not be a real line arrangement.

The seven-point/ten-line abstract incidence census completed with 167
isomorphism types. An independent labeled Python enumeration matched all
600,810 systems by profile and verified the full permutation orbits of the
representatives. These are incidence types, not geometric arrangements.

The local-charge SAT encoding reproduces known exact minimum margins eight
and three on fixed wiring cores: SAT at the minimum, UNSAT one lower, with
independently checked DRAT certificates. Its sign-based face predicates and
virtual-leg deletion masks match the separate wiring engine on all 20,000
random test words (320,642 faces). The unrestricted 73-triangle pilot timed
out after 300 seconds and supplies no proof.

An initial projected sign-enumeration prototype misread the signed-literal
value convention of the CaDiCaL API. The independent Python audit immediately
rejected its all-zero sign strings. That prototype's margins are invalid and
marked as such. A two-variable API test established the convention; corrected
runs have separate filenames and require a fresh semantic audit. The direct
SAT queries and earlier wiring enumerations do not use this extraction code.

The five-cycle supported-K4 reduction is now written. Its exact structural
audit passed all 194 qualifying words among 50,000 generated examples and
139 qualifying rational-coordinate examples with clean lines. Independent
face/coordinate checks passed all five retained branch fixtures. This covers
one specified five-cycle subclass, not arbitrary cycle rank five.

The exact third-triple pencil sweep completed 53,614 open cells across 594
pencils around the linked 72 seed, maximum 71. The fixed simple fifteen-line
base has four 72-triangle two-vertex insertions; repeating the third-triple
sweep from all four also gave maximum 71. These are local construction
obstructions, not a universal three-triple upper bound of 71.

For one resulting 71-triangle path-type arrangement, a complete generic
clean-line replacement search checked 244,566 dual-cell representatives.
The complementary dirty-line replacement search checked 25,067 candidates
with exactly three connected triple points. Both maxima were 71. Together
they rule out every single-line improvement within that specified class
from this seed. All 32 retained extrema passed a separate exact verifier,
including a 71-triangle triangle-type example.

The broad sign census was stopped after 27 bounded cases, none exhaustive,
in favor of longer kernel-projected searches on the five incidence types
without private supporting lines. The projection records every shared-edge
presence bit and all six deletion choices at each point; each emitted model
is checked against its independently reconstructed kernel in C++.

At 20:02 UTC, completed research-only Runpod charges posted at
$0.9447800266625563. The current pod remains $0.48/hour; its posted billing
is delayed and partial. The original $10 total authorization remains ample.

## 20:25-20:50 UTC: exact local obstructions and a new cycle-space reduction

All three connected triple-point types now have small-integer 71-triangle
certificates, checked by two exact geometry implementations. Their maxima remain
in {71,72}. Complete one-line neighborhoods of the chosen path, triangle and
collinear seeds have maxima 71. Every candidate was recounted with an independent
consecutive-intersection-order implementation on Runpod; independent Python
coverage counts agree. Counts and scope are in `three_triple_71_constructions.md`.

A Runpod plateau walk now tests successive 71-preserving line changes. It uses
exact coordinates and independently verifies retained candidates, but its
sign-pattern pruning makes it a heuristic global search. It must not be reported
as an exhaustion of all 71 arrangements.

The general outside bend-budget lemma now has a short cycle-space proof:
augment each outside path by its forced closing chords, replace each physical
line forest by its incidence star, then use acyclic intersections with the
chosen core. All 68,047 qualifying selections in 20,000 wiring examples passed
the exact graph-rank checks. This yields a further five-cycle sufficient class:
a rank-two four-point star with the stated virtual directions and degree-two
exterior. Its accounting passed 9,672 qualifying words among 50,000, 39 exact
geometric examples, and 80 retained independent face/coordinate checks.

The compressed collinear-72 SAT run stopped UNKNOWN after 1,190 seconds at its
500 MB compressed-proof cap. Its incomplete proof hash was archived before
discarding it. Two longer discovery runs, SAT- and UNSAT-oriented, are running
without proof output; an UNSAT answer from those would still require a separate
checked proof. No stronger upper bound follows from these experiments so far.

## 20:50-21:15 UTC: projective searches and further conditional extensions

All affine charts of each of the three published 71 seeds were exhausted.
Each fixed projective arrangement has 73 projective triangular faces and affine
maximum 71. Every chart representative passed independent transformed-coordinate
intersection-order counting, and Python independently matched coverage counts.

The first plateau search finished 150 neighborhoods and independently checked
401 new 71 candidates, without finding 72. A second search combines chart changes
with one-line replacements. A separate projective-face objective found 22
distinct high-face candidates, including 78 projective triangles; none had an
affine chart above 71. The 78-face examples had affine maximum 70. Projective
triangle maximization alone is therefore not a reliable proxy for this task.

The three-spare-cycle core lemma generalizes the new rank-five sufficient class.
It passed 1,694 qualifying wiring cases at ranks six/seven and 428 qualifying
exact-coordinate cases, with independent retained-fixture face checks. Its
finite-core and attachment hypotheses remain explicit. It is not a claim that
all rank-six or rank-seven components are covered.

For T>=72 with exactly three linked triple points, the segment identity and
endpoint parity force at least three shared segments in the collinear/path
types and at least four in the triangle type; all have at most six. These cuts
are now included in a further collinear SAT query, with exact face variables.
The known 71 fixture gives exactly 71 faces and four shared edges; the pinned
72 query has an independently checked DRAT proof. This is encoding validation,
not a universal upper-bound proof. The unrestricted strengthened query is running.

## 21:15-21:47 UTC: bounded kernel evidence and stronger necessary conditions

The five seven-point/ten-line no-private-line projected kernel searches finished
their individual time limits after 1,607,087 models in total, all with minimum
charge at least four. None was exhaustive. The ten-line seven-through-ten-triple
searches also remain partial; their minima are observations, not certified lower
bounds. Duplicate independent counting passes for the incomplete seven-triple
shards were stopped after preserving the primary results.

The monotone kernel-cover method now has three variants: coordinatewise dominance,
named slack edges, and a cardinality budget for any newly appearing edges. The
independent checker regenerates every audited cut and computes the margin with
a separate face-mask DP. Initial bounded pilots passed 1,000 and 100 cut checks,
respectively. No full cover has yet closed. An initial manager syntax error in
the budgeted experiment was corrected before its replacement run began; that
failed launch supplied no mathematical evidence.

The strengthened unrestricted collinear sharing query also stopped UNKNOWN.
Its unfinished proof file is not a certificate. Further SAT portfolios and
exact-coordinate plateau/chart searches remain active.

The three-shared-edge equality case now has a precise structural description:
three external legs, one at each triple point, distinct perfect clean closing
lines, all simple far endpoints extreme on their hosts, and exactly two unused
segments on two clean lines. This follows from equality in the endpoint charge
chain; it is not yet a contradiction. Its two incidence cases are being tested
with these necessary conditions encoded explicitly.

Safe internal legs can supply continuation credits as well as external legs.
A direct argument proves distinct simple far endpoints for all safe legs.
Exact checks on 1,304 arrangements covered 2,664 safe legs, including 259 internal
safe legs, and 2,578 safe-tail incidences. The resulting stronger necessary
inequalities are implemented in `three_tail_sat.py`. Five pinned path fixtures
with internal safe legs matched every face, shared-edge, safety, tail and host
count, and every emitted CNF clause. These fixture checks validate the encoding;
they are not a universal exclusion of 72 triangles.

## 21:47-22:09 UTC: local archive and a sharp conditional 71 result

The five slack-cover runs ended with 160,243 checked kernels in total, minimum
observed margin four, all incomplete. The budgeted cover checked 2,560 kernels,
also minimum four and incomplete. Independent samples of 100 cuts per run
passed; these are not full-cut audits or completed coverage certificates.

The combined line/chart plateau search finished 456 neighborhoods and checked
6,601 new candidates independently. The restart from lower-affine-count,
high-projective-face seeds finished 236 neighborhoods and checked 3,364 new
candidates. Neither found 72. Both stopped with nonempty queues and retain
their explicit heuristic limitations.

The original SAT portfolio, the two three-shared equality queries, and the
three external-tail queries all returned UNKNOWN. Safe-internal and pairing
strengthenings are finishing their allotted runs. No stronger universal bound
follows from these solver outcomes.

The safe-tail pairing graph is a union of collinear paths. For three noncollinear
triple points it has at most one edge; for three collinear points at most two.
This gives `m_D>=K-p_max` and a further necessary condition for 72 triangles.
It proves a conditional 71 bound when all shared segments are safe legs with
bounded continuations and s<=4, or s=5 in a noncollinear type. All three exact
71 constructions satisfy the four-leg condition, making that subclass bound
sharp. The unrestricted three-linked maximum remains 71 or 72.

More generally `m_D>=K-t+tau`, where tau is the minimum supporting-line cover
of the triple points. The forest/cover audit passed 1,315 exact arrangements,
including examples with seven, eight, and nine triple points.

Two local cloud archives preserve the completed and bounded kernel searches,
including models, learned blocks, definitions, and executed sources. Their
53,443,383 and 23,688,832 bytes and all 178 manifest members were SHA-256 checked
after retrieval. Unfinished DRAT streams are labeled as non-certificates.

## 22:10-22:21 UTC: final cloud outcomes and local certificate checks

All six safe-tail and pairing-strengthened SAT queries returned UNKNOWN.
The final 5,939,793-byte archive contains 5,970 manifested files. All three
archives and all 6,148 member hashes were verified locally before the last
pod was deleted. Deletion returned 204 and read-back returned 404 by
22:14:37 UTC. Estimated total research spend is about $2.59 of $10; posted
billing at cleanup was $2.105933687684228 and still lagged the final runtime.

Local work continued after cloud cleanup. `safe_tail_bound.py` now produces
the explicit structural upper bound from the forest credit. Its audit passed
1,315 exact arrangements, including seven-, eight-, and nine-triple cases,
and 80 orientation/permutation checks. It certifies 71 for the three sharp
three-linked fixtures and 72 for the known two-linked 72 fixture.

A bounded chart probe found an exact obstruction to asserting universal
nonnegativity of this new sufficient margin: a linked pair plus an isolated
triple has B=-1 and 33 actual triangles. The existing eligible-line correction
handles it. This is a limitation of the simplified certificate, not a
counterexample to the 72 bound or to the safe-tail forest lemma.

The connected-only probe also found B=-1, now with four connected triple points
and 32 triangles. All four safe external legs are terminal in that chart, so
K=0. The previously proved eligible-line repair supplies the missing unit.
This exact obstruction prevents incorrectly promoting the new forest credit
to a universal replacement for the component arguments.

## 22:21-22:28 UTC: final equality refinement

In the three-shared-edge 72 branch, m_D=0 and a terminal external leg force
exactly three triangular sectors at each triple point. Exactly one non-host
ray is unbounded; the point is therefore extreme on exactly one non-host
supporting line. Exhausting all 64 six-sector masks leaves two reflected
patterns. At the middle point of the collinear type, the two private lines
must be the terminal-leg host and the extreme-point line.

The local equality encoder now includes this condition. Seven pinned exact
fixtures, covering all three incidence types, checked all 63 extreme-point
predicates against independent intersection orders. Two stronger CNFs were
generated locally: 137,282 variables/778,557 clauses for collinear incidence,
and 137,287 variables/778,568 clauses for path incidence. Their hashes and
NOT_RUN status are recorded in `analysis/out/seven-hour-final-results.json`.
They were generated after cloud cleanup and must not be confused with the
earlier equality runs that returned UNKNOWN.

## Session close

The requested seven-hour window ended at 22:29:59 UTC on 10 December 2026
(06:29:59 on 11 December in Kuala Lumpur). Research, follow-up implementation,
artifact verification, and cleanup are complete for this window. The general
three-linked maximum remains 71 or 72; the unrestricted sixteen-line problem
is not claimed solved. See `current_status.md` for the final conclusions.
