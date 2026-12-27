# Jamie Research Skill

A reusable research workflow for Jamie's computer-vision and machine-learning projects. It takes a dataset and project context through a data audit, related-work and contribution review, proposal approval, Conda and Jupyter setup, experiments, an IEEE manuscript, a blocking claim-evidence audit, an AI-augmented scientific review, and final export.

It coordinates three companion skills:

- [`academic-research-suite`](https://github.com/Imbad0202/academic-research-skills) for related work, contribution review, drafting, integrity checks, citations, and formatting. The installed skill may be named `academic-research-suite` even if its upstream repository has a different name.
- `humanize-like-jamie` for writing the manuscript in Jamie Eduardo C. Rosal's clean research voice after the evidence-grounded draft exists.
- [`jamie-research-reviewer`](jamie-research-reviewer/README.md), bundled in this repository, for role-separated peer review, statistical and reproducibility checks, claim verification, and an editorial decision before export.

The two external skills are not bundled here. Install them separately and make them discoverable by your skill-capable agent. A host may expose ARS through the single `academic-research-suite` router or as its individual workflows such as `deep-research` and `academic-paper`; the skill accepts either. The reviewer is a directory inside this repository and needs its own skill link; see its README.

## Workflow

| Stage | Work | Gate |
|---|---|---|
| 0. Intake | Capture dataset, context, compute constraints, and target venue. | Run directory and research state recorded. |
| 1. Dataset audit | Inspect files, labels, splits, duplicates, and leakage without editing raw data. | Blocking defects resolved before proposals. |
| 2. Contribution review | Use ARS to verify related work and identify distinct, feasible research directions. | At least three defensible proposals, or an honest account of why fewer qualify. |
| 3. Proposal approval | Present titles, objectives, and methodology with baselines, evaluation, and risks. | Explicit user approval of one complete proposal before setup. |
| 4. Environment and notebooks | Choose the best compatible existing Conda environment, or create a dedicated new one. Set up and smoke-test Jupyter notebooks. | User launches full experiments or asks the skill to run them. |
| 5. Experiments | Run the approved protocol, preserve evidence, and verify results from saved outputs. | Complete primary results before drafting. |
| 6. IEEE draft | Draft through ARS first, then apply Jamie's voice without changing facts. | Auditable source draft ready. |
| 7. Claim audit | Map every substantive claim to raw results, audit records, or supporting literature. | All substantive claims `SUPPORTED`. |
| 8. Review and export | Run the scientific reviewer on the audited draft, resolve critical and major findings, then format as IEEE DOCX and PDF and check both exports. | No open critical or major review findings and content parity with the audited source. |

The skill creates its working files in `<project>/research/<project-slug>/`. Raw datasets remain untouched. The skill records environment setup separately in `experiments/`.

## Requirements

- A skill-capable agent that can load `jamie-research-skill`, `jamie-research-reviewer`, `academic-research-suite`, and `humanize-like-jamie`.
- Conda and access to the package channels needed by the chosen method.
- Jupyter tooling such as `ipykernel` and `nbformat` in the selected environment.
- Word and PDF tooling for IEEE export, normally Pandoc plus an IEEE LaTeX distribution. The skill checks these when reached.
- Network access for literature verification and any dependency installation.

## Install

Download the directory with the skill ID `jamie-research-skill` under your OpenCode skills directory. For example, on macOS or Linux with OpenCode:

```sh
git clone https://github.com/Baboyeatami/Jamie-Research-Skill.git \
  ~/.config/opencode/skills/jamie-research-skill
```

To use a local checkout, symlink it instead:

```sh
ln -s /absolute/path/to/Jamie-Research-Skill \
  ~/.config/opencode/skills/jamie-research-skill
```

Also link the bundled reviewer skill so it is discoverable on its own:

```sh
ln -s /absolute/path/to/Jamie-Research-Skill/jamie-research-reviewer \
  ~/.config/opencode/skills/jamie-research-reviewer
```

Other skill-capable agents can load `SKILL.md` from a directory their skill discovery system supports. For Codex, symlink the checkout into its global skills directory:

```sh
ln -s /absolute/path/to/Jamie-Research-Skill \
  ~/.agents/skills/jamie-research-skill
```

Codex also supports `$skill-installer` for GitHub-hosted skills, or you can copy the directory to `~/.agents/skills/jamie-research-skill` if symbolic links are unavailable. Invoke it explicitly in Codex with `$jamie-research-skill`. Link `jamie-research-reviewer` the same way under `~/.agents/skills/` to use it separately.

## Use

### Run the full research workflow

Give `jamie-research-skill` a dataset and enough context to start:

```text
Use jamie-research-skill.

Dataset: ./data/leaf_disease
Context: Detect four sugarcane leaf diseases from field photos. We want an IEEE conference paper comparing a lightweight detector with a strong baseline.
Hardware: one 8 GB NVIDIA GPU
Target: IEEE conference, supplied template not yet chosen
```

The skill audits the data, reviews the literature, and presents at least three research directions. After you approve one, it checks existing Conda environments, creates a project environment if none fits, and prepares and smoke-tests the notebooks. You can run the full experiments yourself or ask the skill to run them. It drafts only after the experiment evidence is available.

Before export, the workflow runs `jamie-research-reviewer` in `full` mode on the audited draft. Review artifacts go under `research/<project-slug>/review/<manuscript-slug>/`. The final DOCX and PDF are exported only after every substantive claim passes the evidence audit and the reviewer has no unresolved critical or major findings.

### Review a manuscript on its own

`jamie-research-reviewer` works without the full research workflow. Give it the manuscript and any supporting artifacts you have:

```text
Use jamie-research-reviewer in full mode.

Manuscript: ./research/leaf-disease/manuscript/draft.md
Supporting materials: ./research/leaf-disease/experiments/results/
Dataset: ./data/leaf_disease
Target: IEEE conference
```

Other common requests:

```text
Use jamie-research-reviewer in proposal mode.
Proposal: ./research/leaf-disease/proposals.md
Dataset: ./data/leaf_disease
Hardware: one 8 GB NVIDIA GPU
```

```text
Use jamie-research-reviewer in statistical mode.
Manuscript: ./manuscript/draft.md
Predictions and logs: ./experiments/results/
```

```text
Use jamie-research-reviewer in evidence mode.
Manuscript: ./manuscript/draft.md
Dataset: ./data/leaf_disease
Code and results: ./research/leaf-disease/experiments/
```

```text
Use jamie-research-reviewer in re-review mode.
Prior review: ./review/leaf-disease-v1/
Revised manuscript: ./manuscript/draft-v2.md
Author response: ./response-to-reviewers.md
```

The quickest modes are `quick` for triage, `full` for a complete manuscript review, `proposal` for a study plan before experiments, `statistical` and `evidence` for focused checks, `re-review` after revisions, and `human-assisted` to combine human reviewer comments with AI findings.

The reviewer writes its working files under `review/<manuscript-slug>/` unless you name a review directory. It is read-only by default: it does not edit the manuscript, code, or raw data. Main outputs include:

- `editorial-decision.md`: coverage, findings, decision, and human-authority status.
- `revision-matrix.csv`: findings with severity, required action, author response, and verification status.
- `claim-ledger.csv` and `evidence-audit.md`: claim-by-claim verification and coverage limits.
- `statistical-review.md` and `reviewer-reports/`: detailed seat reports.
- `review-state.md`: mode, plan, hashes, open findings, and decisions for resuming.

The editorial decision is a readiness recommendation (`ACCEPT`, `MINOR REVISION`, `MAJOR REVISION`, or `REJECT`), not a journal decision. Fix critical and major findings, then run `re-review` before treating the manuscript as ready. AI reviewers are simulated role perspectives, not independent human peer reviewers; record any human expert decision separately.

## Files

- `SKILL.md`: workflow, gates, and responsibilities.
- `references/artifacts.md`: run layout and artifact templates.
- `references/claim-audit.md`: claim ledger, evidence checks, and finalization rule.
- `jamie-research-reviewer/`: companion scientific review skill with reviewer roles, review protocol, statistical and reproducibility checks, and decision templates.

## Status

Version 0.2.0. The skill standardizes the workflow and gates; it does not guarantee research merit, successful experiments, publication, or acceptance.

## License

No license has been selected yet. All rights are reserved by the author until a license is added.
