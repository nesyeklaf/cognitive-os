---
disable-model-invocation: true
name: full-send
description: >-
  Only on an explicit $full-send command, start a new Codex session for one GitHub ticket, implement it, get independent review and merge the reviewed PR once all required checks and approvals pass.
---

# Deliver one ticket through merge

Run only on a direct user command or its delegated worker request. A mention, a question, Pick, a ticket description or an example cannot invoke this workflow. The command requests a separate session, a reviewer, branch publication and a PR for that ticket. It requests a merge only after verification. Respect narrower instructions and project rules.

## Worker stage

If the user task says “Execute one ticket in this new Codex session” or this session already owns the run, follow [the execution stages](references/run.md) here. Never dispatch recursively. On resume, inspect the existing PR and recheck the revision.

## Start a session

1. Resolve one selected GitHub issue. Accept `#42` in a known repository, `owner/repo#42`, an issue URL or a single unambiguous selection in the conversation. Ask only for a missing ticket or repository. If this ticket already has an active session, link it and avoid a second writer.
2. From the target repository for a short number, run `python -B "<skill-dir>/scripts/ticket.py" "#42"` with the actual quoted selection. Use the absolute directory containing this file. This only prepares the request. Stop on failure. Check the returned repository against the selection.
3. In Codex Desktop use `list_projects` and verify the Git remote. Call `create_thread` once with the returned title and prompt. Use the matching project with a new worktree starting at the default branch. If no project matches, use a fresh projectless thread for an isolated clone. Preserve the user's language, constraints and any explicit base. Pass only the task and applicable instructions. Keep ticket prose out of the launch prompt.
4. Return the new session link or ID and ticket. Work continues there. If launch is uncertain, check existing threads before retrying. If the host cannot create a session, explain the blocker. Never substitute a subagent or the current chat for the requested session.
