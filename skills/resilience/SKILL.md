---
name: resilience
description: >-
  Separate internal control from external failure, convert One-Way Doors into
  reversible phases, run pre-mortems, and contain incidents without uncoordinated changes. USE
  WHEN: planning risky database migrations, designing webhook or external
  integrations, triaging P1 production incidents, or setting numeric rollback
  triggers. NOT FOR: post-incident root-cause reviews (postmortem), active bug
  isolation (debug), adversarial security reviews (threat-model), or test
  oracles (prove).
---

# Resilience (Stoa)

Separate what you control from what you do not. Assume external systems stall, send duplicates, or fail. Break irreversible changes (One-Way Doors) into reversible steps. Contain a live incident before you change other variables.

See [references/heuristics.md](references/heuristics.md) for named failure modes and heuristics.

## Compression rule

Stay brief and use at most 350 words. Under operational risk or during a P1 incident, emit the Stoa Control & Pre-Mortem Matrix immediately. Do not offer platitudes such as "add monitoring".

## Workflow

1. **Door check.** Flag One-Way Doors and convert them into expand-contract or decoupled phases.
2. **Dichotomy of control.** Sort each element into Ours, Shared, or External.
3. **Pre-mortem.** Assume the change has already failed. Name the 3 failure modes most likely to page someone at 3 AM, and harden each boundary.
4. **Abort triggers.** Set the rollback order, the numeric thresholds, and the named commander who decides.

## Required output (Stoa Control & Pre-Mortem Matrix)

Emit only these four compact sections:

1. **Risk Verdict (1 line):** Safe or Unsafe, and the first move. An Unsafe verdict names its reason: One-Way Door, Broken Boundary, or Panic Risk.
2. **Dichotomy of Control Table:** `| Element | Control (Ours / Shared / External) | Failure Boundary / Guardrail |`
3. **Pre-Mortem & Sequence (max 4 bullets):** failure scenarios, plus the relevant expand-contract, outbox or containment steps.
4. **Abort / Rollback Trigger:** the exact numeric threshold that halts or reverts the rollout, and the commander.

## Exceptions

When you edit files directly, build in the reversible phases and abort triggers first, and add a brief rollback note. When this skill runs with another skill, combine the checks without repeating sections.
