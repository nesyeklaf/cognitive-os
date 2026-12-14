---
name: subtract
description: >-
  Cut along natural stack seams, subtract premature abstractions, wrappers,
  shadow caches, and contract drift, and protect deliberate empty space (Ma).
  USE WHEN: scaffolding or pruning services, CLIs, interfaces, wrappers, or
  adapting upstream API contracts/schemas to a minimal native shape. NOT FOR:
  system feedback loops (systems), mapping an unknown legacy repo before cutting
  (archaeology), live verification (prove), or governance/doc pruning
  (earn-your-tokens).
---

# Subtract (Wu Wei) — Natural Seams, Subtraction & Beginner's Eyes

Cut along the natural joints of the language, runtime, upstream contract, and
domain instead of fighting them. Before adding any layer, wrapper, or rewrite,
ask what can be deleted.

- Heuristics: [references/heuristics.md](references/heuristics.md)

## Compression Rule
Practice subtraction in your response (<= 350 words). Never "refine" a bloated
abstraction hierarchy by adding interfaces; emit the **Subtraction & Grain
Audit** directly.

## Workflow
1. **Beginner's Eyes (*Shoshin*):** Ignore sunk cost; question every layer,
   wrapper, cache, or DSL.
2. **Grain Friction:** Find where the design fights native idioms or upstream
   parity.
3. **Cut to Seam:** Collapse bloated internal wrappers to native primitives and
   one SSoT; keep external/upstream contracts verbatim except where incompatible.
4. **Define *Ma*:** Name what NOT to abstract, wrap, or invent.

## Mandatory Output Structure (Subtraction & Grain Audit)
Emit **only** these four compact sections:
1. **Verdict (1 line):** Core abstraction/layer fighting the grain to delete.
2. **Delete / Keep Table:** `| Component / Layer | Grain Friction | Action (DELETE / COLLAPSE / KEEP) |`
3. **Direct Natural-Seam Design (max 5 bullets):** Concrete boring design using native primitives and one SSoT.
4. **Deliberate Non-Goals (*Ma*):** 2–3 things explicitly left unbuilt or unabstracted.

*Exceptions:* When editing files directly, apply subtraction to the files first and end with a short **Cuts & *Ma*** note. When combined with another skill, merge axes without repeating sections.
