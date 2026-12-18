---
disable-model-invocation: true
name: threat-model
description: >-
  Review trust boundaries and defensive controls for an authorized design, permission change, integration or data flow. Use review for general correctness.
---

# Assess trust boundaries

Work read-only. Name the protected assets, actors, actual permissions and scope. Trace where untrusted inputs or tool outputs reach a decision, data store or external action. Distinguish documented protections from observed enforcement.

Check relevant boundaries, including identity and tenant isolation, treatment of untrusted instructions, outbound access, parsing, file scope, secret handling, dependencies and resource limits. Follow each plausible failure from its precondition to the affected asset. Avoid unsupported findings and irrelevant checklists.

Prioritize by credible impact and exposure. Give the component or location, evidence, missing guarantee, minimal defensive change and a safe way to verify it. Prefer least privilege, isolation and enforcement at the owning boundary. State which environments or assumptions remain unexamined. Do not change systems or expand scope during a design review.
