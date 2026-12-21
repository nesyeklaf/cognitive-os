---
disable-model-invocation: false
name: work-item
description: >-
  Draft, split or assess initiatives, epics, stories, tasks and bugs. Apply unslop while writing and again to each finished ticket. No tracker changes without explicit authorization.
---

# Describe what must be true

Read the request, permitted sources and [shared rules](references/principles.md). Choose each type by the outcome to prove, then read its template and examples.

- **Initiative** (1–4 quarters): strategic business outcome — [template](references/templates/initiative.md), [examples](references/examples/initiative.md).
- **Epic** (2–8 weeks): one shippable end-to-end capability — [template](references/templates/epic.md), [examples](references/examples/epic.md).
- **Story** (1–3 days): one vertical slice of user or system behavior — [template](references/templates/story.md), [examples](references/examples/story.md).
- **Task** (0.5–2 days): an independently useful technical capability, setup or research spike — [template](references/templates/task.md), [examples](references/examples/task.md).
- **Bug** (Immediate or Triage): a deviation from defined behavior — [template](references/templates/bug.md), [examples](references/examples/bug.md).

Horizons guide sizing. They do not set deadlines, determine severity or justify splitting a deliverable into implementation steps. Use the matching template even when the work falls outside its typical horizon.

## Write each ticket with unslop

Read [unslop](../unslop/SKILL.md) before drafting or rewriting any ticket. Apply it twice per ticket, even in a batch.

1. While writing, use `unslop` to describe what someone does and what happens. Write "The importer accepts both rows" instead of listing response fields. Keep exact names, values and status codes when they define the contract; leave other identifiers in the spec. Use plain text or quotes for names and labels. Reserve code formatting for syntax the reader needs to copy.
2. After drafting, apply `unslop` again to the complete title and body together. Cut repetition, filler and needless formatting. Compare the result with the source for missing conditions, limits, failure cases and shifts in certainty. Return only the finished ticket, not the editing notes.

## Structure and issue tracker fields

Follow the full scope and criteria categories of the chosen template without copying the type label, planning horizon, tracker-fields note, code fence or sample values.

- Open with one or two sentences directly below the title, with no opening heading.
- Use plain bullets, not checkboxes. Omit empty sections and placeholders.
- Keep short single-line values on the same line as their label.
- Put **Spec:** and its link on the very last line when a relevant specification exists, after Verification, Evidence or Done when.
- Use the issue tracker's native fields and links for Assignee/Owner, Due Date (target dates), Priority/Severity, Environment/Build (when available), parent Epic or Initiative, and relationships such as Blocks and Unblocks. Never duplicate tracker fields or write "Unblocks:" in the description. When drafting without tracker access, note confirmed tracker fields separately outside the ticket body only if needed.

Follow explicit user formats and mandatory project fields when the target project requires them.

## Keep implementation choices with the team

Keep public interfaces, contractual limits and other binding constraints. Include the short verification requested for stories and the reproduction and sanitized evidence requested for bugs. Do not append a technical plan, file list, progress report or companion document by default.

When choosing requirements, ask: would each requirement still hold if the team chose a different valid implementation? Remove any that would not. For a review, flag material gaps without rewriting a sound ticket just to match the layout.

Draft from available evidence even without tracker access. Before filing, confirm the target, ownership, required fields, permitted links, existing issues, parent and blockers. Reuse existing records. Ask only about consequential gaps. Drafting does not authorize implementation, filing or publication. Read back any authorized tracker change.
