# Triple-point components with four incidence cycles

Date: 2026-12-11 (Kuala Lumpur). Status: completed written computer-assisted
argument with exact structural audits. Not formally verified or independently
peer reviewed.

For a connected triple-point component of cycle rank beta=4, c=2t-3. Its
required local charge inequality is

    9t-c-3s-a+K = 7t+3-3s-a+K >= 0.                 (1)

The finite premises are the completed cores with at most six triple points on
at most nine supporting lines. Only their zero-or-one-virtual-leg restrictions
are needed below. The continuation and eligible-line assembly are unchanged.

## 1. Dense local configurations

Write G for the actual shared-connector graph. If all six rays at a triple
point are shared, suppressing the simple leg endpoints gives a closing cycle
on its multiple neighbors. Four such neighbors give a five-point core of rank
at least four; five or more give rank at least five and are excluded. Thus
the four-neighbor case is a saturated five-point, seven-line core, handled by
the finite premise and `saturated_core_attachments.md`.

Four consecutive shared connector rays give a five-point core of rank at least
three. If rank four, it is saturated and finite. If rank three, it has eight
lines, and every one-point enlargement on two core lines has six points and
nine lines. The one-extra-cycle lemma therefore applies.

Three alternating connectors with all six rays shared give the four-point,
six-line K4 core of rank three. Its one-point enlargements have five points
and seven lines, so the same lemma applies.

We may henceforth assume maximum connector degree three and at most one shared
leg at each degree-three point.

## 2. Maximum connector degree two

Add the forced closing chord at each noncollinear bend. The physical-line edge
classes are forests of consecutive multiple-point segments, so their incidence
replacement bounds the augmented graph's cycle rank by four.

A four-vertex connector cycle gives a four-point rank-three core, handled by
the one-extra-cycle lemma. A four-bend path on six vertices gives a saturated
six-point, nine-line core, handled by the finite premise.

For every other connector component H use Q_H=7|H|-3s_H-a_H. Straight and
one-bend paths have Q_H>=1, two-bend paths have Q_H>=-1, and three-bend paths
have Q_H>=-3. The latter minimum can occur only on five vertices; on six
vertices the bound improves to -1, and on seven or more it is positive.

A remaining four-bend path has at least seven vertices. On seven vertices at
least one endpoint is adjacent to a bend, improving its leg penalty by two:

    Q_H >= 4*7+3-12-24+2 = -3.

On eight vertices the generic bound is -1 and on nine or more it is positive.
A triangular connector cycle contributes at least three. A connector cycle
of length at least five has at least three bends, with distinct closing chords.
Its cycle rank contribution is b+1, so b=3 here and

    Q_H >= 4|H|-6b >= 2.

The cycle budget is the sum of path bends and cycle contributions. It permits
at most one three/four-bend path, or at most two two-bend paths. The final +3
in (1) pays all their deficits. Isolated two-external-leg points are paid by
their own continuation credits. This proves (1) in the degree-two case.

## 3. Choose a rank-two four-point star

A remaining degree-three point and its three connector neighbors give a
four-point core C of rank at least two. Rank three was handled above, so assume
rank two, with seven supporting lines D. Two cycles remain outside C.

If an outside point X on at least two D-lines has an actual connector to C,
adjoin it. Two D-lines give a five-point rank-three core on eight lines, handled
by the one-extra-cycle lemma and its six-point/nine-line enlargements. Three
D-lines give a saturated five-point rank-four core on seven lines. In both
cases all selected points retain internal connectors. Assume no such X exists.

## 4. A second outside branch gives two finite cores

If an outside point has connector degree three, its center and three neighbors
give another four-point core C'. Rank three has already been handled by the
one-extra-cycle lemma. Otherwise C' has rank two.

If C and C' share at least three point vertices, the outside center has three
connector neighbors in C and lies on at least two D-lines, giving the enlargement
of section 3. If they share exactly two point vertices, their incidence
intersection is acyclic. Rank additivity forces their union to be connected
of rank four. It has six points and nine supporting lines, and is a finite
saturated core.

