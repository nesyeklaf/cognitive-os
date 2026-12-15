---
name: postmortem
description: >-
  Turn a production incident, failed rollout, or broken workflow run into
  systemic fixes. Build an evidence-backed timeline, identify contributing
  system conditions without personal blame, and reject vague "be more careful"
  follow-ups. USE WHEN: writing a post-incident review, analyzing a failed
  migration or deploy, or drawing lasting lessons from a session that went
  badly. NOT FOR: live P1 containment or pre-launch pre-mortems (resilience),
  isolating an active bug (debug), or auditing ongoing governance rules
  (earn-your-tokens).
---

# Postmortem

Analyze what made a failure possible, why detection and recovery took as long as they did, and which concrete system changes prevent a repeat.

## Core rules

1. **Focus on system conditions, not blame.** Treat human error as a symptom of missing defaults, misleading tools, missing checks, or unclear boundaries.
2. **Ground the timeline in evidence.** Tie every UTC timestamp, deploy, alert, and recovery action to a log, commit, or ticket. Mark missing data instead of guessing to fill gaps.
3. **Separate trigger, amplification, detection, and recovery.** A severe incident usually has one trigger plus separate gaps that let it spread, hid it from operators, or slowed rollback.
4. **Reject weak action items.** Reject "be more careful", "remind engineers", or "update docs" unless the item comes with a mechanical control: a changed default, an automated check, an alert, a rate limit, or an architecture fix. Limit the list to the 3 to 5 changes with the highest impact.

## Output

Provide five compact blocks:

- **Impact summary:** what broke, who or what was affected, for how long, and the immediate trigger.
- **Timeline:** UTC timestamps with observed events, alerts, and mitigation steps.
- **Contributing causes:** trigger, amplification factors, detection delay, and recovery friction.
- **What worked:** controls, alerts, or fallbacks that limited how far the failure spread.
- **Systemic actions:** 3 to 5 concrete changes. Each has one owner, the exact mechanical control, a verification check, and a ticket link. When drafting the issues, use [work-item](../work-item/SKILL.md).
