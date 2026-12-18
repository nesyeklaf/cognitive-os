---
disable-model-invocation: true
name: archaeology
description: >-
  Map unfamiliar code before changing or retiring it. Trace ownership, callers and side effects. Use unpack for a single change.
---

# Understand the target before editing

Work read-only. If limited to supplied evidence, trace it directly and state what remains unverified. For a repository investigation check applicable instructions, documentation, build and dependency manifests, CI and relevant directories. Follow the input from the entry point through state changes and external effects. Identify who owns each fact and who relies on it.

Before calling a workaround dead, look for direct and indirect callers including configuration, reflection, scheduled jobs and external consumers. Inspect relevant history when available. Describe what would break if it disappeared and where evidence is missing.

Stop once you can explain where to make the change, how to build and verify it, and which invariants matter. Cite exact locations and distinguish commands found from checks actually run. Avoid reading unrelated directories.
