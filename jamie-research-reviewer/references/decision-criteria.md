# Decision criteria

Use these rules in editorial synthesis and re-review.

## Severity

- `CRITICAL`: the defect undermines the validity of a primary result or contribution. Examples: test-set leakage into model selection, a contradicted primary claim, fabricated or impossible evidence, wrong evaluation on the claimed task.
- `MAJOR`: the defect materially weakens a claim but can be fixed with analysis, evidence, or qualified wording. Examples: missing uncertainty for a superiority claim, unfair baseline budget, an unsupported novelty statement, a missing ablation that the contribution depends on.
- `MINOR`: clarity, presentation, reproducibility, or completeness issue that does not change the conclusions by itself. Examples: missing seed, unclear table note, a small wording fix.

Severity reflects effect on the conclusions, not the reviewer's confidence or effort. A reviewer's concern becomes a finding only with a location and evidence or reasoning tied to the material.

## Decision

| Decision | Condition |
|---|---|
| `ACCEPT` | No open critical or major finding. Every substantive claim is `SUPPORTED` or appropriately qualified. Verification coverage is adequate for the claims. |
| `MINOR REVISION` | Only minor findings remain; no critical or major issue blocks the conclusions. |
| `MAJOR REVISION` | At least one major finding, or unverified claims central to the contribution, but the study can be repaired with the available data. |
| `REJECT` | A critical defect cannot be repaired with the current study; the question or evidence is out of scope; or the contribution is not supported by any result the study could produce. |

An open `CRITICAL` finding or a `CONTRADICTED` primary claim blocks `ACCEPT`. `UNVERIFIABLE` claims must be qualified or have the missing artifact supplied before they count as verified.

For `proposal` mode, the analogous recommendation is `READY TO PROCEED`, `REVISE PROPOSAL`, or `STOP AND REDESIGN`. Do not treat a proposal as if it already had results.

## Human authority

AI recommendations are review readiness assessments. A human expert or author may override them; record the decision and rationale in `review-state.md`. If no human feedback was supplied, state `human review: pending` or `not supplied` and do not claim human approval.

## What a decision is not

- Not a prediction of a journal or conference decision.
- Not a guarantee of correctness or publication.
- Not permission to change the study protocol without author confirmation.
- Not evidence of misconduct; unresolved anomalies go to the authors for clarification.
