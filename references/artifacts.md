# Artifact templates

Use these as minimal contents, not as extra research steps. Store all paths in the run directory.

## Suggested layout

```text
research/<project-slug>/
  research-state.md
  audit/
    audit.py                 # or the exact audit command/script used
    summary.json
    report.md
  literature/
    sources.md
    synthesis.md
  proposals.md
  approved-proposal.md
  experiments/
    environment.md
    environment.yml
    environment-lock.*
    README.md
    notebooks/
    results/
      runs/<run-id>/
      results-summary.md
    figures/
  manuscript/
    draft.md                # or draft.tex
    references.bib
    figure-scripts/
    claim-ledger.csv
    evidence-audit.md
    manuscript.docx
    manuscript.pdf
  review/
    <manuscript-slug>/      # jamie-research-reviewer artifacts
      review-state.md
      editorial-decision.md
      revision-matrix.csv
```

The schema is intentionally flexible for the data modality. Keep original raw data where it is and record its path; never move or edit it as part of an audit.

## `research-state.md`

```markdown
# Research State

- Project:
- Stage:
- Updated:
- Run directory:
- Dataset path(s):
- Target venue and format:
- Authors or placeholders:

## Context and constraints

## Artifacts
| Artifact | Path | Status |
|---|---|---|

## Approval record
- Proposal ID:
- Exact approved title:
- Objectives and methodology version:
- User selection or changes:
- Date:

## Environment
- Chosen environment and path:
- Reused or created:
- Selection reason:
- Verification artifact:

## Open blockers and decisions

## Completed gates
```

Status values for stages: `pending`, `in progress`, `blocked`, `passed`, `finalized`. A stage is not passed because a file was created; its required content and gate must be checked.

## Dataset audit report

Record the dataset path, audit date, script or commands, file counts, and coverage. Include checks run, errors, warnings, counts by class and split, duplicate findings, leakage findings, limitations, and one verdict.

`summary.json` should carry the machine-readable counts and findings that later claims cite. Include paths and the audit command so the report is reproducible.

## Proposal entry

```markdown
## Proposal <ID>: <working title>

- Contribution:
- Research question:
- Hypothesis and falsifying result:
- General objective:
- Specific objectives:
- Related work and gap:
- Dataset and split plan:
- Method:
- Baselines and controls:
- Ablations:
- Metrics and statistical analysis:
- Compute and environment needs:
- Feasibility, risks, and ethics:
- Expected evidence boundary:
- Merit rationale:
```

Each candidate must be a distinct contribution, not a title variant of the same study. Keep the merit claim tied to a reviewed gap and a feasible test on this dataset.

## Approved proposal

Copy the selected proposal into `approved-proposal.md`. Add the selected proposal ID, exact title, approval date, user's approval wording or paraphrase, and any approved changes. If a later change alters objectives, methodology, or scope, record the change and the new confirmation instead of overwriting the approval history.

## Environment and experiment handoff

In `experiments/environment.md` record:

- Requirements derived from the approved proposal.
- Candidate environments inspected and the checks each passed or failed.
- Why the chosen environment is the best fit, or why none fit.
- For a new environment: Python version, dependency rationale, creation command, and verification output.
- Kernel name and display name.
- Hardware and accelerator check.
- How to launch the notebooks and run the experiments.

In `experiments/README.md` give exact run commands, expected inputs and outputs, estimated compute where known, and the path pattern for each run.

## Run record

Each run directory must support the numbers reported in the paper:

- Run ID, date, and purpose or experiment condition.
- Environment file or lock, Python and key package versions, and hardware used.
- Command, config, seed, and split manifest ID or hash.
- Raw log and checkpoint or prediction paths, as applicable.
- Metrics produced by the evaluator and per-sample predictions needed to recompute them.
- Status: complete, failed, or excluded, with the reason.

Store summaries for humans; never replace raw artifacts with a summary alone.

## Claim ledger and audit

Column names and review rules are in `claim-audit.md`. Keep cited locations exact enough for another reviewer to reopen and check them.
