# Re-review protocol

Use after the authors revise a reviewed manuscript. The purpose is to verify whether open findings were resolved and whether the changes introduced new problems.

## Inputs

- Prior `editorial-decision.md`, `revision-matrix.csv`, and `claim-ledger.csv`.
- Frozen revised manuscript and changed supporting artifacts.
- Author response or change summary if supplied.

## Procedure

1. Record the revised manuscript path, hash, and round number in `review-state.md`. Keep prior artifacts unchanged.
2. Verify each open finding in the revision matrix:
   - `RESOLVED`: the change and supporting artifact address the finding.
   - `PARTIALLY RESOLVED`: some but not all of the required action was taken.
   - `UNRESOLVED`: no adequate change.
   - `NOT APPLICABLE`: the finding is withdrawn with a recorded reason.
3. Re-check the claims affected by the changes in `claim-ledger.csv`. Do not re-audit unaffected claims unless the text changed.
4. Check for new issues introduced by the revision, including changed numbers, new claims, removed qualifiers, and changed splits or results.
5. Update `revision-matrix.csv` with author response, verification evidence, and status. Record reviewer disagreement if it remains.
6. Issue a new decision under `references/decision-criteria.md`. A major rewrite or new dataset may require a new `full` review rather than a targeted re-review.

## Scope

Targeted re-review checks open findings, changed text, and consequences of those changes. It is not a fresh full review. Say explicitly what was and was not re-checked. If the authors changed the contribution or experimental protocol, reopen the affected stages of `jamie-research-skill` and confirm the change with the user.
