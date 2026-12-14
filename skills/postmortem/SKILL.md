---
name: postmortem
description: >-
  Turn a production incident, failed rollout, or broken workflow run into
  systemic fixes. Build an evidence-backed timeline, identify contributing
  system conditions without personal blame, and reject vague "be more careful"
  follow-ups. USE WHEN: writing a post-incident review, analyzing a failed
  migration or deploy, or extracting durable lessons after a painful session.
  NOT FOR: live P1 containment or pre-launch pre-mortems (resilience), isolating an
  active bug (debug), or auditing ongoing governance rules (earn-your-tokens).
---

# Postmortem

Analyze what made a failure possible, why detection and recovery took as long as they did, and which concrete system changes prevent recurrence.

## Core rules

1. **Focus on system conditions, not blame.** Treat human error as a symptom of missing defaults, misleading tools, missing checks, or unclear boundaries.
2. **Ground the timeline in evidence.** Anchor timestamps (UTC), deploys, alerts, and recovery actions to logs, commits, or tickets. Mark missing data explicitly instead of filling gaps by guessing.
3. **Separate trigger, amplification, detection, and recovery.** Most severe incidents have one trigger plus separate gaps that let it spread, hid it from operators, or slowed rollback.
4. **Reject weak action items.** Ban "be more careful", "remind engineers", or "update docs" unless paired with a mechanical control (default change, automated check, alert, rate limit, or architecture fix). Cap actions to the 3 to 5 highest-impact changes.

## Output

Provide five compact blocks:

- **Impact summary:** what broke, who or what was affected, duration, and immediate trigger.
- **Timeline:** UTC timestamps with observed events, alerts, and mitigation steps.
- **Contributing causes:** trigger, amplification factors, detection delay, and recovery friction.
- **What worked:** controls, alerts, or fallbacks that limited blast radius.
- **Systemic actions:** 3 to 5 concrete changes, each with one owner, the exact mechanical control, a verification check, and a ticket link (use [work-item](../work-item/SKILL.md) if drafting issues).
