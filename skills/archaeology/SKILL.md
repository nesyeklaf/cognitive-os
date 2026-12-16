---
name: archaeology
description: >-
  Map unfamiliar code before changing or retiring it. Trace ownership, callers and side effects. Use unpack for a single change.
---

# Understand the target before editing

Work read-only. Check applicable instructions, documentation, build and dependency manifests, CI and the relevant directory structure. Start from the actual entry point. Follow the input through state changes and external effects. Identify who owns the data and which contracts other components rely on.

Before calling a workaround dead, look for direct and indirect callers including configuration, reflection, scheduled jobs and external consumers. Inspect relevant history when available. Describe what would break if it disappeared and where evidence is missing.

Stop once you can explain where to make the change, how to build and verify it, and which invariants matter. Cite exact locations and distinguish commands found from checks actually run. Avoid reading unrelated directories.
