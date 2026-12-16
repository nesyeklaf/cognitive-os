---
name: debug
description: >-
  Reproduce and isolate a specific failure, fix its cause and verify regression coverage. Use resilience during a live incident and prove for broader test design.
---

# Diagnose before changing behavior

Capture the command, revision, inputs and observed versus expected result. If local reproduction fails, identify the missing signal or environment difference. Avoid speculative production edits.

Reduce the case to the failing path or revision. Use a minimal input, component run or bisect when appropriate. For each hypothesis identify a discriminating observation and what would rule it out. Change one variable at a time. Remove temporary probes you introduced. A retry alone cannot establish a fix.

When authorized, fix the cause and run the smallest regression check that fails for the original reason and passes after the change. Verify affected callers. Report the mechanism, location, decisive before-and-after evidence and any remaining uncertainty.
