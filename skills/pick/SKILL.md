---
name: pick
description: >-
  Propose four distinct skill combinations (0 to 4 ordered skills each) for the
  current task, suggest a destination for each, then compile the chosen skills into
  one short conflict-free execution contract before running. USE WHEN: you are
  unsure which skill or combination fits a task, or want to combine multiple
  skills without template bloat. NOT FOR: trivial one-line edits where no skill
  is needed, or generating technical architecture alternatives directly
  (divergence).
---

# Pick

Ask the user which approach fits before you act. If they choose several skills, resolve conflicts between their instructions before starting.

## Step 1: Propose four distinct options

1. Check which skills the session has loaded. Exclude `persistence` from the candidates and from the count of 0 to 4 skills, even when explicitly invoked. In a source checkout, consult the repository README if you need the boundary guide. Never maintain a hardcoded skill list.
2. Offer four distinct approaches. For example, narrow the scope, explore alternatives, reduce risk, examine the problem in depth or aim for a larger improvement. For a simple task, consider one skill or none.
3. Use 0 to 4 skills per option. Give each a distinct job and list them in execution order. Never put overlapping skills in the same option, such as `be-delusional` with `be-superintelligent` or `unhobble` with `earn-your-tokens`. Never pad a simple task to 4 skills when 1 skill or none is enough.
4. Read [Persistence](references/persistence.md). Choose combinations first, then suggest one mode per option, even for zero skills. For example: `2. Compare designs · divergence, then convergence · local`. An explicit destination applies to all four. Without a requested artifact, use chat; never redirect implementation edits.
5. Put the strongest option first. Use the same proposals and settings in chat and in the dialog. The initial selection must match the recommendation exactly.

## Step 2: Ask once and wait

**Show the recommendation in chat before opening any dialog.** Write one visible message in the user's language. A tool title or progress update alone does not count. Follow this [example](references/decisions.md#example-compare-ways-to-prepare-a-migration):

- Start with the heading **1. My recommendation** in the user's language, for example "1. Meine Empfehlung". Use a compact table of decisions and values, or labeled lines. Show the proposal, the ordered skills or none, the concrete focus, the destination and every applicable initial setting: output format, depth, stopping point, and provider only for external delivery.
- Distinguish fixed requirements from suggestions. Without an artifact, show "Chat (fixed)". Mark unanswered required choices "open" and optional ones without a default "no preference". Omit hidden choices.
- Add a **Why:** line with one sentence that connects the benefit and trade-off to the user's goal. Then number the alternatives **2 to 4**, each with its own skills, destination and a short reason to choose it instead.

In T3, use `send_to_user` when available to show this message before the dialog. The message may have at most 4,000 characters. Otherwise use visible assistant text. If the message cannot be shown first, use text only. Never repeat the message or ask for confirmation before opening the dialog.

Choose the interface by the active runtime, not the model or the subject of the task. If the host says "running inside Pi", use Pi even if the persona says "You are Claude Code". In T3 use the active driver: `pi` means Pi, `claudeAgent` means Claude Code and `antigravity` means Antigravity. T3 alone does not identify the driver.

- In Claude Code and Antigravity, including `agy`, use text directly, even if the tool is listed.
- **Pi.** Prefer the native `ask_decisions` dialog.
- **Other or unclear runtime.** Use `ask_decisions`, including under a server-qualified name, only if the host confirms interactive form support or the dialog previously worked in this runtime. A tool listing alone is not proof. Otherwise use text; do not probe.

If the tool is absent, use text. For a dialog, check the tool schema before writing the chat message. Follow [Decision dialog](references/decisions.md) once. Use `primary` for direct selection of proposals 1 to 4 when available. With an older or unknown schema, explain how to open the strategy submenu instead. If the dialog returns `unsupported`, switch to text without repeating the proposals; add only the open settings and the reply format. **Stop on cancellation, decline, timeout, error or invalid tool result.** Never retry through another interface.

### Text: one reply

In the same message, append only the open choices and reply instructions. After `unsupported`, append them in a separate message. Label suggested values "recommended" in the user's language, not with a star. List only settings with real alternatives: output format, destination, depth and where to pause. Show providers under "only if external". Skip destination and provider without an artifact. Keep settled instructions and use each proposal's displayed destination, not a global default. Ask for one chat reply, not another tool call.

- A number accepts that proposal and its displayed suggestions. Show how to override individual settings in the same reply, for example `2, Repo, kurz, umsetzen` if those choices are in scope. Accept spaces or commas and unambiguous localized labels.
- `2 local` changes only the destination, even over an initial mode. `3 external:gitlab` means draft for GitLab, not permission to send. Use a provider only for external delivery. For `3 external` without a specified or justified displayed provider, ask only which provider.
- If a required value is missing or the reply is ambiguous, invalid or contradictory, clarify only that part in chat. Never guess. Wait for a valid choice before doing the work or saving anything.

## Step 3: Compile, then execute within the chosen scope

Apply the chosen output, depth and stopping point without overriding the task, required checks or permissions. A plan-only choice ends at the plan.

1. **Single skill or no skill.** If the user picked 0 skills, execute directly. If they picked 1 skill, read its `SKILL.md` and run it directly.
2. **Two to four skills.** Read every chosen `SKILL.md`, then combine them internally into **one short Execution Contract** of 6 to 10 concrete rules plus one unified output format. Do this before writing the final answer:
   - Keep each skill's unique substantive checks, such as Chesterton's Fence, root-cause reproduction, concrete exploit paths, terminology unification or prose cleanup. Chesterton's Fence means finding out why something exists before removing it.
   - Drop competing templates and process descriptions. Do not give each skill its own section or repeat findings across tables. When rewriting a document, omit audit and rollout sections unless requested.
   - Execute the compiled contract immediately in one response, without discussing the process.
3. **Deliver the result** once using the selected mode, regardless of skill count. Do not run `persistence` as a second delivery step. Respect any stop or approval required by the task; never treat a pick as approval to write externally.
