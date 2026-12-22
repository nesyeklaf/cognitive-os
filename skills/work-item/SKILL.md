---
disable-model-invocation: false
name: work-item
description: >-
  Draft, split or assess initiatives, epics, stories, tasks and bugs. Use unslop for every ticket. No tracker changes without explicit authorization.
---

# Describe what must be true

Read the request, permitted sources and [shared rules](references/principles.md). Choose each type by the outcome to prove, then read its template and examples.

- **Initiative** (1–4 quarters): strategic business outcome — [template](references/templates/initiative.md), [examples](references/examples/initiative.md).
- **Epic** (2–8 weeks): one shippable end-to-end capability — [template](references/templates/epic.md), [examples](references/examples/epic.md).
- **Story** (1–3 days): one vertical slice of user or system behavior — [template](references/templates/story.md), [examples](references/examples/story.md).
- **Task** (0.5–2 days): an independently useful technical capability, setup or research spike — [template](references/templates/task.md), [examples](references/examples/task.md).
- **Bug** (Immediate or Triage): a deviation from defined behavior — [template](references/templates/bug.md), [examples](references/examples/bug.md).

Horizons guide sizing. They do not set deadlines, determine severity or justify splitting a deliverable into implementation steps. Use the matching template even when the work falls outside its typical horizon.

## Write each ticket

Read [unslop](../unslop/SKILL.md) before drafting or rewriting. Apply both passes to every ticket, including batches.

Open with one or two sentences. Use the chosen template's full scope and criteria without copying its type label, planning horizon, tracker-fields note, code fence or sample values.

Follow explicit user formats and mandatory project fields when the target project requires them.

## Keep implementation choices with the team

Do not append a technical plan, file list, progress report or companion document by default.

When choosing requirements, ask: would each requirement still hold if the team chose a different valid implementation? Remove any that would not, unless they define a public interface, contractual limit or other binding constraint. For a review, flag material gaps without rewriting a sound ticket just to match the layout.

Draft from available evidence even without tracker access. Before filing, confirm the target, ownership, required fields, permitted links, existing issues, parent and blockers. Ask only about consequential gaps. Drafting does not authorize implementation, filing or publication. Read back any authorized tracker change.
