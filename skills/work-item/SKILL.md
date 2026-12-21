---
disable-model-invocation: false
name: work-item
description: >-
  Draft, split or assess initiatives, epics, stories, tasks and bugs. Apply unslop while writing and again to each finished ticket. No tracker changes without explicit authorization.
---

# Describe what must be true

Read the request, permitted sources and [shared rules](references/principles.md). Choose the type by the outcome, then read the matching template for each type requested. Use the [selection guide](references/Plan-Template.md) if the type is unclear.

- [Initiative](references/initiative.md): strategic business outcome.
- [Epic](references/epic.md): one shippable end-to-end capability.
- [Story](references/story.md): one slice of user or system behavior. See the [worked example](references/Plan-Example.md).
- [Task](references/task.md): an independently useful technical capability or research answer.
- [Bug](references/bug.md): a deviation from defined behavior.

## Write each ticket with unslop

Load the `unslop` skill before drafting or rewriting any ticket. For a standalone installation without that skill, read the [bundled unslop instructions](references/unslop.md). Apply the instructions twice per ticket, even in a batch.

1. While writing, use `unslop` to describe what someone does and what happens. Write "The importer accepts both rows" rather than listing response fields. Keep exact names, values and status codes when they define the contract. Leave other identifiers in the spec. Use plain text or quotes for names and labels. Reserve code formatting for syntax the reader needs to copy.
2. After drafting, apply `unslop` again to the complete title and body. Read them together. Cut repetition, filler and needless formatting. Compare the result with the source for missing conditions, limits, failure cases and changes in certainty. Return only the finished ticket, not the editing notes.

Use the template fields in order without the fence, type label or planning horizon. Follow explicit user formats and mandatory project fields. Replace prompts with facts, not the sample values.

Leave implementation choices to the team. Keep public interfaces, contractual limits and other binding constraints. Include the short verification requested for stories and the reproduction and sanitized evidence requested for bugs. Do not append a technical plan, file list, progress report or companion document by default.

When choosing requirements, ask: would each requirement still hold if the team chose a different valid implementation? Remove any that would not. For a review, flag material gaps without rewriting a sound ticket just to match the layout.

Draft from available evidence even without tracker access. Before filing, confirm the target, ownership, required fields, permitted links, existing issues, parent and blockers. Reuse existing records. Ask only about consequential gaps. Drafting does not authorize implementation, filing or publication. Read back any authorized tracker change.
