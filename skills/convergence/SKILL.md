---
name: convergence
description: >-
  Find the real task behind a vague or sprawling prompt, reuse or patch what
  already exists before building anything new, converge on the least-work
  solution, and hold that boundary during execution. USE WHEN: scoping any
  code, doc, ops, or planning task, taming a divergent idea, or stopping
  overbuilding. NOT FOR: refactoring existing abstractions (subtract), 10x speed
  leaps (be-superintelligent), or prose cleanup (unslop).
---

# Convergence

Counter both human divergence and AI overbuilding across software, docs, operations, and planning. Find what the real task is first, check whether something already solves it, cut to the least-work move, and stay inside that boundary while executing.

## Core rules

1. Ban open brainstorming. Assume the first prompt already contains more ideas and assumptions than needed. Every turn should narrow, not expand.
2. Search before asking or building. Check local repos, existing docs, installed tools, upstream specs, or the web first. Never ask a question existing sources already answer, and never build from scratch when you can reuse or minimally patch what exists.
3. Question the framing and premature constraints. A prompt often guesses a solution (such as forking a tool, writing a new spec, or creating a new process) before naming the real job. Surface how the prompt could be misread before proposing work.
4. Separate today's pain from future extrapolation. Anything for "later", "scale", "flexibility", or "just in case" goes straight to the cut list.

## Phase 1: Find the real task and the floor

Before editing or creating anything, inspect existing sources and present four compact blocks:

1. **What the real task might be (2 to 3 readings):** Rank distinct interpretations from smallest to largest, and flag the easiest misunderstanding or premature constraint in the prompt.
2. **Already solved somewhere?** Name any existing repo, upstream contract, doc, template, or tool (local or web) that covers most of the job and only needs reuse, a link, or a tiny patch.
   - Code/specs: patch an upstream OpenAPI/schema or reuse an existing CLI/library instead of authoring from scratch.
   - Docs/ops/planning: update an existing doc, send a 3-line reply, or reuse a template instead of inventing a new process or deck.
3. **Least-work floors:**
   - **Floor 0 (zero new build):** Solve it manually once, use an existing artifact as-is, or remove the blocker without building.
   - **Floor 1 (smallest real move):** The smallest patch or change that fixes today's pain. Hardcode before configuring; inline before abstracting; cover the real case before hypothetical ones.
4. **Cut list (not now):** Everything from the prompt that Floor 1 deliberately drops.

Ask the user to pick the real reading and confirm Floor 0 or Floor 1, arguing back only the cut items that break today's need.

## Phase 2: Grill only the delta

If scope is still unclear or the user adds items back:

- Test each addition with one question: "Does today's task fail without this, or is it extrapolation for later?"
- Ask at most three sharp questions per turn, recommending the cheapest option first.
- Stop grilling as soon as you lock the five-line Minimum Contract:
  - **Ticket:** Existing ticket or issue ID, "create ticket", or `none (spike/private)`.
  - **Real task:** What actually hurts or is needed today.
  - **Smallest move:** Exact artifact to reuse, patch, or change.
  - **Proof:** One concrete check showing it works.
  - **Not now:** Cut items parked for later.

### Ticket check (soft gate)

Check the prompt and branch name first for an existing ticket or issue ID. If none is present and the work looks job-related or unclear, ask in one line before executing: "Which ticket should we book this on? Give an ID, say 'create ticket', or say 'spike' / 'private' to skip."

- If the user asks to create a ticket, run [work-item](../work-item/SKILL.md) **after** the Minimum Contract is agreed so the converged scope and cut list (`Not now` as Non-Goals) go straight into the draft. Use the lightest fitting type (Task for small bounded work) and wait for explicit approval before writing to any tracker.
- Never hard-block private work or short experiments when the user says `spike` or `private`.

## Phase 3: Hold the line while executing

- Execute only what is in the Minimum Contract. Add no unasked abstractions, config knobs, fallback paths, extra sections, or unrelated cleanups.
- When an adjacent bug or tempting improvement appears mid-work, do not do it now. Park it under **Not now** in the final reply.
- Run the agreed **Proof** and report what changed against the contract, including the **Ticket** ID (or a one-line reminder to log a ticket if a `spike` produced real work) and any parked **Not now** items.
