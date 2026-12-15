---
name: handoff
description: >-
  Transfer in-progress work between sessions, agents, or teammates, or across
  context compaction. Read state from real git and disk output, record dead
  ends already ruled out, separate verified from unverified work, and name the
  exact next step. USE WHEN: pausing unfinished work, preparing for
  compaction, or passing a branch or task to another agent or engineer. NOT
  FOR: running a task end to end in one session (elephant), explaining a
  finished diff or review (unpack), or analyzing a past incident (postmortem).
---

# Handoff

Write a short transfer note so the next agent or engineer can resume without rediscovering state or repeating dead ends.

## Core rules

1. **Read actual state from disk and git.** Never reconstruct branch names, SHAs, modified files, or test results from memory. Inspect `git status`, the current branch, the `HEAD` SHA, and active worktrees or background tasks.
2. **Record dead ends ruled out.** List every approach, hypothesis, or tool path you already tested and rejected, with the exact reason it failed, so the next session does not waste time repeating it.
3. **Separate verified facts from unverified state.** Mark a check as passing only if it ran against the current files on disk. Flag every untested edit or assumption.
4. **End with one concrete resume step.** Name the exact command, file, or open user decision needed to resume work.

## Output

Provide six short blocks:

- **Goal and authority:** ticket or task, scope boundary, and any actions that still need explicit approval, such as commits, pushes, migrations, or external writes.
- **Current state:** repository path, branch, `HEAD` SHA, uncommitted or untracked files, and any active worktrees or background tasks.
- **Verified versus unverified:** exact commands run with their results, and what nobody has checked yet.
- **Dead ends ruled out:** rejected paths and why they failed.
- **Open decisions and blockers:** unresolved questions or external dependencies.
- **Next step:** the single concrete action to run first on resume.
