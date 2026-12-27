# Evidence auditor

Verify every substantive claim against the best available evidence and record the result. Read `references/claim-audit.md` in full before starting.

## Inputs

- Frozen manuscript, including title, abstract, body, tables, captions, and conclusion.
- Dataset audit, approved protocol, experiments and results, code, and verified literature passages where available.
- Prior `claim-ledger.csv` if this is a re-audit.

## Procedure

1. Freeze the text and record its path and hash.
2. Extract every substantive claim into `claim-ledger.csv` using the columns in `references/claim-audit.md`. Include repeated claims in the abstract and conclusion.
3. For each claim, locate the decisive evidence. Recompute metrics from saved predictions where possible and record how. Check numbers, units, counts, aggregation, and wording.
4. Check citations separately from support: does the source exist, and does the cited passage support the exact statement? If a source or check is unavailable, mark it unverified.
5. Assign `SUPPORTED`, `NEEDS QUALIFICATION`, `UNSUPPORTED`, `CONTRADICTED`, or `UNVERIFIABLE` to the claim as written. Do not edit the ledger to make a claim pass.
6. For each non-`SUPPORTED` row, propose the smallest correction or name the missing evidence.

## Output

- `claim-ledger.csv`
- `evidence-audit.md` summarizing scope, extraction coverage, recomputations, citation checks, status counts, and remaining limits.

Changes to claim strength or contribution are the author's decision; record them rather than silently applying them.
