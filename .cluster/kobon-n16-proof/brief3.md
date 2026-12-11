# Kobon N(16): workstream partition and integrated status

## Why this report

The remaining work on N(16) <= 72 was split into six independent workstreams and dispatched to agents. The agent threads in this environment consistently timed out with zero output, so the proof-critical workstreams were executed in the mainline instead; the computational and SAT workstreams are reported as failed with the prior evidence standing in for them.

## Partition and status

| workstream | task | status |
|---|---|---|
| WS-A | Prove sh <= 2 at an isolated triple point | OPEN (worker timeout; unproven) |
| WS-B | Corrected case table for t3 = 1..6 | DONE in mainline |
| WS-C | The t3 = 6 open case | DONE in mainline (analysis; case remains open) |
| WS-D | Parity lemma with shared segments | DONE in mainline (resolved by restriction) |
| WS-E | Adversarial search for counterexamples | FAILED (worker timeout; prior searches stand) |
| WS-F | SAT encoding feasibility | FAILED (worker timeout; prior audit stands) |

## Results

### WS-B: corrected case table

With S = 224 - 3*t3 and m = S + sh - 3T, and the endpoint count giving m >= (16 - 3*t3)/3:

| t3 | S | m(T=73) | m >= | T=73 excluded if |
|---|---|---|---|---|
| 1 | 221 | 2 + sh | 5 | sh <= 2 |
| 2 | 218 | sh - 1 | 4 | sh <= 4 |
| 3 | 215 | sh - 4 | 3 | sh <= 6 |
| 4 | 212 | sh - 7 | 2 | sh <= 8 |
| 5 | 209 | sh - 10 | 1 | sh <= 10 |
| 6 | 206 | sh - 13 | 0 | no constraint |

So t3 = 1..5 close if sh <= 2*t3. The empirical censuses support exactly these bounds (t3=2: max 4; t3=3: max 5; t3=5: max 8).

### WS-C: the t3 = 6 hole

At t3 = 6, T = 73 requires sh >= 13 and m = sh - 13 <= 1. The endpoint argument fails because six triple points can cover all 16 lines; the parity argument fails on lines through triple points (13 segments, 12 flips). The census found sh = 14 at t3 = 6, so sh >= 13 is not impossible in principle. This case is genuinely open, and the empirical bound sh <= 2*t3 is false here (14 > 12).

### WS-D: parity resolved by restriction

A shared segment lies on a line through a multiple point. Hence a line avoiding all multiple points carries no shared segment and has well-defined signs. On such lines the 2026 lemmas apply: adjacent segments alternate, double endpoints force equal extreme signs, and a perfect line (14 segments, 13 flips) has a single endpoint. This is exactly the domain used by the case table, so the audit's global objection is answered.

## Net proof state

- t3 = 0: proven (BBL, 72).
- t3 = 1: rigorous endpoint lemma and counting; closes if sh <= 2 (empirical, 2935 samples).
- t3 = 2..5: closes if sh <= 2*t3 (empirical).
- t3 >= 6: open; T = 73 would need sh >= 13 and m <= 1 at t3 = 6.
- N(16): 72 <= N(16) <= 74; the upper bound is unproven.

## Next actions

1. WS-A: prove sh <= 2 at an isolated triple point. This is the last gap in t3 = 1 and the most valuable single target.
2. WS-C: attack t3 = 6 near m = 0-1, structurally or by exhaustive search.
3. Only after those, extend to t3 = 2..5 via sh <= 2*t3.
