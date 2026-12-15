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
5. **Explain the choice.** Mirror the goal in one sentence. Number the options 1–4, strongest fit first. For each, show its skills and destination and explain the benefit and trade-off in one or two sentences.

## Step 2: Ask once and wait

- **Prefer `ask_decisions`** (Pi or its server-qualified equivalent). Show the four options in chat, then follow [Decision dialog](references/decisions.md) for one editable overview. Ask only about choices still open. Use the accepted combination and preferences, never recommendations alone.
- **Only if unavailable or `unsupported`**, use the first available single-choice tool: `ask_user_question`, `ask_user`, then `ask_question`. If none can show the question, use the numbered chat list. Mark option 1 `(Recommended)`. For artifacts, include “Pick 1–4, or type `1 repo` to change only the destination.” A bare number uses that option’s displayed mode. A reply like `2 local` or `3 external:gitlab` overrides even an initial mode, not the skills or scope. Use the task and selected option for remaining preferences; do not ask a separate mode question.
- **Stop on cancellation, decline, timeout, error or invalid result.** Never retry a dismissal through another tool. Do not execute or save anything before a valid choice.

## Step 3: Compile, then execute within the chosen scope

Apply the chosen output, depth and stopping point without overriding the task, required checks or permissions. A plan-only choice ends at the plan.

1. **Single skill or no skill:** If the user picked 0 skills, execute directly. If they picked 1 skill, read its `SKILL.md` and run it directly.
2. **Two to four skills (compile, never stack):** Read every chosen `SKILL.md`, then synthesize them internally into **one short Execution Contract (6 to 10 concrete rules plus one unified output format)** before writing the final answer:
   - Keep each skill's unique substantive checks (such as Chesterton's Fence, root-cause reproduction, concrete exploit paths, terminology unification, or prose cleanup).
   - **Drop competing per-skill section templates and process filler.** Never emit stacked framework cards (such as four separate headings for four skills), never repeat the same findings across multiple tables, and never bolt unasked audit or rollout blocks onto a rewritten document.
   - Execute the compiled contract immediately in one cohesive response with no extra meta-discussion.
3. **Deliver the result** once using the selected mode, regardless of skill count. Do not run `persistence` as a second delivery step. Respect any stop or approval required by the task; never treat a pick as approval to write externally.
