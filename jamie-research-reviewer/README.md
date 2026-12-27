# Jamie Research Reviewer

An evidence-grounded AI peer-review skill for manuscripts, proposals, and revisions. It follows an editorial process: screening, a role-separated review panel, statistical review, claim-by-claim evidence verification, an editorial decision, and re-review after revision.

It is a companion to `jamie-research-skill` and can also be used on its own with any manuscript. AI reviewers are simulated role perspectives, not independent human peer reviewers. The researcher or a human expert makes the final decision.

## Install

Clone the repository and symlink the reviewer skill into your agent's skills directory:

```sh
ln -s /absolute/path/to/Jamie-Research-Skill/jamie-research-reviewer \
  ~/.config/opencode/skills/jamie-research-reviewer
```

For Codex:

```sh
ln -s /absolute/path/to/Jamie-Research-Skill/jamie-research-reviewer \
  ~/.agents/skills/jamie-research-reviewer
```

The reviewer is a directory inside the Jamie Research Skill repository, so it needs its own link if you installed the parent skill by symlink.

## Use

Start a full review with the manuscript and whatever supporting artifacts you have:

```text
Use jamie-research-reviewer in full mode.

Manuscript: ./research/leaf-disease/manuscript/draft.md
Supporting materials: ./research/leaf-disease/experiments/results/
Dataset: ./data/leaf_disease
Target: IEEE conference
```

Missing artifacts do not block the review; they limit what can be verified, and the report states that coverage limit.

### Modes

| Mode | Input | Use |
|---|---|---|
| `quick` | Manuscript | Fast triage and key issues |
| `full` | Manuscript and available artifacts | Complete review, decision, and revision matrix |
| `proposal` | Proposal or protocol | Identify design weaknesses before experiments |
| `statistical` | Manuscript and results | Check statistics and recompute results from saved predictions |
| `evidence` | Manuscript, dataset, code, results | Verify claims against the underlying artifacts |
| `re-review` | Prior review, revision matrix, revised manuscript | Check whether open findings were resolved and no new issues appeared |
| `human-assisted` | Manuscript and human reviewer comments | Keep human feedback distinct and consolidate it with AI findings |

Examples:

```text
Use jamie-research-reviewer in proposal mode.
Proposal: ./proposals.md
Dataset: ./data/leaf_disease
Hardware: one 8 GB NVIDIA GPU
```

```text
Use jamie-research-reviewer in statistical mode.
Manuscript: ./manuscript/draft.md
Predictions and logs: ./experiments/results/
```

```text
Use jamie-research-reviewer in re-review mode.
Prior review: ./review/leaf-disease-v1/
Revised manuscript: ./manuscript/draft-v2.md
Author response: ./response-to-reviewers.md
```

### What it writes

Unless you name a review directory, artifacts go under `review/<manuscript-slug>/`:

```text
review/<manuscript-slug>/
  review-state.md
  screening-report.md
  reviewer-reports/<seat>.md
  statistical-review.md
  claim-ledger.csv
  evidence-audit.md
  editorial-decision.md
  revision-matrix.csv
  human-feedback.md
```

The reviewer is read-only by default: it does not edit the manuscript, code, or raw data. Read `editorial-decision.md` first, then work through `revision-matrix.csv`. Critical and major findings block an `ACCEPT` recommendation. After revision, run `re-review` mode against the prior review.

If you use the parent `jamie-research-skill`, its Stage 8 runs this reviewer in `full` mode on `manuscript/draft.*` and stores review artifacts under `research/<project-slug>/review/<manuscript-slug>/`.

Optional: if `academic-research-suite` is installed, the reviewer can use it for supplementary reviewer perspectives and citation checks. It remains usable without it, and unavailable checks are marked not run.

## Files

- `SKILL.md`: workflow, gates, and role routing.
- `agents/`: reviewer role contracts.
- `references/`: protocol, claim audit, statistics, reproducibility, decisions, and re-review rules.
- `templates/`: reviewer report, editorial decision, revision matrix, and review state.
- `tests/selfcheck.py`: checks that the skill's files and references are present and consistent.

Run the self-check with:

```sh
python3 jamie-research-reviewer/tests/selfcheck.py
```

## Status

Version 0.1.0. This skill produces a structured review recommendation. It does not guarantee manuscript acceptance or replace independent human review.
