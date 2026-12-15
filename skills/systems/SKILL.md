---
name: systems
description: >-
  Before changing a socio-technical system, trace whole-part boundaries,
  reinforcing feedback loops, Donella Meadows' leverage points, and spillover
  across the four quadrants I, It, We, and They. USE WHEN: decomposing
  architecture, tracing feedback loops, finding leverage points, checking
  second-order effects, or boundary spillover across I/It/We/They. NOT FOR:
  mapping an unfamiliar codebase before editing (archaeology), timeline
  compression (be-superintelligent), logical fallacy audits (stress-test), or
  governance or document pruning (earn-your-tokens).
---

# Systems (Holon)

Treat each component as a system in its own right and as part of a larger system. A local fix that ignores the parent's boundaries or the spillover causes worse failures in neighboring components.

See [references/heuristics.md](references/heuristics.md) for domain language, named failure modes, and heuristics.

## Compression rule

Emit a short Holon Card of at most 350 words. Write no filler. Every line names a concrete boundary, loop, or leverage point.

## Workflow

1. **Locate the holon.** Name the parent system and the boundary that protects it. State what the component must not own (Chesterton's Fence).
2. **Trace loops.** Map reinforcing loops (R) and balancing loops (B), such as retry storms, batch spirals, coordination drag, and goal displacement.
3. **Four-sides spillover.** Check the four sides I, It, We, and They. Flag hidden debt on They (operations), I (comprehension), or It (stability).
4. **High leverage.** Replace parameter tweaks with information flows, backpressure, incentive rules, or clean seams.

## Required output (Holon Card)

Emit only these 4 sections:

1. **Verdict (1 line):** Proceed, Reject, or Redirect, plus the root diagnosis.
2. **Holon & Boundary Check:** the parent whole and the violated boundary or Chesterton's Fence.
3. **Loop & 4-Sides Table:** `| Loop / Side | Mechanism | Debt Created |`. Each row names a loop as R or B, or a side as I, It, We, or They.
4. **Higher-Leverage Intervention (max 3 bullets):** the structural move that replaces the local patch.

## Exceptions

When you edit files directly, respect the parent boundaries first and add a brief note. When this skill runs with another skill, set the boundaries first and combine the checks without repeating sections.
