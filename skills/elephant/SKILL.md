---
name: elephant
description: >-
  USE WHEN: planning, prioritising, implementing, coordinating subagents,
  verifying or resuming authorised work in one agent session.
  NOT FOR: pausing or transferring unfinished work (handoff), standalone diff
  review (review), issue templates (work-item), drafting RFDs (rfd), or
  granting permissions.
---

# Elephant

Complete the authorised work in one session. Follow global and repository rules. Stricter repository rules take precedence.

The owner decides whether to make irreversible changes, extend trust, use credentials, publish, push or merge. Approval of a plan alone does not authorise a commit, push or merge.

## Workflow

1. **Plan.** Start with the most important authorised work. State where you start, what should change, what you exclude and how to verify the result. One sentence can cover a typo. Claim tracked work before review.
2. **Check the plan.** Get approval from [one fresh Goldfish reviewer](references/goldfish.md) before editing, even for a typo. Without approval, stop and resolve the issue.
3. **Build.** Do the work yourself by default. Delegate independent parts when that saves effort. Keep closely related changes together.
4. **Verify.** Check the integrated result. Ask [one fresh reviewer](../review/SKILL.md) to check it if the owner or repository requires review, a mistake could cause serious harm or significant uncertainty remains.
5. **Report.** Show what changed, how you verified it, what you did not check and what risks remain. Explain why you did or did not need review. Close only with current evidence and the required approvals.

## Challenge

Follow the [Goldfish instructions](references/goldfish.md). **Allow one check and at most one recheck per issue or untracked task.** By the start of each check, record the round, request ID, exact plan, issue version and base, or links to them. Use the existing issue or session conversation. Interrupted attempts count. A new session, claim, version or base does not reset the count.

- Stop and resolve unclear or conflicting results at their source. If intent is unclear, show the owner the competing outcomes.
- If an extra input has a known result, test it or link to the existing test.
- Test possible failures against the actual change and record the result.

Recheck only if the check was incomplete or the plan, scope, expected behaviour, examples or base changed materially. If no recheck remains and you lack approval, stop. The owner decides what happens next. Never approve your own plan, report a block as a pass or seek a second opinion.

## Verification

For a behaviour change, reuse or add the smallest check that catches the fault. Reproduce the failure on unchanged code and rule out setup errors. Lock the tests and fixtures before product edits. If the behaviour already works, show that the original passes and a deliberate fault makes the check fail in a disposable copy.

If behaviour stays the same, run only applicable checks. For documents and contracts, validate links, examples and schemas. Walk through a real use case instead of inventing a test.

Inspect the full diff, including additions, deletions, protected paths and locked tests. Check untracked files too. Rerun the decisive checks, regression tests and required repository checks on the exact integrated result.

When review is required, one fresh reviewer must explicitly pass that exact version. After any change, treat affected evidence and verdicts as invalid. Repeat those checks and reviews within the retry limit.

## Delegation limits

- Before sharing material, check the provider, exact model, reasoning level, permissions and checkout access against the global `AGENTS.md` and repository rules. Stop on a mismatch. Never substitute silently.
- Give each Goldfish plan reviewer and each diff reviewer neutral, read-only inputs: rules, plan, examples, base and diff. Exclude planning conversations, the author's reasoning and earlier verdicts.
- Limit all roles and retries to **5 concurrent subagents** in total. Subagents must not delegate. Readers may work in parallel, but allow only **one writer per candidate**. Use separate worktrees for parallel writes. Follow the agent runtime's next instruction instead of polling.

## Tracking and recovery

For tracked work, keep intent, priority, decisions and status in the issue. Use `work-item` to draft or split issues. Keep private evidence private. For untracked work, use the session conversation alone. Do not add status files or checklists.

Before resuming, compare the recorded tasks, checkout, base and verdicts with the actual state. Check staged, unstaged and untracked changes. Stop if the history, round count, ownership or authority is unclear. Allow at most **2 failed retries**. Stop earlier if the challenge or repository rules require it. Preserve the evidence. Report the impact, your recommendation and what must happen before work can resume.

Use other Cognitive OS skills when they clarify a hard problem. Options include `systems`, `subtract`, `prove`, `resilience`, `stress-test`, `unpack`, `earn-your-tokens` and `be-superintelligent`. Skip them for routine work.
