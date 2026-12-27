# Claim-evidence audit

The evidence auditor verifies every substantive claim in the frozen manuscript. This is a blocking input to an `ACCEPT` recommendation.

## What counts as a substantive claim

Statements asserting a fact, result, comparison, method detail, dataset property, literature finding, novelty, causal explanation, generalization, or limitation. Include the title, abstract, body, tables, captions, and conclusion. Skip transitions and headings with no factual content, and record which sections were covered.

## Evidence sources

- **Experiment results:** raw logs, per-sample predictions, evaluator output, split manifests, configs, and run records. A metric summary is not enough to recompute a result.
- **Dataset and protocol facts:** audit records, dataset files, and the approved protocol or recorded user context. Mark the verification level.
- **Literature claims:** a verified paper or official source at a specific page, section, table, or passage. Citation existence is not support. An abstract-only check supports only what the abstract says.
- **Inference and contribution claims:** the design, supported results, and reviewed literature. Check scope and certainty most carefully.

## Ledger columns

`claim-ledger.csv`:

| Column | Content |
|---|---|
| `claim_id` | Stable ID such as `C001`. |
| `location` | Section, table, caption, or figure with enough detail to find the sentence. |
| `exact_claim` | Verbatim claim under review. |
| `claim_type` | Result, dataset, method, literature, novelty, causal, generalization, limitation, or other. |
| `evidence_file` | Path to the raw artifact, record, or source note. |
| `evidence_locator` | Line, page, section, JSON pointer, row, split, run ID, or citation passage. |
| `evidence_quote_or_value` | Short decisive snippet or recomputed value. |
| `strength_limit` | What the evidence does not permit, such as causality or universal superiority. |
| `status` | One of the statuses below. |
| `required_action` | Wording fix, added evidence, removal, or `none`. |
| `recheck_status` | Status after revision; starts `not checked`. |

## Statuses

- `SUPPORTED`: checked against the cited evidence and the wording stays within its limits.
- `NEEDS QUALIFICATION`: a supported core needs a scope, uncertainty, or protocol limit added.
- `UNSUPPORTED`: the evidence does not establish the statement.
- `CONTRADICTED`: the evidence conflicts with the statement.
- `UNVERIFIABLE`: the needed source or artifact is missing or cannot be inspected.

Only `SUPPORTED` passes an unqualified claim. A claim the authors explicitly qualify may pass as `SUPPORTED` when the qualified wording matches the evidence.

## Procedure

1. Freeze the text and record its path and hash in `evidence-audit.md`.
2. Extract claims, including repeats in the abstract and conclusion. Support in one section does not excuse a stronger version elsewhere.
3. Verify each source independently. Recompute prediction-dependent metrics from saved predictions where technically possible; record the command and compare with the reported value. Check counts, units, rounding order, per-class versus macro averaging, and percentage points versus percent.
4. Compare every number across abstract, body, tables, figures, captions, and conclusion.
5. Check citations twice: existence and metadata, then exact support for the sentence from the relevant source passage. If using Academic Research Suite, follow its citation checks; otherwise mark unverified.
6. Apply these limits:
   - A single split or run supports a result on that protocol, not stability across runs or datasets.
   - A difference supports a comparison only when settings and evaluation are described; uncontrolled training budgets do not establish architecture-only superiority.
   - An ablation supports the tested component's contribution, not universal causality.
   - Correlation or observational results do not establish cause.
   - Statistical significance needs an appropriate test, assumptions, and uncertainty. Without it, use descriptive wording and report effect size and variability when available.
   - Accuracy claims need the exact dataset, split, metric definition, and aggregation. Do not call a model state of the art without a defined, exhaustive comparison.
   - Novelty is relative to the verified literature search; avoid first-ever and universal novelty.
   - Never invent ethics approval, data provenance, funding, or disclosures.
7. For each non-`SUPPORTED` row, write the smallest correction or the evidence needed. Put the finding in the revision matrix.
8. After any manuscript edit, re-check changed claims and set `recheck_status`.

## Report

`evidence-audit.md` records the audited version and hashes, artifacts used, counts by claim type and status, extraction coverage, recomputations and differences, citation checks, inaccessible sources, wording changes, and remaining limits.

Do not edit the ledger to make a claim pass. Change the text or obtain real evidence.
