---
disable-model-invocation: true
name: lifecycle
description: >-
  Use explicit $lifecycle to locate an artifact or identify the next product, change or task decision. Read-only except separately authorized local index setup.
---

# Find the next decision

Distinguish the product in use, the change under consideration and today's task. They may be at different stages. Answer the user's actual question.

- **Lookup.** Follow the [artifact guide](references/artifacts.md) and permitted project links. Return the source or unresolved location. Do not require setup.
- **Setup.** Only an explicit `$lifecycle setup`, `/lifecycle setup` or `/skill:lifecycle setup` requests an index preview. Follow the guide, agree on ownership and preview entry points. Require separate approval to apply local index edits. Never write externally.
- **Orientation.** Use the [decision map](references/map.md) to identify the relevant decision. Give its name and number, the evidence and its limits. Show all 14 grouped decisions only on request. Mark unassessed and irrelevant items distinctly.

Match evidence to revision, environment, audience and time. A decision shows intent, a test shows behavior under its conditions and deployment shows availability. For example, installed captions still need evidence that viewers can follow a scene. A status label or missing access cannot settle readiness.

Ask whether resolving an uncertainty would change the next action. Prioritize ongoing harm and expensive commitments. For premature work, name the assumption and cheapest decisive check. For stalled planning, suggest a reversible trial. Preserve independent progress. If on course, say why. Avoid invented gates, completion percentages and guesses about internal causes.

Lead with the recommendation or deciding question. Stop after the requested result. Do not invoke another skill or treat an index as permission.
