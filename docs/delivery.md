# Deliver a change at the requested stopping point

Use [Elephant](../skills/elephant/SKILL.md) with an explicit instruction. These are examples in ordinary language. There is no mode switch or background agent.

| Request | Last permitted outcome |
| --- | --- |
| “Plan the repair. No edits.” | A plan and the check that could disprove it |
| “Implement locally and run the checks.” | A checked working copy |
| “Review this revision. Do not edit or post.” | Findings against that revision |
| “Open a PR and get it ready for my review. Leave it unmerged.” | An open PR with evidence and outstanding decisions |
| “Merge this PR when all required checks and approvals pass.” | A confirmed merge on the authorized revision, or the remaining blocker |

Apply the latest instruction. If the owner withdraws permission after a green build, stop before merging. A question about the diff alone gives no authority to alter the PR. Report queued work as pending.

## Resume

Use [Handoff](../skills/handoff/SKILL.md) and check whether the goal still exists and fits the current base before reusing work. Keep unrelated work and never infer permission from a handoff. A superseded patch can be set aside without closing its issue. If upstream changed the contract, explain the required redesign before replaying the old patch.

## Review only what matters

For a typo, inspect the diff. For consequential changes or mandatory review, give a fresh [reviewer](../skills/review/SKILL.md) the requirements, base, candidate and checks. Keep the author's verdict out of the brief. Verify each finding with a counterexample before editing. Rerun the affected checks. If behavior changed, ask for a focused recheck of the new revision. After one follow-up, report any remaining disagreement and hold the affected release. Use the project's approval rules throughout.

## Observe a PR

The [optional observer](../experiments/README.md) runs outside the model. From the repository root, try the [stale approval example](../experiments/stale.json).

```sh
python experiments/pr_watch.py --snapshot experiments/stale.json --require unit
```

Expect WAIT and exit 1. The check passed, but the latest head lacks a matching approval. For a live PR use `--repo OWNER/REPO --pr NUMBER` in place of `--snapshot experiments/stale.json` and supply each required check name. READY reports evidence at one moment. Confirm the current head, base, permissions and project rules before acting.

The separation of delivery endpoints, focused review and PR observation draws on [tstack](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414). The examples add no permissions and require no particular review bot.
