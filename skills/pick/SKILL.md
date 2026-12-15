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
4. **Add a destination to each option.** Read [Persistence](references/persistence.md) relative to this `SKILL.md`. Choose the combinations first, then show one mode beside each, even for zero skills (e.g. `2. Compare designs · divergence → convergence · local`). If the user specified a destination (e.g. `$pick $persistence repo`), show it on all four. Otherwise suggest a mode per option; modes may repeat.
5. **Mirror intent inline, recommend one, and stop for choice.** Open with one plain sentence mirroring your understanding of the user's goal (no separate confirmation round; if you misread it, they can correct you instead of picking 1 to 4). Put the strongest fit first as `(Recommended)`. Anchor each option to the intent it serves (for example: "If you want to...") and give 1 to 2 plain sentences on what that combination changes here and what trade-off it makes. Number the four options in one single-choice question. Mention the inline override, e.g. “Pick 1–4, or type `1 repo` to change only the destination.” Use the first available tool: `ask_user_question`, `ask_user`, then `ask_question`. If no tool can display the question, use a numbered 1 to 4 list. Wait for the user's pick. A cancellation is not a choice. Never save anything before a choice or on cancellation.

## Step 2: Compile, then execute immediately

A selection or bare number uses the displayed mode. A reply like `1 repo` or `3 external:gitlab` overrides only that option's destination, not its skills or scope. Do not ask a separate mode question.

1. **Single skill or no skill:** If the user picked 0 skills, execute directly. If they picked 1 skill, read its `SKILL.md` and run it directly.
2. **Two to four skills (compile, never stack):** Read every chosen `SKILL.md`, then synthesize them internally into **one short Execution Contract (6 to 10 concrete rules plus one unified output format)** before writing the final answer:
   - Keep each skill's unique substantive checks (such as Chesterton's Fence, root-cause reproduction, concrete exploit paths, terminology unification, or prose cleanup).
   - **Drop competing per-skill section templates and process filler.** Never emit stacked framework cards (such as four separate headings for four skills), never repeat the same findings across multiple tables, and never bolt unasked audit or rollout blocks onto a rewritten document.
   - Execute the compiled contract immediately in one cohesive response with no extra meta-discussion.
3. **Deliver the result** once using the selected mode, regardless of skill count. Do not run `persistence` as a second delivery step. Respect any stop or approval required by the task; never treat a pick as approval to write externally.
