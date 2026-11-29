# Synthetic batch acceptance

Show the sample ID, its ordered input values, and their sum in a preview tied to one GitHub Issue, pull request and exact head commit.

## Development and reconciliation

1. The development batch for `T3-SAMPLE-01` contains the two values `[2,3]`. The first candidate must record those values and their sum of `5` in `site/result.json`. Verify the schema and arithmetic locally.
2. The collection window closes with a third value of `7`. The CI fixture captures that full batch. CI compares the candidate with the trusted fixture and records a failure when the new item is missing.
3. Correct the same pull request to carry the complete batch `[2,3,7]`, in order, and the total `12`. Preserve the first failure and the fix commit in the issue history.
4. An independent reviewer examines the exact candidate commit. Present the preview only after CI has accepted that same head SHA and the full batch. Each preview must show the sample ID, the values, the total, and the source SHA.

The committed baseline is an intentionally unfinished record. A routine pilot delivery changes only `site/result.json`. A human decides whether to accept the resulting preview. Merge and production deployment require separate authorization.
