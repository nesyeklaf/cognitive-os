---
disable-model-invocation: true
name: pick
description: >-
  Choose and combine methods for a task. $pick proceeds automatically, $pick interactive offers a choice, $pick everything combines whole approaches. Use for routing, not to generate design alternatives.
---

# Pick

Use the task after the command or the current unfinished task. If neither exists, ask for the task. Honor the user's language, detail, deliverable and stopping point. Treat mode words as commands only in the leading position or as a menu reply.

## Select

- **Default** (`$pick`). Choose the strongest useful approach and do the work immediately. Skip skills for an obvious answer. No menu or routine confirmation. For verification, test the user's observable outcome. A plausible mechanism alone cannot establish success.
- **Interactive** (`$pick interactive`). Show materially different approaches, strongest first. Explain the outcome, ordered skills or none, trade-off and suggested destination of each. Include only settings that affect the decision. Invite a single reply such as `1`, `1 + 3 + 4, detailed` or `everything`. Wait. Use text unless a supported [decision dialog](references/decisions.md) helps. Cancellation ends the request.
- **Everything** (`$pick everything`). Combine all compatible approaches for this task and proceed. Use the current menu if available. Otherwise identify complementary approaches yourself. Never load the whole catalog by default. With explicit numbers, use exactly those options. A numbered reply after a menu also selects complete options, including skill-free outcomes.

Resolve numbers against the latest applicable menu, ignoring duplicates. Accept commas, spaces, plus signs and unambiguous localized words. Clarify only unknown selections or real conflicts. Keep prior decisions. A canceled or stale menu has no authority.

## Compose, then execute

1. Preserve every selected outcome, constraint, evidence requirement and exclusion. A request for your judgment still counts with zero skills. Choose any number of methods with distinct jobs. Use each skill once. A complete entry supplied in this turn already counts as read, including Pick. Fetch only missing entries and relevant references. Explain unavailable capabilities without claiming to have used them.
2. Merge overlapping work, keeping distinct artifacts and tests. Order by dependency, for example establish scope, verify facts, challenge assumptions, act, then check the result. For long combinations, work in stages. Carry forward evidence, unfinished obligations and open limits. Drop duplicate templates and ceremonial steps.
3. Respect actual authority, safety and project contracts. Explicit scope, format, depth and destination override soft defaults. Resolve compatible requests yourself. If selected options disagree about planning versus acting or an irreversible decision, clarify that point before the disputed action. Never turn selection into permission to publish, send, commit or deploy.
4. Deliver one integrated result organized by the user's decision. Use chat for ordinary answers. Keep authorized implementation edits in their target. For a requested artifact or destination override, use [delivery rules](references/persistence.md) once. A choice of method alone creates no extra files.

After reading the selected skills, reduce the task to one concrete instruction that retains every obligation. For example, “Compare rates per unit before and after, calculate the cost under explicit assumptions, test the strongest alternative and give a verdict with a way to check it. No edits.” Use the original evidence and verify arithmetic with a tool when available. Check that the verdict follows from the results and covers every selected outcome.
