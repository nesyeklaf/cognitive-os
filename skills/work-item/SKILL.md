---
disable-model-invocation: false
name: work-item
description: >-
  Draft, split or assess initiatives, epics, stories, tasks and bugs using type-specific outcome templates. No tracker changes without explicit authorization.
---

# Describe what must be true

Read the request, permitted sources and [shared rules](references/principles.md). Choose the type by the outcome, then read the matching template for each type requested. Use the [selection guide](references/Plan-Template.md) if the type is unclear.

- [Initiative](references/initiative.md): strategic business outcome.
- [Epic](references/epic.md): one shippable end-to-end capability.
- [Story](references/story.md): one slice of user or system behavior. See the [worked example](references/Plan-Example.md).
- [Task](references/task.md): an independently useful technical capability or research answer.
- [Bug](references/bug.md): a deviation from defined behavior.

Use the Markdown inside the template, without the fence, type label or planning horizon. Preserve the fields and section order. Follow explicit user formats and mandatory project fields. Replace prompts with facts, not the sample values. Keep the ticket short enough to read without a separate summary.

Leave implementation choices to the team. Keep public interfaces, contractual limits and other binding constraints. Include the short verification requested for stories and the reproduction and sanitized evidence requested for bugs. Do not append a technical plan, file list, progress report or companion document by default.

Before returning the draft, ask: would each requirement still hold if the team chose a different valid implementation? Remove any that would not. For a review, flag material gaps without rewriting a sound ticket just to match the layout.

Draft from available evidence even without tracker access. Before filing, confirm the target, ownership, required fields, permitted links, existing issues, parent and blockers. Reuse existing records. Ask only about consequential gaps. Drafting does not authorize implementation, filing or publication. Read back any authorized tracker change.
