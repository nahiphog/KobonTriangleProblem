# Attaching trees to a cycle-saturated core

Status: written reduction lemma; its finite premise must be verified for the
chosen core. Exact structural regression checks are recorded separately.

Consider a connected component of triple points. Let C be a nonempty subset of
its points, and let D be all lines incident with C. Assume:

1. The incidence graph on C and D is connected and has the same cycle rank
   beta as the full component.
2. Every point of C has an actual shared connector to another point of C.
3. The arrangement restricted to D satisfies the finite core inequality
   9|C|-|D|-3J-4v >= 0 for every choice of zero or one virtual external leg
   at each core point. Here J counts surviving shared core edges and each
   chosen ray destroys its four incident sectors, as in the finite verifier.

Then the full component satisfies 9t-c-3s-a+K >= 0, where a counts shared
legs closing outside the full component and K is the usual continuation credit.

## Incidence structure

Adding the rest of the component to its core adds no cycles. Consequently it
adds trees attached at single existing line vertices. In particular no outside
point lies on two D-lines, and restricting to D introduces no extra triple point.
Writing r=t-|C|, cycle-rank equality gives c-|D|=2r, so the difference in
the constant term 9t-c is exactly 7r.

An outside point cannot be a noncollinear shared-connector bend: its two
neighbors and the closing line forced by the triangular sectors would give an
incidence cycle outside the core. The same excludes higher connector degrees.
Thus outside connector components are straight paths or isolated points.

A connector from a core point to an outside point must be opposite every
connector from that core point to another core point. Otherwise the local
closing-line rule forces the outside point onto a second D-line (or forces an
additional outside incidence cycle). This is impossible. The same rule makes
a shared leg closing outside D opposite every internal core connector.

At most one of these objects occurs at any core point: its internal connector
exists by assumption 2; there is only one opposite ray; and if that ray carries
a connector, the two opposite connectors exclude additional shared legs.

## Virtual choices and exact charge accounting

Replace each shared leg at C closing outside D, and each connector from C to
an outside point, by a virtual external leg at its core ray. For an outside
connector, the two lines through the outside triple point cut the adjacent
core rays before their first core vertices. This destroys the same four core
sectors as the corresponding external-leg choice. An actual shared edge whose
two faces use only D-lines survives these deletions. Hence assumption 3 bounds
the core contribution, including a charge of four for every virtual object.

A genuine leg costs at most four in the full charge: three for sharing, and
one if its closing line is external to the whole component. Replacing it by
the virtual cost is therefore conservative.

For a straight outside path with r>=1 vertices, let k be its number of
connectors to C. Its endpoints give k<=2. Let a_H count external legs on
these outside vertices, and let l_H count all their shared legs. Its actual
increment is

    Q_H = 7r - 3(r-1+k+l_H) - a_H.

For k=1 only the free endpoint can have legs. Its penalty 3l+a is at most six:
two legs beside one connector must both close internally; a single leg costs
at most four. Thus Q_H>=4r-6>=-2, whereas the core has already paid four.
For k=2 every outside vertex has opposite connectors and no legs, giving
Q_H=4r-3>=1, whereas the core has already paid eight. Allowing this case makes
the estimate independent of whether a particular core geometry permits it.
For k=0 and r>=2 the ordinary straight-path lemma gives Q_H>=1.

An unattached isolated point has Q_H>=0 unless it has two external shared
legs; then Q_H=-1. For d such isolated points, their opposite-leg continuations
give at least d+ceil(d/2) credits. These credits are not used by the core
premise, which permits no double virtual choices. They offset all negative
outside contributions.

Adding the core inequality and these increments proves the assertion. This
lemma does not assert that every component has such a core. In particular,
assumption 2 is essential to this argument; isolated core points could require
more than one virtual choice, with different continuation accounting.
