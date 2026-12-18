# Verify one revision

Fetch the target and compare its commit with the PR base. Read the applicable repository and branch rules, required jobs, reviews and conversation policy. Check the current head against the reviewed commit. If the base moved, inspect the new diff and recheck integration. Never treat missing access as an empty policy.

For a policy requiring approval and named checks, run the bundled [observer](../scripts/pr_watch.py) with Python 3.10+ and authenticated GitHub CLI. Use the actual skill directory and repeat `--require` for each exact check name.

```sh
python -B "<skill-dir>/scripts/pr_watch.py" --repo OWNER/REPO --pr 42 --require unit --polls 10 --interval 30
```

Only `WAIT` continues polling. Inspect `REVIEW`, `FIX` and `UPDATE` before retrying. Report missing evidence on `UNKNOWN` or timeout. Read the signal because `MERGED` and `READY` both exit with zero. If the project has no mandatory approval or no named checks, inspect GitHub directly against its actual requirements. Use bounded waits for pending jobs.

Before reporting readiness, confirm the PR is open, current, mergeable, outside draft or WIP, and free of unresolved review requests. Check required jobs and approvals for the current revision. Inspect the live automation state separately. The observer alone cannot establish that no merge is scheduled.

Run the [revision check](../scripts/check_revision.py) with the expected target branch and full commit IDs. Before updating a PR, supply the remote head you inspected. At handoff or before merging, supply the reviewed head.

```sh
python -B "<skill-dir>/scripts/check_revision.py" --repo OWNER/REPO --pr 42 --target main --head HEAD_SHA --base BASE_SHA
```

`MATCH` confirms only an open PR, matching revisions and no scheduled merge at the time of the read. It says nothing about checks or approvals. Block on `UNKNOWN`. Return `CHANGED` to the writer. Report `CLOSED` or `MERGED` and verify the outcome separately.

For Full Stop, require `MATCH` before pushing to an existing PR and again before handoff. On `SCHEDULED`, the PR has auto-merge enabled or is in a merge queue. Pause before pushing and report the risk without changing another person's settings.
