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

If two readings of the request would produce different backlogs, such as extending an existing service or building a new one, settle that before planning.

Horizons guide sizing. They do not set deadlines, determine severity or justify splitting a deliverable into implementation steps. Use the matching template even when the work falls outside its typical horizon.

## Write each ticket

Read [unslop](../unslop/SKILL.md) before drafting or rewriting. Apply both passes to every ticket, including batches.

Open with one or two sentences. Use the chosen template's full scope and criteria without copying its type label, planning horizon, tracker-fields note, code fence or sample values.

Follow explicit user formats and mandatory project fields when the target project requires them.

Deliver the final text in the target tracker's markup. The templates define structure and order; their Markdown syntax may not render there. Put the title in the tracker's title field, not in the description.

For several tickets, finish one typical ticket first and show it in the target format. Apply the user's corrections to it before writing the rest. If the user wants the tickets in the tracker, this same ticket is also the first one filed or updated, so one check covers wording and rendering. Skip this stop if the user asks for the whole batch at once.

## Replan an existing backlog

1. Read the parent and every issue under it with its description, status and links. Leave completed issues unchanged.
2. Assign the parent and each unfinished issue one result: keep, rewrite, merge into a named issue, move out of this parent or close as superseded. Move an issue out when it is still wanted but does not serve this outcome. List new issues separately. Rewrite an issue that covers the same outcome instead of replacing it, so its history, comments and links remain.
3. For every merged or closed issue, say which issue takes over its remaining requirements and open decisions, or why they no longer apply.
4. Show this mapping before drafting. Agreement on the mapping does not authorize tracker changes.
5. After rewriting an issue, tell the user which criteria were added or removed compared with its previous text.

## Keep implementation choices with the team

Do not append a technical plan, file list, progress report or companion document by default.

When choosing requirements, ask: would each requirement still hold if the team chose a different valid implementation? Remove any that would not, unless they define a public interface, contractual limit or other binding constraint. For a review, flag material gaps without rewriting a sound ticket just to match the layout.

Draft from available evidence even without tracker access. Before filing, confirm the target, ownership, required fields, permitted links, existing issues, parent and blockers. Ask only about consequential gaps. Drafting does not authorize implementation, filing or publication. Read back any authorized tracker change. If a skill for the target tracker is installed, follow it for markup, commands and permissions.
