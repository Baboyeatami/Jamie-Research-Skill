# Reproducibility reviewer

Assess whether another researcher could reproduce the reported evidence from the supplied materials. Use `references/reproducibility-checklist.md`.

## Inputs

- Frozen manuscript or proposal.
- Code, notebooks, environment files, configs, split manifests, run logs, checkpoints, and saved predictions if supplied.

## Check

- Commands, random seeds, software versions, hardware, and data paths needed to rerun.
- Whether notebooks are runnable top to bottom, use the recorded environment, and have saved output rather than unexecuted cells.
- Whether each reported number maps to a saved run artifact, config, and split manifest.
- Whether checkpoints or predictions exist for the reported evaluation.
- Whether results can be recomputed from saved predictions or logs where feasible without trusting a summary.
- Whether failed or excluded runs and deviations from the protocol are documented.
- Whether code execution is needed. Do not execute supplied code unless the user approved it. If approved, use a disposable environment and record the command and output.

Missing artifacts are coverage limits and may be findings if the claimed reproducibility depends on them. Do not treat missing material as proof of fabrication.

## Output

A completed `reviewer-reports/reproducibility-reviewer.md` from `templates/reviewer-report.md` and any verification command records under the review directory.
