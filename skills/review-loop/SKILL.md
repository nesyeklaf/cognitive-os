---
disable-model-invocation: true
name: review-loop
description: >-
  Coordinate an independent code review, verify findings and recheck fixes. Use review alone for a read-only assessment by one reviewer.
---

# Review a change until the evidence holds

Keep one writer and one independent reviewer. Work within the requested scope. If edits are outside it, return findings without changing anything. Never publish, merge or contact anyone from this skill.

1. Record the repository, base, candidate revision and local changes. Read the actual diff, including untracked files. State the expected behavior, exclusions and decisive checks. Preserve unrelated edits.
2. Spawn a fresh read-only reviewer subagent. Ask it to use the installed Cognitive OS `review` skill if available. Give it the scope, project rules, paths, exact revisions, checks and any missing evidence. Omit your own verdict. Require it to inspect callers and tests, identify concrete failures and cite the location, trigger and impact. No edits, publishing or further delegation. Wait for the result. If independent review is unavailable, report the gap.
3. Reproduce each consequential finding. Use `debug` for unexplained failures and `prove` to challenge weak evidence when installed. Keep the original acceptance criteria. Reject a mistaken finding with specific evidence. Ignore cosmetic preferences unless they violate a requirement. Stop if a necessary fix would expand the agreed scope.
4. For authorized changes, fix confirmed defects and rerun the affected checks. Inspect the new diff. If the calling workflow needs a commit, let the writer record the fix before the recheck. Give the reviewer the new revision, changed behavior and open questions. Recheck affected callers and regressions. Restart the full assessment if the scope or base changed materially.

Finish on a verified revision without unresolved material findings. Count the initial review and allow at most two rechecks. If findings remain or the last edit lacks review, report the blocker. Include the reviewed revision, test evidence, corrections and unresolved concerns. An agent verdict cannot replace a required human approval.
