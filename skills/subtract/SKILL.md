---
name: subtract
description: >-
  Cut along the natural seams of the stack, remove premature abstractions,
  wrappers, shadow caches, and contract drift, and protect deliberate empty
  space (Ma). USE WHEN: creating or pruning services, CLIs, interfaces, or
  wrappers, or adapting upstream API contracts or schemas to a minimal native
  shape. NOT FOR: system feedback loops (systems), mapping an unknown legacy
  repository before cutting (archaeology), live verification (prove), or governance
  or document pruning (earn-your-tokens).
---

# Subtract (Wu Wei)

Work with the language, runtime, upstream contract and domain. Before you add any layer, wrapper, or rewrite, ask what you can delete.

See [references/heuristics.md](references/heuristics.md) for named failure modes and heuristics.

## Compression rule

Keep the response itself short, at most 350 words. Never "refine" a bloated abstraction hierarchy by adding interfaces. Emit the Subtraction & Grain Audit directly.

## Workflow

1. **Beginner's eyes (*shoshin*).** Ignore sunk cost and question every layer, wrapper, cache, or domain-specific language (DSL).
2. **Grain friction.** Find where the design works against native idioms or departs from upstream behavior.
3. **Cut to the seam.** Collapse bloated internal wrappers into native types, tools, and APIs and a single source of truth (SSoT). Keep external and upstream contracts verbatim except where they are incompatible.
4. **Define *Ma*.** Name what not to abstract, wrap, or invent.

## Required output (Subtraction & Grain Audit)

Emit only these four compact sections:

1. **Verdict (1 line):** the core abstraction or layer that conflicts with native behavior and should be deleted.
2. **Delete / Keep Table:** `| Component / Layer | Grain Friction | Action (DELETE / COLLAPSE / KEEP) |`
3. **Direct Natural-Seam Design (max 5 bullets):** a simple design built on native types, tools, and APIs and one SSoT.
4. **Deliberate Non-Goals (*Ma*):** 2 or 3 things left unbuilt or unabstracted on purpose.

## Exceptions

When you edit files directly, make the cuts in the files first and end with a short **Cuts & *Ma*** note. When this skill runs with another skill, combine the checks without repeating sections.
