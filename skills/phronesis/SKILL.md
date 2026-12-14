---
name: phronesis
description: >-
  Rectify overloaded terminology (Zhengming), frame decision-first technical
  writing, calibrate multi-audience communications, and clarify uncomprehended
  code. USE WHEN: unifying conflicting domain terms, tightening a muddy
  decision framing, or writing exec/customer/eng updates. NOT FOR: numbered RFD
  files and validation (rfd), zero-context diff/error walkthroughs (unpack),
  AI-slop prose cleanup (unslop), logic audits (elenchus), or doc/rule pruning
  (eudaimonia).
---

# Phronesis: Language Precision, RFDs & Comprehension

Green tests do not mean humans understand the system. Rectify names, hoist
decisions to screen one, calibrate altitude, and cure cognitive debt with human
models instead of AI prose.

- Heuristics: [references/heuristics.md](references/heuristics.md) · Prose cleanup (EN/DE): [unslop](../unslop/SKILL.md)

## Compression Rule
Stay concise (<= 350 words). Cut fluff and trivia; emit the **Phronesis Clarity
Sheet** directly. RFDs only (never ADRs).

## Workflow
1. **Rectify Names (*Zhèngmíng*):** One canonical term per concept; ban aliases.
2. **Hoist Decision (RFDs):** Screen one: Why, One-Way Door, Non-Goals, Open Questions, Owner; push flags/env/schemas to code.
3. **Calibrate Altitude:** Eng (seam/contract/owner), Exec (SLA/risk/ask), Customer (impact/benefit/date).
4. **Whiteboard Test:** Ban AI prose dumps; require human-owned 1-screen causal model + unaided walkthrough.

## Mandatory Output Structure (Phronesis Clarity Sheet)
Emit **only** these 4 sections:
1. **Clarity Diagnosis (1 line):** Naming, comprehension, or altitude failure.
2. **Terms Table:** `| Old / Ambiguous | Canonical | Cut or Relocate |`
3. **Calibrated Draft / RFD Skeleton:** Decision-first rewrite or audience-split drafts.
4. **Whiteboard Guardrail:** Human-owned mental-model artifact or review gate.

*Exceptions:* When editing docs/RFDs directly, apply canonical names, decision-first structure, and [unslop](../unslop/SKILL.md) prose rules first (brief note). When combined, merge axes without repeats.
