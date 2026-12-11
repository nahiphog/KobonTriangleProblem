# Components with at most six triple points

For sixteen distinct, pairwise nonparallel real affine lines, suppose every
multiple point is triple and every connected multiple-point incidence
component has at most six points. Then the written component arguments give
at most 72 bounded triangular faces.

Components with at most five points are covered by the earlier analytic and
finite proofs. For a six-point component, let c be its supporting-line count.
Pair counting gives c>=7, since six triple points use eighteen distinct pairs.
Connected incidence gives c<=13. All possibilities are now covered:

| Supporting lines c | Reason |
|---|---|
| 7, 8, 9 | Completed finite catalog in `nine_line_core_catalog.md` |
| 10 | Cycle rank 3: `tricyclic_components_proof.md` |
| 11 | Cycle rank 2: `bicyclic_components_proof.md` |
| 12 | Cycle rank 1: `unicyclic_components_proof.md` |
| 13 | Incidence tree: `tree_components_proof.md` |

Every component has nonnegative local charge, with the stated auxiliary
eligible-line choice in the exceptional tree case. The global eligible-line
inequality gives 3w>=16 for w=224-3T. As w is integral and w=2 modulo 3,
w>=8 and T<=72.

This includes all arrangements with at most six triple points in total, but
also some with more points split among smaller components. The hypotheses
exclude higher multiplicities and parallel lines. The component proofs are
written mathematical/computer-assisted arguments with exact checks, not a
formal proof-assistant development or independent peer review. The unrestricted
sixteen-line problem is not settled by this corollary.
