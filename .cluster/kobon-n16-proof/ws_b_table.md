# WS-B (executed in mainline after worker timeout): corrected case table

Assumptions: 16 lines, t3 triple points, no parallels (p=0; parallels only reduce S), no higher multiplicities.
S = 224 - 3*t3. m = S + sh - 3T.
Perfect lines avoiding all triple points: at least (16 - 3*t3) - q, where q <= m is the number of imperfect lines.
Each such perfect line contributes a single endpoint; distinct perfect lines give distinct single endpoints (a single endpoint is an endpoint of exactly one of its two lines). Each single endpoint is an endpoint of a missing segment. Each missing segment has 2 endpoints. Hence:

    16 - 3*t3 - m  <=  2m     =>     m >= (16 - 3*t3)/3.

| t3 | S | m(T=73) | m(T=74) | m >= | T=73 excluded if | T=74 excluded if |
|---|---|---|---|---|---|---|
| 1 | 221 | 2 + sh | sh - 1 | 5 | sh <= 2 | sh <= 5 |
| 2 | 218 | sh - 1 | sh - 4 | 4 | sh <= 4 | sh <= 7 |
| 3 | 215 | sh - 4 | sh - 7 | 3 | sh <= 6 | sh <= 9 |
| 4 | 212 | sh - 7 | sh - 10 | 2 | sh <= 8 | sh <= 11 |
| 5 | 209 | sh - 10 | sh - 13 | 1 | sh <= 10 | sh <= 13 |
| 6 | 206 | sh - 13 | sh - 16 | 0 | never (no constraint) | never |

Consequences:
- For t3 = 1..5, T = 73 and T = 74 are excluded by the endpoint counting provided sh <= 2*t3. This is exactly the empirical bound from the censuses (t3=2: max 4; t3=3: max 5; t3=5: max 8).
- t3 = 6 is structurally different: 16 - 3*6 = -2, so the endpoint argument gives no lower bound on m. The census at t3=6 found sh=14 and m=1, and T=73 is not excluded by this route. This is the genuine hole.

Notes on the audit's objections:
- Shared-line configurations: if the triple points share lines, the count 16 - 3*t3 is replaced by 16 - |union| >= 16 - 3*t3, so the bound m >= (16-|union|)/3 is at least as strong. The table is therefore conservative.
- Injectivity: distinct perfect lines give distinct single endpoints because a single endpoint is an endpoint of exactly one of the two lines at the vertex; two different perfect lines cannot both be single at the same vertex.
- Sharing on lines through P: a line avoiding all triple points carries no shared segment, so the parity argument applies to it (this is the corrected endpoint lemma's hypothesis).

Status: the case table is correct arithmetic on the endpoint lemma; the load-bearing hypotheses are (i) the corrected endpoint lemma (proved), (ii) sh <= 2*t3 for t3=1..5 (empirical), and (iii) a separate argument for t3>=6 (open).
