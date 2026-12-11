# Completed dense ten-line triple-point cores

These finite computer-assisted results extend the component charge bound to
ten supporting lines with at least eleven triple points. The cases with seven
through ten triple points are not claimed complete.

| Triple points | Complete connected core count | Minimum relaxation margin |
|---|---:|---:|
| 11 | 5,941,480 | 4 |
| 12 | 111,060 | 6 |
| 13 | 0 | not applicable |

No ten-line triple-only arrangement can have fourteen or more triple points.
Each line meets only nine other lines, so it contains at most four triple
points. Counting line/triple incidences gives 3t<=40, hence t<=13.

For eleven and twelve triples, all sixteen Runpod search shards finished.
A separately written JavaScript enumerator matched each shard's visited-node,
total-core, and connected-core counts. The empty thirteen-triple search and
independent count both completed locally, with 28,696,323 visited nodes.

The local relaxation is the same one used in the nine-line catalog:

    9t-c-3J-4a+d+ceil(d/2).

Its geometric justification and exhaustive wiring-word coverage are in
`four_linked_triples_proof.md` and `five_linked_triples_proof.md`. The ten-line
implementation uses wider local-choice columns and an exact canonical cache.
The cache identifies colored incidence graphs of points, single choices,
double choices, and deleted shared edges. It preserves every optimization
choice and cost; it does not approximate geometric configurations or merge
different optimization problems by a numerical hash.

The optimized implementation reproduced the full previously audited
680,688-word eight-line/five-triple histogram. Separate planar-face tracing
and Python optimization agreed on all 120 retained eleven-triple extrema
and all 74 retained twelve-triple extrema. These checks audit implementation;
the coverage claim comes from the completed search and independent counts.

The corresponding component inequalities can be combined with other proved
component cases through the eligible-line assembly to obtain T<=72 for sixteen
lines under its stated hypotheses. This is not an unrestricted upper bound.

Artifacts:

* `analysis/out/runpod-ten-eleven-20261210.json` and its `.audit.json` companion.
* `analysis/out/runpod-ten-twelve-20261210.json` and its `.audit.json` companion.
* `analysis/out/core128-independent-10-13.json`.
* `analysis/out/runpod-extended-executed-sources.json`.
* `analysis/out/runpod-nauty-v2-regression.json`.
