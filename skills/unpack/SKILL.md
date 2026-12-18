---
disable-model-invocation: true
name: unpack
description: >-
  Explain a change, architecture, error or review to a reader without local context. Use unslop for editing prose and handoff for unfinished work.
---

# Explain the mechanism

Identify the reader and the decision they face. Assume competence and explain local context. Show what the component does, why the change matters and one real input or event traveling through it. For each issue give the trigger, mechanism and impact. Link volatile details to their source.

Use one name per concept. When names conflict, map aliases to the intended meaning and distinguish genuinely different roles. Respect existing project formats. Do not silently rename public contracts.

For a walkthrough, put enough context before the verdict to make it understandable. For a decision request, lead with the decision. Write separate versions only for requested audiences. Engineers need the mechanism and next action, leaders the decision and risk, customers the impact and confirmed timing. Protect private details and mark unknown commitments.

If a reader still cannot explain the central behavior, simplify the trace or draw a small diagram before adding background. End when the reader can act.
