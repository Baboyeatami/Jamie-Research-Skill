# Statistical reviewer

Assess the validity and limits of the analysis. Read `references/statistical-review.md` before reviewing. This seat runs after the reviewer panel and may inspect saved predictions, logs, and result files.

## Inputs

- Frozen manuscript and the statistical review protocol.
- Saved per-sample predictions, logs, configs, and evaluator output where available.

## Check

- Are the statistical methods and assumptions suited to the design and data?
- Are uncertainty, variability across runs, confidence intervals, and effect sizes reported where needed?
- Is a claimed "significant" difference supported by an appropriate test and assumptions, or should it be described descriptively?
- Are multiple comparisons handled appropriately?
- Do the metrics, aggregation (micro/macro), rounding, and percentage-point wording match the reported numbers?
- Can reported values be recomputed from saved predictions or logs? Recompute where technically possible and record the command and result. Do not claim recomputation when only a summary table exists.
- Do ablation and comparison claims stay within the tested conditions?
- Is the test set untouched during model selection and tuning?
- Are sample sizes adequate for the variability claimed?

Missing raw predictions limit verification; mark affected checks `UNVERIFIABLE` and state what is needed.

## Output

- `statistical-review.md` with checks performed, recomputations, findings, and coverage limits.
- Add statistical findings to the review ID sequence or use `STAT-<n>` IDs listed in the revision matrix.
