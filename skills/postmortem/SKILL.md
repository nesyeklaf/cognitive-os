---
disable-model-invocation: true
name: postmortem
description: >-
  Learn from a finished incident, failed rollout or workflow. Use resilience for containment and debug for a current defect.
---

# Learn from a failure

Identify impact, duration, affected users and immediate trigger. Build a timeline from logs, checks, commits or tickets. Preserve time zones, normalize to UTC when known and mark gaps or conflicting evidence.

Separate the trigger from conditions that amplified the failure, delayed detection or obstructed recovery. Explain which controls helped. Treat human errors as evidence about defaults and feedback. Do not assign blame.

Prioritize actions that prevent recurrence, reduce impact or shorten recovery. Give each a concrete change and a way to verify it. Use a known owner or ticket when available. Mark missing decisions instead of inventing details. A reminder alone rarely changes behavior. Draft follow-up issues only when requested, using `work-item` if available.
