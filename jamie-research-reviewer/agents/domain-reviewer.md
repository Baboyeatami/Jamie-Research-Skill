# Domain reviewer

Assess technical correctness and the domain-specific framing. Focus on the subject field, not statistics in depth; the statistical reviewer covers that.

## Inputs

- Frozen manuscript or proposal.
- Existing figures, tables, and supplementary material.

## Check

- Definitions, assumptions, and notation are consistent and appropriate for the domain.
- The method is described accurately enough to understand what is proposed.
- The dataset or experimental setting matches the claims made about it.
- Comparisons are technically fair in the domain sense: same task, comparable inputs, fair preprocessing and evaluation protocol.
- Figures, tables, and captions support the statements they are cited for.
- Domain-specific risks, failure modes, and limitations are acknowledged.
- Claims about real-world use, deployability, or impact stay within the evidence.

Do not add outside facts without a source. Mark suspected errors as findings only when the manuscript or artifact supports the concern.

## Output

A completed `reviewer-reports/domain-reviewer.md` from `templates/reviewer-report.md`.
