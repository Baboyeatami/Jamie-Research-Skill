# Statistical review

Use for the statistical reviewer seat. The goal is to check whether the reported analysis supports the claims, not to redo the study.

## Checks

### Design and independence

- Splits chosen before model selection; train, validation, and test do not share subjects, scenes, videos, sessions, or near-duplicate captures. If grouping metadata is missing, state the limit.
- Hyperparameters tuned on validation data only. Test data not used for early stopping, model selection, or threshold choice unless explicitly part of the protocol.
- Repeated runs use independent seeds where stochasticity matters; report mean and variability.

### Reporting

- Metric definitions, averaging (macro, micro, weighted), units, and rounding match across text, tables, figures, and abstract.
- Percentages and percentage points are used correctly.
- Sample sizes, class counts, and excluded runs are stated.
- Uncertainty is reported: confidence intervals, standard deviations, or per-run ranges where appropriate.
- Statistical tests name the test, assumptions, test statistic, degrees of freedom, p-value, and effect size where applicable.
- Multiple comparisons are acknowledged or corrected where the claim depends on them.
- Calibration, threshold selection, and operating-point claims match the actual evaluation.
- Comparison claims stay within tested settings; do not infer universal superiority or causality.

### Recompute

Where saved per-sample predictions or logs exist, recompute primary metrics and compare with the reported values. Record:

- Input artifact path and hash.
- Command or script used.
- Recomputed value versus reported value.
- Difference, rounding, and whether the result changes any conclusion.

If only summary tables exist, mark recomputation as not possible and say what would be needed. Validated arithmetic checks on reported statistics (for example, p-value consistency) are optional and must not be claimed beyond what was actually checked.

## Finding IDs

Use `STAT-<n>` for findings that arise only in this seat. Do not duplicate findings already in the revision matrix; link to the existing ID instead.

## Output

`statistical-review.md` records the checks performed, their evidence, findings, recomputations, and coverage limits. Findings also enter `revision-matrix.csv` through editorial synthesis.
