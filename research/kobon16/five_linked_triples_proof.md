# Five connected triple points: a 72 upper bound

Date: 2026-12-11 (Kuala Lumpur). Status: written computer-assisted proof with
independent exact checks; not formalized or independently peer reviewed.

## Theorem and component form

Sixteen distinct, pairwise nonparallel real affine lines have at most 72 bounded
triangular faces if their only multiple points are five connected triple points.
More generally, the five-point component has a nonnegative local charge and can
be combined with the other component types in `tree_components_proof.md`.

Let c be its supporting-line count. Connected incidence gives c<=11. Also c>=7:
six lines have only 15 pairs, and five triple points would consume all of them.
Each of those six lines would then meet its five other lines in groups of two,
which is impossible. Thus c is 7,8,9,10, or 11.

The general component target is

    45-c-3s-a+K >= 0.

For c=11 the incidence graph is a tree; for c=10 it is unicyclic. Their analytic
proofs are in the corresponding component notes. For c=7,8,9 use the finite core
relaxation below. The c=9 case is also covered by the bicyclic-component proof,
which uses only the earlier four-point finite premise.

## Finite core inequality

Delete all lines outside the component. Internal shared edges survive from this
core. At each of its five triple points permit no external leg, one on any ray,
or two on opposite rays. An external leg destroys the four core sectors incident
to its three-ray closing block. Let a count the chosen legs, d opposite pairs,
and J core shared edges whose adjacent triangles survive. The continuation bound
gives K>=d+ceil(d/2), so it suffices to verify

    45-c-3J-4a+d+ceil(d/2) >= 0.                 (1)

The coverage and geometric justification are the same as in
`four_linked_triples_proof.md`, with five triple crossings rather than four.

| Core lines | Connected cores | Minimum of (1) |
|---|---:|---:|
| 7 | 770 | 3 |
| 8 | 680,688 | 0 |
| 9 | 330,113,934 | 0 |

For seven and eight lines every enumerated core is connected. For nine lines,
330,726,582 cores were enumerated in total; 612,648 disconnected cores were
excluded from this connected-component check. They are handled by component
assembly, not by an unsupported extension of the single-core relaxation.

The normalized word-stream SHA256 values for the small exhaustive lists are

    c=7: b5f23059d7e53da78d28af28f72385cea3266a435ea1673d537887758d354617
    c=8: d99f6ae8cad066522a02bc0a0612f87e77a6b8075a1beff7139b0b7d4cf82860

## Independent computations

The Python face-mask dynamic program checked every seven/eight-line core.
The separately implemented C++ program uses destroyed shared-edge masks:
destroying either adjacent triangle destroys that edge. It reproduces the
complete Python margin histograms. Its cache keys retain the full incidence of
local choices with shared edges, modulo edge renumbering; no heuristic graph
merge is used.

The nine-line computation ran on Runpod in 16 disjoint prefix shards. Every shard
completed, and its minimum was zero. The exact executed C++ source has SHA256

    5576e50ba882da81625c034753c9b3c0f1090470cfca613ecf17bb2bec563c9f.

An independent JavaScript enumerator tracks unused pair masks rather than
ascending permutations. It reproduced each shard's visited-node count, total
core count, and connected-core count exactly. The source and full shard results
are preserved in `analysis/out/runpod-core-executed-sources.json`,
`runpod-five-core-20261210.json`, and
`runpod-five-core-independent-20261210.json`.

This was exhaustive enumeration, not a random search. The earlier 124-million
candidate geometric experiment was a separate regression search.

## Conclusion and limits

All five supporting-line counts give a nonnegative component charge. The global
eligible-line inequality yields 3w>=16, where w=224-3T. Since w is integral and
congruent to 2 modulo 3, w>=8 and T<=72.

This does not show that the bound is attained with five triple points, nor does
it settle the unrestricted sixteen-line problem. The exact two-linked-point
72-triangle example still rules out an unrestricted improvement to 71 for linked
arrangements as a whole.
