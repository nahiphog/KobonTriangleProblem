# Task plan: Kobon N(16) upper bound — proof status and next step

## Scope
User asks: create an implementation plan based on the latest findings, then execute it.
Latest state (research/kobon16/FINAL_REPORT.md):
- t3=0: BBL gives T<=72.
- t3=1: proven (r=6 => sh=0 => counting contradiction).
- t3=2..5: counting complete; needs sh<=2t3; census supports; extremal T=71 configs have (r,c)=(4,2)+(2/3,0), sh=2.
- t3>=6: excluded.
Remaining gap: prove sh<=4 for t3=2 (or the extremal structure), extend to t3=3..5.

## Subtasks
1. subagent_01.md — Proof attempt: two-triple-point sharing bound (sector/incidence analysis; lemmas + gaps).
2. subagent_02.md — Audit of the proof chain (segment counting, parity, endpoint lemma, r=6=>sh=0, case table); list every unproven step.
3. subagent_03.md — Literature check: arrangements with few triple points, triangle counts, k-sets/sector methods; cite only sources actually opened.
4. subagent_04.md — Independent computational verification: re-run/extend high-T and incidence censuses; check the (4,2)+(2/3,0) claim; exact counts.
5. review.md — Adversarial review of 01-04 (facts, logic, numbers).

## Deliverable
DELIVERY/Kobon-N16-proof-status.docx — proof status, the precise remaining lemma, evidence, and next steps.
