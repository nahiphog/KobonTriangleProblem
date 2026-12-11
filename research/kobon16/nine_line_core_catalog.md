# Triple-point components supported on at most nine lines

Date: 2026-12-11 (Kuala Lumpur). Status: completed finite computer-assisted
argument, with independent enumeration counts and additional geometry audits.
This is not a claim about unrestricted sixteen-line arrangements.

For a connected component with t triple points on c supporting lines, the
finite necessary-condition relaxation is

    9t-c-3J-4a+d+ceil(d/2) >= 0.

Here J is the number of surviving internal shared edges, a is the number of
external shared legs, and d counts opposite external pairs. The geometric
justification, coverage proof for canonical wiring words, and continuation
credit are in `four_linked_triples_proof.md` and `five_linked_triples_proof.md`.
The words include nonstretchable pseudoline cores, which enlarges the class
being bounded. No numerical-coordinate tolerance is used.

The new exhaustive nine-line computations gave:

| Triple points | Connected cores | Minimum margin |
|---|---:|---:|
| 5 | 330,113,934 | 0 |
| 6 | 130,720,986 | 1 |
| 7 | 23,233,770 | 0 |
| 8 | 1,996,776 | 2 |
| 9 | 70,866 | 4 |
| 10 | 240 | 6 |
| 11 | 0 | not applicable |
| 12 | 0 | not applicable |

For t=5 the enumeration also included 612,648 disconnected words, which were
excluded from this component check. Every enumerated core for t=6 through 10
was connected. Each of the 16 shards per nonempty row completed on Runpod.
A separately written JavaScript enumerator reproduced its visited-node count,
total core count, and connected-core count exactly. The C++ relaxation source
was the previously audited source with SHA256

    5576e50ba882da81625c034753c9b3c0f1090470cfca613ecf17bb2bec563c9f.

The t=11 and 12 empty enumerations and their independent counts were completed
locally. The pair-count limit excludes t>12. With four or fewer triple points,
the earlier analytic and finite arguments apply.

For completeness, the additional smaller dense rows are:

| Lines | Triple points | Cores | Minimum margin |
|---|---:|---:|---:|
| 7 | 6 | 28 | 6 |
| 7 | 7 | 0 | not applicable |
| 8 | 6 | 86,080 | 2 |
| 8 | 7 | 3,920 | 4 |
| 8 | 8 or 9 | 0 | not applicable |

All smaller remaining rows are covered by the four/five-point results or the
pair-count limit. Thus every connected triple-point component supported on at
most nine lines has nonnegative component charge. These components can be
combined by the eligible-line assembly theorem to obtain T<=72 for sixteen
lines when every multiple-point component satisfies a proved component case.

## Independent audits and artifacts

The five-point audit checked 1,842 core words, including all 770 seven-line
words, a distributed eight-line sample, and every distinct retained Runpod
extremum. Independent planar face tracing and 23,866,514 direct Cartesian
choices agreed with the Python dynamic program and the C++ results.

For the new six- through ten-point Runpod rows, all 389 distinct retained
extrema passed independent planar face tracing and the Python face-mask DP.
For the smaller choice spaces, an additional 9,675,942 direct Cartesian
choices agreed. This audit samples the relaxation implementation; exhaustive
coverage itself comes from the completed C++ runs, with independent counts.

Artifacts: `analysis/out/runpod-dense-core-20261210.json`,
`analysis/out/dense-core-independent-audit.json`,
`analysis/out/five-core-independent-audit.json`, and
`analysis/out/local-core-catalog/catalog.json`. Exact executed sources are in
`analysis/out/runpod-core-executed-sources.json`.