If they share at most one point, their incidence intersection is acyclic and
the selected union has total rank at least four, hence exactly four. Apply
`two_bicyclic_cores_lemma.md`. Its edge accounting pays for either a common point
or a common line, and for all remaining tree attachments.

Thus we may assume every outside point has connector degree at most two.

## 5. Core attachments are virtual single legs

An outside connector at a core point must be opposite its internal core
connectors. Otherwise adjacent shared rays, or a simple intervening endpoint,
place its outside neighbor on a second D-line, giving section 3's enlargement.
If the intervening endpoint is another outside multiple point, the four-point
star at that core point is a second rank-two core sharing exactly two points
with C; its six-point union is the finite saturated case of section 4.
An intervening core point again supplies an adjacent core/outside pair.

External-to-D legs obey the same opposite-ray rule. Hence at most one virtual
object occurs at each core point, with the usual four-sector deletion effect.
The core inequality is

    29-3J-4v >= 0.                                 (2)

There is one restriction issue here: the seven D-lines may contain an
unselected triple Y on three D-lines. Such a point consumes both remaining
cycles, so there is at most one. Section 3 has already handled a connector
from Y to C. Otherwise `extra_core_triple_lemma.md` supplies (2), with margin
at least four, by a separate complete check of all 770 five-triple/seven-line
cores and all relevant star-preserving deletions. If there is no such Y, the
ordinary four-triple finite premise applies. This distinction is necessary;
the unselected triple cannot simply be ignored in the restricted arrangement.

## 6. Two remaining cycles pay for the outside paths

The hypotheses of `two_cycle_bend_lemma.md` now hold. Outside connector
components are paths and triangles, and their total bend/triangle cost is at
most two. If r points are outside C, the full constant term is 29+7r+2.

For an outside path with r_H vertices, k core attachments, l_H legs, and a_H
external legs, put

    Q_H=7r_H-3(r_H-1+k+l_H)-a_H.

Straight and one-bend paths are paid by their virtual charges as in the
one-extra-cycle lemma. A two-bend path has the following bounds.

* No attachment: Q_H>=-1, paid by the extra constant +2. There can be at most
  one such two-bend path.
* One attachment: r_H>=3. The two bends and free endpoint cost at most eighteen
  in leg penalties, giving Q_H>=4r_H-18. At r_H=3 the free endpoint is adjacent
  to a bend, reducing its penalty by two and giving Q_H>=-4. At r_H>=4 the
  estimate is at least -2. One virtual charge of four pays both cases.
* Two attachments: r_H>=2, and only the two bends contribute leg penalties.
  Thus Q_H>=4r_H-15>=-7, paid by the two virtual charges totaling eight.

Outside triangles contribute at least three. Isolated two-external-leg points
are paid by their continuation credits, unused by (2). Every other contribution
is nonnegative. This proves (1).

## Current audit scope

The checker `analysis/quad_accounting.py` verifies the virtual directions,
outside bend budget, finite-core margins, and exact charge decomposition.
Its two-core branch checks shared edges individually and includes the overlap
correction. Separate exact fixtures cover cores sharing one point and cores
with disjoint point sets.

The current tests include 154,125 saved exploratory words, 30,000 independently
generated words on eleven, thirteen, and fifteen lines, and 2,578 exact
geometric examples. These are structural regression tests, not exhaustive
coverage of all four-cycle components. The universal claim depends on the
written reductions and the completed finite premises. The unrestricted
sixteen-line problem remains outside this scope.

The independently generated words exercised the two-core branch 209 times:
129 with a common point and 80 with disjoint point sets. Every retained branch
fixture also passed independent planar face tracing. The separate extra-core
triple repair checked all 770 seven-line/five-point words and all 10,080
relevant Cartesian choices, with minimum margin four.
