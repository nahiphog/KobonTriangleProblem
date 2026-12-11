# Mainline check: sector argument and the sh = 3 configuration

## Correction of a tempting shortcut

At the known T = 72 configuration (best72_tp1.json, unique triple point on lines 0,3,15 at
P = (86/5, -103/15)) there are 4 triangles incident to P: (0,1,15), (0,2,15), (1,3,15), (2,3,15).
The two shared segments are [P, 1∩15] and [P, 2∩15], both on line 15 -- i.e. the two rays of one line,
consistent with the census.

This shows that the naive refinement "r >= 1 incident triangles implies sh <= 2" is INVALID: here
r = 4 and sh = 2. The four incident triangles are exactly the triangles of the two shared segments,
so they do not block those segments. The correct sector count is only sh <= 3: each shared segment
consumes the two sectors adjacent to its host ray, distinct shared segments consume disjoint pairs,
and there are six sectors.

## The sh = 3 case

sh = 3 requires the three sector pairs to partition the six sectors, so the host rays are one ray from
each line (A+, B+, C+, or all three negative rays). The six triangles are then: for each host ray, the
two triangles on either side of the host line. This is a configuration of six lines
(A, B, C, D_A, D_B, D_C) with D_A through a point Q_A on A+, etc.

## Local search

Script: sh3_local.py. Parameterization: A: y = 0, B and C at ±60 degrees through P; D_A, D_B, D_C are
lines through sampled points on the host rays with sampled directions. For each sample, count how many
of the six triangles are empty with respect to the six lines (interior-crossing test, 1e-9 tolerance).

Result: 200,000 random samples; maximum number of empty triangles = 3 (never 4, 5 or 6). A full sh = 3
configuration would require 6/6. This is evidence -- not proof -- that the sh = 3 case is impossible,
and it identifies the precise object a proof must kill: six mutually empty triangles in the
three-host-ray configuration.

Caveat: random sampling is not exhaustive; a targeted optimizer or an exhaustive parameter sweep over
the sector-order types is needed before this can be used as anything more than a screen.
