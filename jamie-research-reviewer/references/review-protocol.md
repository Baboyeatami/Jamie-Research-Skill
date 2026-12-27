# Review protocol

Use this for every mode. The mode table in `SKILL.md` selects which stages apply.

## 1. Freeze the materials

Create the review directory and record in `review-state.md`:

- Manuscript path, version label, and hash.
- Supporting artifact paths: dataset, audit, splits, configs, logs, results, predictions, code, environment files, references.
- Mode, assigned seats, target venue, and known constraints.
- Review date and reviewer execution context (which model/agent, and whether seats ran in isolated contexts).

Hash the manuscript before review and before re-review. A changed file starts a new round, not a silent overwrite of the old record.

## 2. Screen

The handling editor completes `screening-report.md`. If the submission is out of scope or not reviewable yet, stop after recording specific missing items. Do not produce technical findings on material you could not read.

## 3. Plan seats

Choose seats by mode. For a `full` review, the panel seats (novelty, domain, methodology, reproducibility, integrity, critical) assess the frozen material without seeing each other's findings. The statistical reviewer and evidence auditor run after the panel. In a single-context run, state in the decision that the seats were not independently isolated.

## 4. Reviewer reports

Each seat writes `reviewer-reports/<seat>.md` in the structure of `templates/reviewer-report.md`:

- What was reviewed and what was unavailable.
- Findings with ID, severity, location, evidence, consequence, and required action.
- Checks performed and their result.
- Overall assessment for this perspective.

A finding must cite a location or artifact. Separate confirmed defects from suspicions. Reviewer opinions without evidence are labeled as such and do not become critical or major findings on their own.

## 5. Statistical and evidence verification

Run `references/statistical-review.md` and `references/claim-audit.md`. The evidence auditor produces `claim-ledger.csv` and `evidence-audit.md`. Coverage must state which parts of the manuscript and which artifacts were inspected, sampled, or unavailable.

## 6. Editorial decision

The editorial synthesizer merges findings and applies `references/decision-criteria.md`. The decision identifies blocking findings and the revision needed. It preserves disagreement between seats and records what evidence would resolve it.

## 7. Revision and re-review

Use `references/re-review-protocol.md`. Only open findings, affected claims, and newly introduced issues need re-checking; a major rewrite may require a new panel review.

## 8. Human authority

Record human expert feedback in `human-feedback.md` if provided. A human may accept, revise, or reject the AI recommendation. Record the human decision and date in `review-state.md`; without it, the status is an AI recommendation, not human-approved review.
