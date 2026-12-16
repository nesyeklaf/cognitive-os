---
name: resilience
description: >-
  Contain an active incident or plan a reversible rollout, migration or integration. Use postmortem for retrospective analysis.
---

# Contain harm and preserve recovery

During an incident, identify the affected users, verify who controls changes and contain ongoing harm. Coordinate before altering more variables. Preserve diagnostic evidence. Check that rollback is safe under the current data state. Stay within authority.

For a proposed change, trace internal, shared and external dependencies. Identify the point where recovery becomes difficult. Test likely failures such as stalls, duplicates, partial writes and late events. Stage irreversible work so old and new behavior can coexist until migration, validation and recovery are proven.

State the first safe action, the observable signal to stop or continue, who can decide, recovery order and how to verify service and data afterward. Derive thresholds from service objectives, measured baselines and available capacity. If ownership or limits are missing, name the gap and how to establish them. Never invent them.

See [examples](references/heuristics.md) for delivery and migration choices.
