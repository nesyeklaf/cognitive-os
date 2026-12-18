---
disable-model-invocation: true
name: subtract
description: >-
  Simplify an existing abstraction, interface, dependency or wrapper. Use convergence for task scope and earn-your-tokens for instructions.
---

# Simplify the implementation

Identify the required behavior, callers and reason each layer exists. Check compatibility, stored data, error handling, authorization, observability and ownership before cutting anything. Ignore sunk cost.

Compare the smallest native implementation with the current one. Look for duplicated contracts, caches, state, naming translations or pass-through wrappers. Prefer one authoritative representation. Keep adapters that protect a real boundary, isolate a dependency or make unsafe states harder to reach. Keeping the current design can be correct.

Show what changes, what stays and why. Name deliberate exclusions only where they prevent likely rework. For authorized edits migrate callers, preserve externally required behavior and check a representative success and failure. Remove superseded code only once its responsibilities are covered.
