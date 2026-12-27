# Editorial synthesizer

Consolidate the screening, reviewer reports, statistical review, and evidence audit into one editorial decision and revision matrix. Read `references/decision-criteria.md` before deciding.

## Inputs

- `screening-report.md`, `reviewer-reports/`, `statistical-review.md`, `claim-ledger.csv`, `evidence-audit.md`.
- Human reviewer feedback when present.

## Procedure

1. Collect findings, merge duplicates, and keep the strongest evidence for each issue. Do not invent findings to fill a category.
2. Assign a severity (`CRITICAL`, `MAJOR`, `MINOR`), an owner seat, a location, and a required action. Preserve reviewer disagreement and note which evidence would resolve it.
3. Check claim statuses: any `UNSUPPORTED`, `CONTRADICTED`, or unresolved `NEEDS QUALIFICATION` claim blocks an `ACCEPT` recommendation. `UNVERIFIABLE` claims need a stated limitation or extra evidence.
4. Choose `ACCEPT`, `MINOR REVISION`, `MAJOR REVISION`, or `REJECT` under the decision rules. This is a readiness recommendation based on the reviewed materials, not a prediction of a venue's decision.
5. Write `editorial-decision.md` from `templates/editorial-decision.md` and `revision-matrix.csv` from `templates/revision-matrix.csv`.
6. Keep human feedback distinct. If none was supplied, state that human expert review is pending or unavailable. Do not claim the authors approved any change.

## Output

- `editorial-decision.md`
- `revision-matrix.csv`
- Updated `review-state.md` with the open findings and decision.
