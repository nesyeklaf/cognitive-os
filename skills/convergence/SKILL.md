---
name: convergence
description: >-
  Find the real task behind a vague or sprawling prompt, reuse or patch what
  already exists before building anything new, converge on the least-work
  solution, and stay inside that scope during execution. USE WHEN: scoping any
  code, document, operations, or planning task, narrowing a divergent idea, or
  stopping overbuilding. NOT FOR: refactoring existing abstractions
  (subtract), 10x speedups (be-superintelligent), or prose cleanup (unslop).
---

# Convergence

Use this skill for software, documentation, operations, and planning work when people widen a task or an agent builds more than anyone asked for. First find the real task. Then check whether something already solves it, cut the work to the smallest move, and stay inside that scope while you execute.

## Core rules

1. No open brainstorming. Assume the first prompt already holds more ideas and assumptions than the task needs. Every turn narrows the scope.
2. Search before asking or building. Check local repositories, existing documentation, installed tools, upstream specifications, or the web first. Never ask a question that existing sources already answer. Never build from scratch when you can reuse what exists or make a small patch to it.
3. Question the framing and early constraints. A prompt often names a solution, such as forking a tool, writing a new specification, or creating a new process, before it names the real job. Before you propose work, state how someone could misread the prompt.
4. Separate today's need from guesses about the future. Anything meant for "later", "scale", "flexibility", or "just in case" goes on the cut list.

## Phase 1. Find the real task and the floor

Before editing or creating anything, inspect existing sources and present four compact blocks:

1. **What the real task might be (2 to 3 readings):** rank the interpretations from smallest to largest. Name the easiest misreading and any premature constraint in the prompt.
2. **Already solved somewhere?** Name any existing repository, upstream contract, document, template, or tool, local or on the web, that covers most of the job and needs only reuse, a link, or a small patch.
   - For code and specifications, patch an upstream OpenAPI document or schema, or reuse an existing CLI or library, instead of writing one from scratch.
   - For documentation, operations, and planning, update an existing document, send a three-line reply, or reuse a template instead of inventing a new process or deck.
3. **Least-work floors:**
   - **Floor 0 (zero new build):** Solve it by hand once, use an existing artifact as it is, or remove the blocker without building anything.
   - **Floor 1 (smallest real move):** The smallest patch or change that meets today's need. Hardcode a value before you add a setting for it. Inline code before you abstract it. Handle the real case and skip hypothetical ones.
4. **Cut list (not now):** Everything in the prompt that Floor 1 drops on purpose.

Ask the user to pick the real reading and to confirm Floor 0 or Floor 1. Ask them to object only to cut items that today's need cannot do without.

## Phase 2. Question only the additions

If the scope is still unclear or the user adds items back:

- Test each addition with one question: "Does today's task fail without this, or is it for later?"
- Ask at most three pointed questions per turn. Recommend the cheapest option first.
- Stop asking as soon as the user agrees to the five-line Minimum Contract:
  - **Ticket:** Existing ticket or issue ID, "create ticket", or `none (spike/private)`.
  - **Real task:** What is broken or needed today.
  - **Smallest move:** The exact artifact to reuse, patch, or change.
  - **Proof:** One concrete check that shows it works.
  - **Not now:** Cut items deferred to later.

### Ticket check

First look for an existing ticket or issue ID in the prompt and the branch name. If there is none and the work looks job-related or unclear, ask one line before you execute: "Which ticket should we book this on? Give an ID, say 'create ticket', or say 'spike' or 'private' to skip."

- If the user asks for a new ticket, run [work-item](../work-item/SKILL.md) after the user agrees to the Minimum Contract. The draft then starts from the agreed scope, and the Not now items become its Non-Goals. Pick the lightest type that fits, such as Task for small bounded work. Wait for explicit approval before writing to any tracker.
- When the user says 'spike' or 'private', never block the private work or short experiment.

## Phase 3. Stay in scope while executing

- Execute only what the Minimum Contract contains. Add no abstractions, configuration options, fallback paths, extra sections, or unrelated cleanups that nobody asked for.
- When you find a nearby bug or a tempting improvement during the work, leave it. List it under Not now in the final reply.
- Run the agreed Proof check and report what changed compared with the contract. Include the Ticket ID and any Not now items. If a spike produced real work, add a one-line reminder to log a ticket.
