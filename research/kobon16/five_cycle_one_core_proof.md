# A further five-cycle class: a rank-two star with a degree-two exterior

Date: 2026-12-10. Written computer-assisted reduction, not formally verified or
peer reviewed. The finite premises are the already completed seven-line core
censuses; the new reduction is the argument below.

Let a triple-point component have incidence cycle rank five. Suppose it has a
four-point rank-two core C on seven lines D with these properties:

1. C consists of a point and three of its actual shared-connector neighbors.
2. Every point outside C has connector degree at most two.
3. Every connector leaving C, and every shared leg at C closing outside D, is
   opposite all the internal connectors at its core endpoint. Thus there is
   at most one such virtual object at each core point.
4. If restricting to D retains an extra triple point Y outside C, no connector
   joins Y to C.

Then the component satisfies **9t-c-3s-a+K >= 0**. This is a sufficient class,
not a claim that every rank-five component satisfies these hypotheses.
Together with the existing eligible-line assembly, components in this class
can be included in the 16-line upper bound of 72.

## Core contribution

There are three incidence cycles outside C. A point outside C lying on three
D-lines adds two independent cycles, so at most one such extra point exists.
With no extra point the four-triple/seven-line finite inequality applies. With
one, hypothesis 4 permits the separate `extra_core_triple_lemma.md` premise.
Both give the required bound

    B = 29 - 3J - 4v >= 0,

where J counts actual shared edges whose two faces use only D-lines and v is
the number of virtual objects. Hypothesis 3 gives exactly the four-sector
deletion used by that premise. No double-virtual continuation credit is used.

For r outside points the full constant is 29+7r+3. Each attachment receives
four from the core's virtual charge. A virtual genuine leg costs at most four;
if its closing line is dirty elsewhere, the unused unit is a surplus.

## Outside paths and cycles

Apply `general_outside_bend_budget.md`. Outside path bends, triangular cycles,
and four-cycles have total cost at most three. Longer connector cycles require
at least four and cannot occur. An outside four-cycle is a four-point K4 core
on six lines. It has no attachments and no virtual legs: each point has two
noncollinear internal connectors, and a leg closing outside its six supporting
lines would have to be opposite both, impossible. The completed K4 finite
inequality gives 30-3s_H>=0, so its outside charge is
Q_H=28-3s_H>=-2. It consumes all three spare cycles, and the extra +3 pays it.
We can therefore treat paths and triangles separately below.

For an outside path with r_H points, k attachments, b bends, l legs and a_H
external legs, write

    Q = 7r_H - 3(r_H-1+k+l) - a_H.

A straight degree-two point has no legs. A bend's leg penalty 3l+a_H is at
most six; a free endpoint's penalty is also at most six. A free endpoint
adjacent to a bend has penalty at most four. To see the last restriction,
two legs at the free endpoint force both closing lines through its connector
neighbor, with the simple endpoints between that neighbor and the other
intersections. An additional noncollinear connector at the neighbor must
either pass through one of those simple endpoints or demand the reverse
order on a closing line. Both contradict the required elementary triangles.
This is the same local order exclusion used in the earlier path estimates.

The resulting lower bounds, including the already paid attachment credits,
are:

| Bends b | k=0 | k=1 | k=2 |
|---|---:|---:|---:|
| 0 or 1 | 0 | 0 | 0 |
| 2 | -1 | 0 | 0 |
| 3 | -3 | -2 | -1 |

The k=0,b=0 entry excludes isolated points, treated below. The earlier
straight/one-bend estimates give the first row. For b=3,k=0, r_H>=5; at
r_H=5 both endpoints neighbor bends, giving
Q>=4*5-6*3-9+4=-3, and r_H>=6 gives at least -3 without that improvement.
For k=1, r_H>=4 and
Q+4>=4r_H-6b-2, with a two-unit endpoint improvement at r_H=4; this gives -2.
For k=2, r_H>=3 and Q+8>=4r_H+5-6b>=-1. The two-bend row follows by the
same endpoint argument (or the previous two-spare-cycle proof).

Because the bend budget is three, all path deficits together are at most
three. Triangular connector cycles have Q>=3. Unattached isolated points
have Q>=0 except for two external legs, when Q=-1. Their opposite-leg
continuations give at least d+ceil(d/2) credits for d such points, paying all
these isolated deficits without using a core credit.

Thus the extra constant +3 pays all remaining path deficits. Adding B, the
outside increments, genuine-leg surpluses and continuation credits proves
the asserted component inequality.

## Exact audit

`analysis/penta_one_core_accounting.py` checks the hypotheses, finite core
margin, cycle budget, every path estimate, and exact final charge decomposition.
`analysis/penta_one_core_checks.py` records regression coverage separately
from cases outside these hypotheses. The independent bend-budget audit tests
the graph-rank argument itself; it is not used as a finite premise.
