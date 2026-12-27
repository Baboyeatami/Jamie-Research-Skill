# Claim-evidence audit

Run this audit on `manuscript/draft.*` after drafting and after the `humanize-like-jamie` style pass. It is a blocking gate: final `manuscript.docx` and `manuscript.pdf` are exported only after all substantive claims pass in their current wording.

## What counts as a substantive claim

Audit every statement that asserts a fact, result, comparison, method detail, dataset property, literature finding, novelty, causal explanation, generalization, or limitation. This includes the title, abstract, body, tables, figure captions, and conclusion.

Do not spend ledger rows on transitions or headings with no factual content. State the extraction coverage in the audit report so an omission is visible. When unsure whether a sentence matters, include it.

## Evidence sources

- **Experiment results:** raw logs, per-sample predictions, evaluator output, fixed split manifests, configs, and run records under `experiments/`. A metric summary alone is not enough to recompute a result.
- **Dataset and protocol facts:** the audit record, dataset files or manifests, and `approved-proposal.md`. If a fact came only from the user's context, cite the recorded message or state file and mark its verification level.
- **Literature claims:** a verified paper or official source at a specific page, section, table, or passage. Citation existence is not support. An abstract-only check can support only what the abstract states.
- **Inference and contribution claims:** the tested design plus the supported results and reviewed literature. These require the most care about scope and certainty.

## Ledger

Write `manuscript/claim-ledger.csv` with these columns:

| Column | Content |
|---|---|
| `claim_id` | Stable ID such as `C001`. |
| `location` | Section, table, caption, or figure with enough detail to find the sentence. |
| `exact_claim` | Verbatim claim under review. |
| `claim_type` | Result, dataset, method, literature, novelty, causal, generalization, limitation, or other. |
| `evidence_file` | Path to the raw artifact, record, or source note. |
| `evidence_locator` | Line, page, section, JSON pointer, row, split, run ID, or citation passage. |
| `evidence_quote_or_value` | Short decisive snippet or recomputed value from the source. |
| `strength_limit` | What the evidence does not permit, such as causality or universal superiority. |
| `status` | One of the statuses below. |
| `required_action` | Wording fix, added evidence, removal, or `none`. |
| `recheck_status` | Status after revision; starts as `not checked`. |

Statuses apply to the claim as written:

- `SUPPORTED`: checked against the cited evidence and the wording stays within its limits.
- `NEEDS QUALIFICATION`: a supported core needs a scope, uncertainty, or protocol limit added.
- `UNSUPPORTED`: the evidence does not establish the statement.
- `CONTRADICTED`: the evidence conflicts with the statement.
- `UNVERIFIABLE`: the needed source or artifact is missing or cannot be inspected.

Only `SUPPORTED` passes the final gate.

## Procedure

1. Freeze the text under review and note its path and hash in `evidence-audit.md`.
2. Extract claims into the ledger, including repeated statements in the abstract and conclusion. A claim supported in one section does not excuse a stronger version elsewhere.
3. Verify the evidence source independently. For every experiment metric that depends on predictions, recompute it from saved predictions where technically possible. Record the recomputation command and compare it with the reported value. Check counts, units, rounding order, per-class versus macro averaging, and percentage points versus percent.
4. Compare every number in the abstract, body, tables, figures, captions, and conclusion. Ensure figures and tables are generated from the recorded results, not typed independently.
5. Check citations twice: metadata and existence with `academic-research-suite`, then exact support for the sentence from the relevant source passage.
6. Apply the following limits before deciding a status:
   - A single split or run supports a result on that evaluated protocol, not stability across runs or datasets.
   - A performance difference supports a comparison only when the compared settings and evaluation are described; uncontrolled training budgets do not establish architecture-only superiority.
   - An ablation supports the contribution of a manipulated component under the tested conditions, not a universal causal explanation.
   - A correlation or observational result does not establish cause.
   - Statistical significance requires an appropriate test, assumptions, and uncertainty; without it, use descriptive wording. Report effect size and variability alongside significance when available.
   - Accuracy claims need the exact dataset, split, metric definition, and aggregation. Do not call a model state-of-the-art without a defined, exhaustive comparison.
   - Novelty is claimed only relative to the verified literature search. Prefer wording such as `to the reviewed literature`; avoid `first ever` and universal novelty.
   - A limitation, generalization, or future-work claim must follow from the design and evidence. Never invent an ethics approval, data provenance fact, or funding disclosure.
7. For each non-`SUPPORTED` row, write the smallest correction that makes the wording match the evidence, or name the evidence needed. Send the list to the user. Changes to a contribution, finding, or claim strength require approval and an update to the audit record. After applying approved edits, re-check the exact revised sentence and set `recheck_status`.
8. Re-run the full audit after any content change, including a style edit, and after any new evidence arrives.

## Audit report

`manuscript/evidence-audit.md` must record:

- The text version audited and the artifacts used, with paths and hashes where practical.
- Counts of ledger claims by type and final status, and the extraction-coverage statement.
- Independent recomputations and any differences found.
- Citation checks, exact-support checks, and inaccessible sources.
- Wording changes made, approvals received, and remaining limits on interpretation.
- The final verdict: `PASS` only if every substantive claim is `SUPPORTED`; otherwise `BLOCKED` with the blocking claim IDs.

Do not edit the ledger to make a claim pass. Change the manuscript text or obtain real evidence, then re-audit.

## Finalization gate

After the final formatting pass, check the exported DOCX and PDF against the audited source. They must retain the same claims, values, tables, citations, and qualifiers. Formatting-only changes do not need a new scientific claim audit, but any export discrepancy that changes content sends the work back to the affected ledger rows and requires re-audit before export is final. Unresolved entries mean no final DOCX or PDF; leave a marked draft and the audit report instead.
