---
name: systems
description: >-
  Trace whole-part boundaries, reinforcing feedback loops, Meadows leverage
  points, and four-quadrant spillover before changing a socio-technical system.
  USE WHEN: decomposing architecture, tracing feedback loops, finding leverage
  points, checking second-order effects, or boundary spillover across I/It/We/They.
  NOT FOR: mapping an unfamiliar codebase before editing (archaeology),
  timeline compression (be-superintelligent), logical fallacy audits (stress-test), or
  governance/doc pruning (earn-your-tokens).
---

# Systems (Holon) — Systems Thinking, Holarchy & Leverage Points

Every component is a **whole** nested in a parent system. Local fixes ignoring
parent boundaries or spillover manufacture worse failures one hop away.

- Heuristics: [references/heuristics.md](references/heuristics.md)

## Compression Rule
Emit a tight **Holon Card** (<= 350 words). No filler; every line names a
concrete boundary, loop, or lever.

## Workflow
1. **Locate the Holon:** Name parent whole, boundary, and Chesterton's Fence
   (what it must NOT own).
2. **Trace Loops:** Map reinforcing (`R`) / balancing (`B`) loops (retry storms,
   batch spirals, coordination drag, goal displacement).
3. **4-Sides Spillover (`I/It/We/They`):** Flag hidden debt on `They` (ops),
   `I` (comprehension), or `It` (stability).
4. **High Leverage:** Replace parameter tweaks with information flows,
   backpressure, incentive rules, or clean seams.

## Mandatory Output Structure (Holon Card)
Emit **only** these 4 sections:
1. **Verdict (1 line):** Proceed / Reject / Redirect + root diagnosis.
2. **Holon & Boundary Check:** Parent whole, violated boundary / Chesterton's Fence.
3. **Loop & 4-Sides Table:** `| Loop / Side | Mechanism | Debt Created |` (`R`/`B` + `I`, `It`, `We`, `They`).
4. **Higher-Leverage Intervention (max 3 bullets):** Structural move replacing the local patch.

*Exceptions:* When editing files directly, honor parent boundaries first and add a brief note. When combined, set boundaries first and merge axes without repeats.
