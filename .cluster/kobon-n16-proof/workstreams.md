# Workstreams: Kobon N(16) upper bound — status

## Partition and status
- WS-A (sh<=2 at an isolated triple point): OPEN. Worker timed out; the lemma is unproven. This is
  the last gap in t3=1.
- WS-B (corrected case table): DONE in mainline (worker timed out). File: ws_B_table.md.
  Result: t3=1..5 close if sh <= 2*t3; t3=6 gives no constraint.
- WS-C (t3=6 open case): DONE in mainline. File: ws_C_t3six.md. Result: T=73 needs sh>=13 and
  m=sh-13<=1; the endpoint and parity arguments give nothing; genuinely open.
- WS-D (parity with sharing): DONE in mainline. File: ws_D_parity.md. Result: restrict to lines
  avoiding all multiple points; they carry no shared segments, so the 2026 lemmas apply and a
  perfect such line has a single endpoint. The audit's objection is answered by the restriction.
- WS-E (adversarial search): FAILED (worker timeout, no output). The earlier mainline searches stand:
  one triple point max T=72 with sh=2; two triple points max T=71; incidence census sh<=4 at t3=2.
- WS-F (SAT feasibility): FAILED (worker timeout). Prior audit stands: KobonCNF is a pseudo-line
  construction table model (no triple points); multenum is hard-capped at MAXN=14 by its 64-bit key.

## Net proof state
- t3=0: proven (BBL, 72).
- t3=1: reduced to sh<=2 (empirical: 2935 samples sh in {0,1,2}); the endpoint lemma and the
  counting are rigorous, so this case closes if sh<=2 is proven.
- t3=2..5: reduced to sh<=2*t3 (empirical: max 4, 5, 8); table in ws_B_table.md.
- t3>=6: OPEN. No bound from the endpoint counting; parity gives nothing on lines through triple
  points; T=73 would need sh>=13 and m<=1 at t3=6.
- N(16): 72 <= N(16) <= 74. Upper bound unproven.

## Next actions
1. Prove sh<=2 at an isolated triple point (WS-A) — would close t3=1.
2. Attack t3=6 near m=0-1 (structural or exhaustive search).
3. Only then extend to t3=2..5 via sh<=2*t3.
