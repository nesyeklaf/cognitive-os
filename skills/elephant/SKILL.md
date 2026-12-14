---
name: elephant
description: >-
  USE WHEN: planning, prioritising, implementing, coordinating subagents,
  verifying or resuming authorised work in one agent session.
  NOT FOR: pausing or transferring unfinished work (handoff), standalone diff
  review (review), issue templates (work-item), drafting RFDs (rfd), or
  granting permissions.
---

# Elephant — One Session, From Plan to Result

Run the work in one session within global and repository rules. Stricter repo rules win.
The owner decides on irreversible changes, trust expansion, credentials, publishing, pushing and merging. Plan approval alone grants no permission to commit, push or merge.

## Flow

1. **Plan.** Take the most important authorised work first. State starting point, expected observable result, exclusions and proof. One sentence can cover a typo. Claim tracked work before review.
2. **Check the plan.** Get [one fresh Goldfish](references/goldfish.md) to approve it before editing, even for a typo. No approval? Stop and resolve the gap.
3. **Build.** Work directly by default. Delegate independent parts when it saves effort; keep tightly coupled changes together.
4. **Verify.** Check the integrated result. Call [one fresh reviewer](../review/SKILL.md) when the owner or repo requires it, a mistake could cause serious harm, or important uncertainty remains.
5. **Report.** Show what changed, proof, what was not checked, remaining risks and why review was or was not needed. Close only with current evidence and required approvals.

## Challenge

Use [references/goldfish.md](references/goldfish.md). **One check and at most one recheck per issue or untracked task.** Record round, request ID, exact plan, issue version and base (or references to them) in the existing record (issue or session conversation) before or at launch. Interrupted attempts count; a new session, claim, version or base does not reset the count.

- **Unclear or conflicting result:** stop and resolve at source (show competing outcomes to the owner if intent is unclear).
- **Extra input with known result:** cover it or link the existing test.
- **Possible failure:** probe it against the actual change and record the outcome.

Recheck only after a material change to plan, scope, expected behaviour, examples or base, or an incomplete check. If approval is still missing and no recheck remains, stop — the owner decides next. Never self-approve, rename a block as a pass or seek a second opinion.

## Verification

- **Behaviour changes:** reuse or add the smallest check that catches the fault; reproduce the failure on the unchanged code (not a setup error) and lock tests/fixtures before product edits. If behaviour already works, show the baseline pass plus a failing mutation in a disposable copy. Non-behaviour edits (e.g. comment/doc typos) need only applicable validation.
- **Documents & contracts:** validate links, examples and schemas; walk through real use instead of artificial tests.
- **Integration:** inspect the complete diff (additions, deletions, untracked files, protected paths, locked tests). Rerun decisive checks, regressions and required repository checks on the exact integrated result.

When review is needed, require an explicit pass from one fresh judge for that exact candidate. Any change invalidates affected proof and review; rerun within the retry limit.

## Delegation & Capacity

- Verify provider, exact model, reasoning level, permissions and checkout access against global `AGENTS.md` and repo rules before sending material. Stop on mismatch; never substitute silently.
- Give each judge (Goldfish or Reviewer) neutral, read-only inputs: rules, plan/examples, base and diff — never planning chat, writer reasoning or prior verdicts.
- Max **5 concurrent children total** across roles and retries (no nested delegation). Allow parallel readers, but only **one writer per candidate** (separate worktrees for parallel writes). Follow the harness's next action rather than polling.

## Tracking & Recovery

- **Tracked work:** the issue owns intent, priority, decisions and status (use `work-item` for drafting/splitting). Keep private evidence private.
- **Untracked work:** the session conversation is the record; no extra status files or checklists.
- **Recovery:** reconcile actual tasks, checkout, base, staged/unstaged/untracked edits and verdicts before continuing. Stop if history, round count, ownership or authority is uncertain. Max **2 failed retries** (or sooner under Challenge/repo limits); preserve evidence and report impact, recommendation and resume condition.
- Use Cognitive OS skills (`systems`, `subtract`, `prove`, `resilience`, `stress-test`, `unpack`, `earn-your-tokens`, `be-superintelligent`) when they clarify a hard problem; skip them for routine work.
