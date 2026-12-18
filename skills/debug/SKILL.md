---
disable-model-invocation: true
name: debug
description: >-
  Reproduce and isolate a specific failure, fix its cause and verify regression coverage. Use resilience during a live incident and prove for broader test design.
---

# Diagnose before changing behavior

Capture the command, revision, inputs and observed versus expected result. If local reproduction fails, identify the missing signal or environment difference. Avoid speculative production edits.

Reduce the case to the failing path or revision. Preserve a failing control. Change one variable at a time. State what each competing explanation predicts for the same experiment. For example, a leaked setting follows test order while a stale fixture can fail in isolation. Remove temporary probes you introduced. A retry alone cannot establish a fix.

When authorized, fix the cause and run the smallest regression check that fails for the original reason and passes after the change. Verify affected callers. Report the mechanism, location, decisive before-and-after evidence and any remaining uncertainty.
