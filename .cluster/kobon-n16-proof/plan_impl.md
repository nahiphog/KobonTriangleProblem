# Implementation plan: proving sh <= 2 at an isolated triple point

## Target
Lemma: at an isolated triple point P, sh <= 2, with sh = 2 only as the two sides of one line through P.
Payoff: t3 = 1 gives S = 221, m = 2 + sh for T = 73; endpoint bound m >= 5 forces sh >= 3, so sh <= 2 closes t3 = 1.

## Subtasks (one subagent each)
1. Proof design (impl_A_proof.md): lemma ladder L1..L4, case split, contradiction mechanisms, finite combinatorial objects, fallback m >= sh + 3.
2. Experiment design (impl_B_compute.md): targeted search for sh = 3 and two-line sh = 2; exact certification; sector-pattern enumeration; pseudocode and success criteria.
3. Adversarial risk (impl_C_risk.md): construct counterexamples numerically; list failure modes of each lemma; alternative routes.
4. Acceptance criteria (impl_D_verify.md): definition of done per lemma, integration with FINAL_REPORT section 7 and the case table, milestones, Lean path.

Dependency: 1 and 2 independent; 3 depends on 1 (attacks it); 4 depends on 1-3 (criteria). All four dispatched in parallel, each writes its own file.
Review item: contradictions between the proof plan and the computational plan; unproven steps disguised as proved.
Delivery item: DELIVERY/Kobon-N16-sh2-implementation-plan.docx.
