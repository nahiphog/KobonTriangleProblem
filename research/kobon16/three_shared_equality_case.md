# The three-shared-edge equality case

Assume sixteen pairwise nonparallel affine lines, exactly three linked triple
points, 72 bounded triangular faces, and s=3 shared elementary segments.
The incidence is collinear or path: triangle incidence has s>=4.

There are c=7 dirty lines and m=s-1=2 unused segments. The endpoint inequality
and external-leg bound give

    6 = 3m >= 9-b+m_D+R >= 9-a >= 6.

Every inequality is therefore an equality: b=a=3 and m_D=R=0. All three
shared segments are external legs. Their clean closing lines are distinct,
perfect, and have odd defect count; each has exactly one defect. There are
no connectors or internal legs. If two external legs occurred at one triple
point, their opposite safe-leg pair would force a bounded dirty unused
continuation, contradicting m_D=0. Thus there is exactly one leg at each point.

Each simple far endpoint of a leg is extreme on its dirty host. Otherwise
the safe-leg continuation lemma again gives an unused dirty segment. Hence
all other intersections on that host lie strictly on the triple point's side
of the clean closing line.

The endpoint proof also has an exact slack decomposition. Write q for the
number of imperfect clean lines and C for the set of single endpoints of
perfect clean lines. Then

    3m-(16-c-b+m_D+R)
      = (m-m_D-q) + (|C|-(16-c-q-b)) + (2m-R-|C|).

All three terms are nonnegative. In this equality case q=2 and |C|=4.
The two imperfect clean lines each have precisely one unused segment. The
four even-defect perfect clean lines each have precisely one single endpoint;
the three odd-defect perfect clean lines have none. Every endpoint incidence
of the two unused segments is charged, once, by one of those four single
endpoints. These are necessary conditions, not a contradiction.

`analysis/three_shared_equality_sat.py` adds the external-leg, point, closing-line,
and extreme-host conditions to the necessary determinant-sign model. The
extreme-host condition uses the signs of the closing line evaluated at each
host intersection. SAT would still require a straight-line realization;
an unfinished solver run proves no exclusion.

## Forced extreme triple points on the other supporting lines

There is a further necessary local condition. At each triple point label the
unique external leg's ray 0 and the six sectors cyclically. Sectors 5 and 0
are triangular. Sectors 1 and 4 cannot be triangular, since either would
create an additional shared ray. The opposite host ray 3 is bounded: the
leg's far endpoint is extreme on its host, but that host has at least twelve
distinct vertices, so vertices remain on the other side of the triple point.
Because m_D=0, ray 3 belongs to a triangle. Exactly one of sectors 2 and 3
is therefore triangular; both would make ray 3 shared.

The point has exactly three triangular sectors. Exactly one of rays 2 and 4
has neither adjacent sector triangular. It must be unbounded, since a bounded
unused dirty segment would contradict m_D=0. All five other rays are bounded
and used. Thus the triple point is extreme on exactly one of its two non-host
supporting lines, and interior on the host and the remaining line.

For the collinear type, the middle triple point is interior on the common
line. That common line cannot be its terminal-leg host either, since other
triple points lie in both directions. Its two private lines must consequently
be the external-leg host and the line on which the triple point is extreme.

`analysis/three_shared_sector_audit.py` exhausts all 64 sector masks under the
stated premises and leaves exactly the two reflected patterns. This gives a
smaller future equality search; it is not yet a contradiction. In particular,
an interior dirty line with one or three triple points does not automatically
inherit the clean-line endpoint parity conclusion, because its number of
distinct vertices has different parity.

This last condition is now implemented in the local equality encoder through
`triple_extreme_sat.py`. Seven pinned exact fixtures checked all 63 extreme-point
predicates against independent intersection orders. The cloud equality runs
preceded this strengthening and returned UNKNOWN; the newly generated local
queries have not yet been solved. Their CNFs and metadata are
`analysis/out/next-equality-{collinear,path}.*`.
