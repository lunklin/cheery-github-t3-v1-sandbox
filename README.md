# GitHub and T3 integration pilot

This isolated repository uses one synthetic batch to exercise authorized issue assignment, independent review, PR monitoring, a real CI failure and repair, and a preview for human acceptance. The [PRD](PRD.md) defines the initial and complete batches.

## Validate the data

Run from the repository root with Python 3.

```sh
python3 tests/check.py --local
python3 tests/check.py --ci
```

The local check validates the JSON fields and the sum. The CI check also compares the result with `fixtures/ci-batch.json`. A mismatch exits with status 1 and prints `CHEERY_CI_EXPECTED=` followed by the trusted full batch.

## Review a pilot delivery

Start with the authorized GitHub issue. Follow its T3 run and thread references to the `ai/issue-<number>` branch and its PR. The `ci-run` PR label requests the `acceptance` job. Later pushes to the labeled PR rerun that job. Check the red run, the repair commit, the independent review and the successful run on the repaired SHA. Open the preview for that SHA and record the acceptance decision in GitHub.

CI uses a read-only repository token and a GitHub-hosted runner. It checks the actual PR head, verifies that the diff is confined to the data file, and runs the test and fixture from the PR's base commit. The preview is the delivery endpoint for this exercise.
