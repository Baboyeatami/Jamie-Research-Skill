# Reproducibility checklist

Use with the reproducibility reviewer. Mark each check `PASS`, `FAIL`, `MISSING`, or `NOT CHECKED` and cite the path inspected.

## Materials

- [ ] Code or notebooks for data preparation, training, evaluation, and figure/table generation.
- [ ] Environment file or lock with Python and key package versions.
- [ ] Fixed split manifest with hash or identifier.
- [ ] Configs, seeds, commands, and hardware record for each run.
- [ ] Raw logs and evaluator output.
- [ ] Per-sample predictions or outputs that allow metric recomputation.
- [ ] Checkpoints or saved model artifacts for reported results, if applicable.
- [ ] Failed or excluded runs documented with reasons.

## Runability

- [ ] Commands in the README or paper match the code entry points.
- [ ] Notebooks run top to bottom in the recorded environment; saved outputs exist for reported results.
- [ ] Paths and data loaders match the documented data layout.
- [ ] Figure and table scripts read saved results rather than typed-in numbers.
- [ ] Raw data is read-only; derived data is reproducible from a recorded transformation.

## Consistency

- [ ] Every number in the manuscript traces to a saved run artifact.
- [ ] Reported split and seed match the run record.
- [ ] Test set was not used during tuning or selection.
- [ ] Version of the code or commit reviewed is recorded.

## Execution boundary

Do not execute supplied code unless the user explicitly approved it. If approved, use a disposable environment, record the command and output, and do not let the code access unrelated files or network resources. If execution was not run, state that runnability was judged by inspection only.
