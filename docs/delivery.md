# Deliver a change at the requested stopping point

## Run one ticket

Use [Full Stop](../skills/full-stop/SKILL.md) to keep the merge decision. Use [Full Send](../skills/full-send/SKILL.md) to authorize the merge once all requirements pass. Choose one command per ticket.

```text
$full-stop #42
$full-send owner/repo#57
```

Install the complete folder for each command you want. Include [Review Loop](../skills/review-loop/SKILL.md) and [Pull Request](../skills/pull-request/SKILL.md) for the full review and monitoring tools. The ticket skills include fallback instructions for smaller installations. No tstack installation is needed.

Open a fresh Codex Desktop chat with access to project and thread creation, reviewer subagents, Git, Python 3.10+ and an authenticated GitHub CLI. Check that the selected repository permits pushing a branch and opening a PR. Full Send also needs merge permission.

The original chat returns the new session. Follow progress there. The session works on an isolated branch, tests the change, asks a separate reviewer to inspect the revision and fixes confirmed defects. GitHub approvals still apply. Missing permissions, unresolved findings and pending checks can block either command. Full Stop never enables auto-merge. Full Send reports success only after GitHub confirms the merge.

The host creates the session. Running `scripts/ticket.py` alone only prints the launch request. If the host cannot start a session, the command reports the blocker.

## Use individual stages

| What you need | What runs |
|---|---|
| Resume an existing change | [Handoff](../skills/handoff/SKILL.md) checks earlier evidence. [Archaeology](../skills/archaeology/SKILL.md) traces unfamiliar callers. |
| Prove the fix | [Prove](../skills/prove/SKILL.md) tests the reported behavior. [Debug](../skills/debug/SKILL.md) isolates unexplained failures. |
| `$review-loop Check this branch and fix confirmed defects.` | One independent [reviewer](../skills/review/SKILL.md) inspects the diff. The writer verifies findings and brings fixes back for review. The loop stops after at most three rounds. |
| `$pull-request Open a PR for this branch.` | The agent checks for duplicates, summarizes the change and its evidence, and uses [Unslop](../skills/unslop/SKILL.md) to edit the draft. |
| `$pull-request Monitor PR #42.` | The agent reads [checks, approvals and merge automation](../skills/pull-request/references/checks.md). Monitoring alone leaves the PR untouched. |

These workflows adapt [tstack’s delivery methods](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills). Review Loop covers the review and repair cycle from `sol-loop`. Pull Request combines filing, monitoring and handling feedback. Existing Cognitive OS skills cover resuming work. A reviewer's comment or a question about a diff does not authorize edits, public replies or a change to the PR state.

## Work in the current session

Tell [Elephant](../skills/elephant/SKILL.md) where to stop. Use ordinary language. These examples require no special mode.

| Request | Last permitted outcome |
| --- | --- |
| “Plan the repair. No edits.” | A plan and the check that could disprove it |
| “Implement locally and run the checks.” | A checked working copy |
| “Review this revision. Do not edit or post.” | Findings against that revision |
| “Open a PR and get it ready for my review. Leave it unmerged.” | An open PR with evidence and outstanding decisions |
| “Merge this PR when all required checks and approvals pass.” | A confirmed merge on the authorized revision, or the remaining blocker |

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

Expect `WAIT` and exit code 1. The unit check passed, but the approval covers an older commit. For a [live PR](../experiments/README.md#watch-one-pull-request), name every required check. Even if the observer reports `READY`, confirm the current head, base, permissions and project rules before acting.

The observer requires no particular review bot.
