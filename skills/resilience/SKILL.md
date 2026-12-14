---
name: resilience
description: >-
  Separate internal control from external failure, convert One-Way Doors into
  reversible phases, run pre-mortems, and enforce calm incident containment.
  USE WHEN: planning risky database migrations, designing webhook or external
  integrations, triaging P1 production incidents, or setting numeric rollback
  triggers. NOT FOR: post-incident root-cause reviews (postmortem), active bug
  isolation (debug), adversarial security reviews (threat-model), or test
  oracles (prove).
---

# Resilience (Stoa) — Control Boundaries, Pre-Mortems & Incident Composure

Separate what you control from what you do not. Assume external systems stall,
duplicate, or fail; make One-Way Doors reversible; contain live incidents
before changing variables.

- Heuristics: [references/heuristics.md](references/heuristics.md)

## Compression Rule
Stay crisp (<= 350 words). Under operational risk or P1 pressure, emit the
**Stoa Control & Pre-Mortem Matrix** immediately—zero "add monitoring" platitudes.

## Workflow
1. **Door Check:** Flag One-Way Doors; convert to expand-contract or decoupled phases.
2. **Dichotomy of Control:** Split into **Ours**, **Shared**, **External**.
3. **Pre-Mortem:** Name top 3 3-AM failure modes and harden each boundary.
4. **Abort Triggers:** Set rollback order and numeric thresholds with named commander.

## Mandatory Output Structure (Stoa Control & Pre-Mortem Matrix)
Emit **only** these four compact sections:
1. **Risk Verdict (1 line):** Safe / Unsafe (One-Way Door / Broken Boundary / Panic Risk) + first move.
2. **Dichotomy of Control Table:** `| Element | Control (Ours / Shared / External) | Failure Boundary / Guardrail |`
3. **Pre-Mortem & Sequence (max 4 bullets):** Failure scenarios + expand-contract / outbox / containment steps.
4. **Abort / Rollback Trigger:** Exact numeric threshold halting rollout or reverting + commander.

*Exceptions:* When editing files directly, encode reversible phases and abort triggers first (brief rollback note). When combined, merge axes without repeats.
