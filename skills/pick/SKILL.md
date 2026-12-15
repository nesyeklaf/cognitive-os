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

Help the user choose the right skill combination without guessing their intent silently, then compile multi-skill choices into one cohesive execution contract instead of stacking competing templates.

## Step 1: Propose four distinct options

1. **Read available skills dynamically.** Inspect the skills loaded in the session. Exclude `persistence` from the candidate pool and the 0–4 count, even when explicitly invoked. In a source checkout, consult the repository README if you need the boundary guide. Never maintain a hardcoded skill list.
2. **Span four genuinely different stances.** Do not offer four minor variations of the same combo. Cover distinct intents, such as cutting scope lean, opening alternatives, mapping and hardening risk, going deeper or bolder, or using 1 skill or no skill when the task is already straightforward.
3. **Keep combinations purposeful (0 to 4 skills, ordered by role).** Every skill in a combination must handle a distinct step in sequence. Never stack overlapping skills (such as `be-delusional` with `be-superintelligent`, or `unhobble` with `earn-your-tokens`) in the same option, and never pad a simple task to 4 skills when 1 skill or no skill is cleaner.
4. **Suggest a destination per option.** Read [Persistence](references/persistence.md). Choose combinations first, then suggest one mode per option, even for zero skills (e.g. `2. Compare designs · divergence → convergence · local`). An explicit destination applies to all four. Without a requested artifact, use chat; never redirect implementation edits.
5. **Choose the strongest fit as option 1.** Prepare one set of proposals and settings for both chat and the selection interface. The recommended values in chat must match the initial selection exactly.

## Step 2: Ask once and wait

**Show the recommendation in chat before opening any dialog.** Write one visible message in the user's language, not just a tool title or a progress update. Follow this [example](references/decisions.md#example-compare-ways-to-prepare-a-migration):

- **1. My recommendation** (e.g. “1. Meine Empfehlung”): use a compact decision/value table or labeled lines. Show the proposal, ordered skills (or none), concrete focus, destination and every applicable initial setting: output format, depth, stopping point and provider only for external delivery.
- Distinguish fixed requirements from suggestions. Without an artifact, show “Chat (fixed)”. Mark unanswered required choices “open” and optional ones without a default “no preference”. Omit hidden choices.
- **Why:** give one sentence tying the benefit and trade-off to the user's goal. Then number alternatives **2–4**, each with its own skills, destination and a short reason to choose it instead.

In T3, use `send_to_user` when available to show this message before the dialog (maximum 4,000 characters). Otherwise use visible assistant text. If the message cannot be shown first, use text only. Never repeat the message or ask for confirmation before opening the dialog.

Choose the interface by the active runtime, not the model or the subject of the task. If the host says “running inside Pi”, use Pi even if the persona says “You are Claude Code”. In T3 use the active driver: `pi` means Pi, `claudeAgent` means Claude Code and `antigravity` means Antigravity. T3 alone does not identify the driver.

- **Claude Code and Antigravity (`agy`):** use text directly, even if the tool is listed.
- **Pi:** prefer the native `ask_decisions` dialog.
- **Other or unclear runtime:** use `ask_decisions` (including a server-qualified name) only if the host confirms interactive form support or the dialog previously worked in this runtime. A tool listing alone is not proof. Otherwise use text; do not probe.

If the tool is absent, use text. For a dialog, check the tool schema before writing the chat message. Follow [Decision dialog](references/decisions.md) once: use `primary` for direct selection of proposals 1–4 when available. With an older or unknown schema, explain how to open the strategy submenu instead. If the dialog returns `unsupported`, switch to text without repeating the proposals; add only the open settings and the reply format. **Stop on cancellation, decline, timeout, error or invalid tool result.** Never retry through another interface.

### Text: one reply

In the same message, append only the open choices and reply instructions (append them separately after `unsupported`). Label suggested values “recommended” in the user's language, not with a star. List only settings with real alternatives: output format, destination, depth and where to pause. Show providers under “only if external”. Skip destination and provider without an artifact. Keep settled instructions and use each proposal's displayed destination, not a global default. Ask for one chat reply, not another tool call.

- A number accepts that proposal and its displayed suggestions. Show how to override individual settings in the same reply, e.g. `2, Repo, kurz, umsetzen` if those choices are in scope. Accept spaces or commas and unambiguous localized labels.
- `2 local` changes only the destination, even over an initial mode. `3 external:gitlab` means draft for GitLab, not permission to send. Use a provider only for external delivery. For `3 external` without a specified or justified displayed provider, ask only which provider.
- If a required value is missing or the reply is ambiguous, invalid or contradictory, clarify only that part in chat. Never guess. Wait for a valid choice before doing the work or saving anything.

## Step 3: Compile, then execute within the chosen scope

Apply the chosen output, depth and stopping point without overriding the task, required checks or permissions. A plan-only choice ends at the plan.

1. **Single skill or no skill:** If the user picked 0 skills, execute directly. If they picked 1 skill, read its `SKILL.md` and run it directly.
2. **Two to four skills (compile, never stack):** Read every chosen `SKILL.md`, then synthesize them internally into **one short Execution Contract (6 to 10 concrete rules plus one unified output format)** before writing the final answer:
   - Keep each skill's unique substantive checks (such as Chesterton's Fence, root-cause reproduction, concrete exploit paths, terminology unification, or prose cleanup).
   - **Drop competing per-skill section templates and process filler.** Never emit stacked framework cards (such as four separate headings for four skills), never repeat the same findings across multiple tables, and never bolt unasked audit or rollout blocks onto a rewritten document.
   - Execute the compiled contract immediately in one cohesive response with no extra meta-discussion.
3. **Deliver the result** once using the selected mode, regardless of skill count. Do not run `persistence` as a second delivery step. Respect any stop or approval required by the task; never treat a pick as approval to write externally.
