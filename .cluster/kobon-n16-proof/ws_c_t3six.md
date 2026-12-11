# WS-C (mainline): the t3 = 6 open case

Setup: 16 lines, t3 = 6 triple points, no parallels. S = 224 - 18 = 206.
m = S + sh - 3T. For T = 73: m = sh - 13; for T = 74: m = sh - 16.

Consequences:
- T = 73 requires sh >= 13 and m = sh - 13 <= 1 (since near-maximal arrangements have few missing segments).
- T = 74 requires sh >= 16 and m = sh - 16 <= 0, i.e. sh >= 16 and all segments used.

Why the endpoint argument fails here: it needs perfect lines avoiding all triple points. With six
triple points (18 line incidences among 16 lines), the union of the three lines through each point can
cover all 16 lines. Even when some line avoids all six, the count 16 - |union| can be 0 or 1, so the
inequality (perfect lines) <= 2m gives no useful lower bound on m.

Why the parity argument fails on the remaining lines: a line through exactly one triple point has 13
segments and 12 sign flips (even), so a perfect such line can have two double endpoints without
contradiction; a line through several triple points has still fewer flips. There is no forced single
endpoint.

Census data: at t3 = 6 the maximum observed total sharing was sh = 14 (one sample in 462), with
t3 = 6; but that sample was a low-T random configuration (T around 50), where m is large, not 1.
The census therefore does not exhibit a T = 73 configuration; it only shows that sh >= 13 is not
impossible in principle.

Status: t3 = 6 (and by extension t3 >= 6) is a genuine hole. Closing it requires either
(a) a structural argument bounding sh for t3 >= 6 below the threshold (sh < 13 for T = 73), or
(b) an exhaustive search over the t3 = 6 stratum near m = 0-1, or
(c) a different global inequality that does not rely on lines avoiding the triple points.

The empirical bound sh <= 2*t3 is false at t3 = 6 (14 > 12), so it cannot be used here.
