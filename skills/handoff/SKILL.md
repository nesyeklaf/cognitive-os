---
name: handoff
description: >-
  Transfer in-progress work cleanly across sessions, agents, context
  compaction, or teammates. Anchor state in actual git and disk output, record
  dead ends already ruled out, separate verified from unverified work, and name
  the exact next step. USE WHEN: pausing unfinished work, preparing for
  compaction, or passing a branch or task to another agent or engineer. NOT
  FOR: running a task end to end in one session (elephant), explaining a
  finished diff or review (unpack), or analyzing a past incident (postmortem).
---

# Handoff

Produce a concise transfer note so the next agent or engineer can resume without re-discovering state or repeating dead ends.

## Core rules

1. **Read actual state from disk and git.** Never reconstruct branch names, SHAs, modified files, or test results from memory. Inspect `git status`, current branch, `HEAD` SHA, and active worktrees or background tasks directly.
2. **Record dead ends ruled out.** List every approach, hypothesis, or tool path you already tested and rejected, with the exact reason it failed, so the next session does not burn time repeating it.
3. **Separate verified facts from unverified state.** Only mark a check as passing if it ran against the current files on disk. Flag every untested edit or assumption explicitly.
4. **End with one concrete resume step.** Name the exact command, file, or open user decision needed to pick up work immediately.

## Output

Provide six short blocks:

- **Goal and authority:** ticket or task, scope boundary, and any actions still requiring explicit approval (commits, pushes, migrations, external writes).
- **Current state:** repo path, branch, `HEAD` SHA, uncommitted or untracked files, and any active worktrees or background tasks.
- **Verified versus unverified:** exact commands run and results, plus what has not been checked yet.
- **Dead ends ruled out:** rejected paths and why they failed.
- **Open decisions and blockers:** unresolved questions or external dependencies.
- **Next step:** the single concrete action to run first on resume.
