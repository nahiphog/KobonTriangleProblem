# A selected four-point star with an additional triple on its core lines

Status: completed exact finite check, used to repair the four-cycle proof.

Let C be four triple points forming an actual shared-connector star. Their
seven supporting lines D have incidence rank two on C. In a full rank-four
component, restriction to D can contain one additional triple point Y, since
putting Y on three D-lines adds two cycles. The ordinary four-point core
enumeration cannot be applied to that restriction without an extra argument.

Suppose Y has no actual shared connector to C; otherwise the five-point
enlargement is already handled. Let J count actual shared edges incident with
C whose two faces use only D-lines, and v virtual outside objects at C. Then
the exact finite check proves the stronger inequality

    29-3J-4v >= 4.

## Complete finite relaxation

Enumerate all 770 seven-line/five-triple cores, using the previously completed
and independently matched canonical-word list. For each omitted point Y and
remaining set C, require that C uses all seven lines and is connected. Choose
every possible center whose three shared core connectors join all other C
points. Preserve both faces of these three star edges.

Any core shared connector from C to Y must be absent in the full arrangement.
For each such edge, allow deletion of either adjacent face. Take every product
of those choices, rejecting one that deletes a preserved star face. This is a
necessary-condition relaxation: actual added lines may delete more faces,
which only lowers the surviving internal shared-edge count.

At each selected point of C, allow no virtual leg or one on any of its six
rays. A virtual leg deletes its four incident core sectors. Reject choices
that delete a preserved star face. Count surviving shared edges incident with
C, excluding the forbidden C-Y connectors, and evaluate 29-3J-4v.

Every actual arrangement under the hypotheses supplies one of these choices.
The star faces survive, every absent C-Y connector loses at least one face,
and each virtual object causes the stated four-sector deletion. Other face
deletions may safely be omitted when obtaining an upper bound on J.

## Result and audit artifacts

`analysis/extra_core_triple_check.py` enumerated all choices directly, without
dynamic programming or a signature cache. It checked:

* all 770 core words;
* 1,204 selected star configurations, of which 1,078 permit the required
  C-Y absences while preserving the star;
* all 10,080 surviving Cartesian deletion/virtual-leg combinations.

The minimum margin is four. Of the feasible selected stars, 224 have minimum
four and 854 have minimum five. The complete result and a worst witness are
in `analysis/out/extra-core-triple-check.json`.

The underlying 770-word list already passed the independent pair-mask coverage
check and independent planar face audit in the five-point proof. The new
calculation checks the extra restriction specific to this lemma.

Thus the four-point inequality used in the rank-four proof remains valid even
when its selected seven lines contain an unselected triple. This repair does
not assert that the unselected point has an internal connector, and does not
apply the saturated-core lemma to an isolated core point.
