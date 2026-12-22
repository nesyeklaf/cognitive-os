# Deliver a change at the requested stopping point

Tell [Elephant](../skills/elephant/SKILL.md) in plain language where to stop. These examples use pull requests (PRs) and require no special mode.

| Request | Last permitted outcome |
| --- | --- |
| "Plan the repair. No edits." | A plan and the check that could disprove it |
| "Implement locally and run the checks." | A checked working copy |
| "Review this revision. Do not edit or post." | Findings against that revision |
| "Open a PR and get it ready for my review. Leave it unmerged." | An open PR with evidence and outstanding decisions |
| "Merge this PR when all required checks and approvals pass." | A confirmed merge on the authorized revision, or the remaining blocker |

Follow the latest instruction. If the owner withdraws permission after a green build, stop before merging. A question about the diff alone gives no authority to alter the PR. Report queued work as pending.

## Resume

Read the [handoff](../skills/handoff/SKILL.md), then check the current base. If upstream already fixed the problem, set the patch aside and leave the issue open unless asked to close it. If the contract changed, explain what needs to change before reusing the patch. Preserve unrelated edits. A handoff grants no permissions.

## Review only what matters

For a typo, inspect the diff. For consequential changes or mandatory review, give an independent [reviewer](../skills/review/SKILL.md) the requirements, base revision, proposed change and checks. Leave out the author's verdict.

Reproduce each reported problem before editing. Rerun the affected checks. If behavior changed, ask the reviewer to check that change on the new revision. After one follow-up, report any remaining disagreement and hold the affected release. Follow the project's approval rules throughout.

## Observe a PR

The [optional observer](../experiments/README.md) runs outside the model. From the repository root, try the [stale approval example](../experiments/stale.json).

```sh
python experiments/pr_watch.py --snapshot experiments/stale.json --require unit
```

Expect the observer to print `WAIT` and exit with code 1. The unit check passed, but the approval covers an older commit. For a [live PR](../experiments/README.md#watch-one-pull-request), name every required check. Even if the observer prints `READY`, confirm the current head, base, permissions and project rules before acting.

The distinction between where to stop, what to review and how to monitor a PR draws on [tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414). The examples add no permissions and require no particular review bot.
