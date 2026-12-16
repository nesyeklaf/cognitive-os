---
name: pick
description: >-
  Choose and combine methods for a task. $pick proceeds automatically, $pick interactive offers a choice, $pick everything combines whole approaches. Use for routing, not to generate design alternatives.
---

# Pick

Use the task after the command or the current unfinished task. If neither exists, ask for the task. Honor the user's language, detail, deliverable and stopping point. Treat mode words as commands only in the leading position or as a menu reply.

## Select

- **Default** (`$pick`). Choose the strongest useful approach and do the work immediately. Skip skills for an obvious answer. No menu or routine confirmation.
- **Interactive** (`$pick interactive`). Show materially different approaches, strongest first. Explain the outcome, ordered skills or none, trade-off and suggested destination of each. Include only settings that affect the decision. Invite a single reply such as `1`, `1 + 3 + 4, detailed` or `everything`. Wait. Use text unless a supported [decision dialog](references/decisions.md) helps. Cancellation ends the request.
- **Everything** (`$pick everything`). Combine all compatible approaches for this task and proceed. Use the current menu if available. Otherwise identify complementary approaches yourself. Never load the whole catalog by default. With explicit numbers, use exactly those options. A numbered reply after a menu also selects complete options, including skill-free outcomes.

Resolve numbers against the latest applicable menu, ignoring duplicates. Accept commas, spaces, plus signs and unambiguous localized words. Clarify only unknown selections or real conflicts. Keep prior decisions. A canceled or stale menu has no authority.

## Compose, then execute

1. Preserve every selected outcome, constraint, evidence requirement and exclusion. A request for your judgment still counts with zero skills. Use available skills by purpose. Choose any number that adds distinct value. Read each chosen entry once. If unavailable, identify the gap and use a feasible equivalent without claiming the missing capability.
2. Merge overlapping work, keeping distinct artifacts and tests. Order by dependency, for example establish scope, verify facts, challenge assumptions, act, then check the result. For long combinations, work in stages. Carry forward evidence, unfinished obligations and open limits. Drop duplicate templates and ceremonial steps.
3. Respect actual authority, safety and project contracts. Explicit scope, format, depth and destination override soft defaults. Resolve compatible requests yourself. If selected options disagree about planning versus acting or an irreversible decision, clarify that point before the disputed action. Never turn selection into permission to publish, send, commit or deploy.
4. Before giving a verdict, check the decisive evidence yourself. For comparisons, pair each original value with its own exposure and period, compute comparable rates and check which direction they moved. Distinguish a changed outcome from a proven cause. Surface contradictions instead of averaging incompatible conclusions.
5. Deliver one integrated result organized by the user's decision, with no separate sections by skill or option. Use chat for ordinary answers. Keep authorized implementation edits in their target. For a requested artifact or destination override, use [delivery rules](references/persistence.md) once. A choice of method alone creates no extra files.

Example: a design review, an evidence check and a personal opinion can share one challenge to the central claim. Keep the concrete test and your own verdict. Do not silently include an unselected rewrite.
