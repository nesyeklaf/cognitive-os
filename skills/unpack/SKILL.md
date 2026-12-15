---
name: unpack
description: >-
  Explain a technical review, diff, architecture, error, or dense message to a
  capable engineer with no prior context. Rectify conflicting terminology
  (Zhengming), write separate updates for Eng, Exec, and Customer audiences,
  and explain cause and effect in terms people can repeat unaided. USE WHEN: an
  answer is too terse or cryptic, terms conflict across documentation or code, writing
  multi-audience updates, or explaining unfamiliar agent-written code. NOT FOR: numbered RFD files and validation
  (rfd), mapping an unfamiliar repository before editing (archaeology),
  transferring unfinished work (handoff), logic audits (stress-test), or
  AI-slop prose cleanup (unslop).
---

# Unpack

Explain technical work to an engineer who knows software and operations well but has no prior context on this repository, service, or merge request. Resolve ambiguous terms and tailor each update to its readers. See [Phronesis heuristics](references/phronesis-heuristics.md).

## Core rules

1. **Assume technical competence and zero local context.** Keep technical precision. Never use baby talk or patronizing analogies. Never assume the reader knows what a local file, flag, pipeline job, or internal component does.
2. **Context before verdict.** Before you name a bug, severity, or recommendation, explain what the component currently does and why this change exists.
3. **Unpack and rectify terminology (*Zhèngmíng*).** Explain every local term, flag, configuration key, or acronym at first mention. When a document or codebase uses conflicting aliases for the same concept, include a compact `Old / Ambiguous | Canonical | Cut or Relocate` table. Each row makes one clear decision: keep, verb-only, relocate, or cut. Then use the canonical term everywhere.
4. **Show the real mechanism.** In a technical walkthrough, go through one concrete trace, input, or snippet from the actual artifact instead of naming abstract labels. When you draft incident or executive updates, never invent numbers, timings, or commitments that nobody approved. Mark missing facts with `[brackets]`.
5. **Put the decision first (BLUF).** When you draft updates for several audiences, split them by what each audience decides. Open each update on line 1 with the decision or action needed:
   - Eng gets the seam or mechanism, the contract, and an explicit `Owner: [name]`.
   - Exec gets the requested decision first, then SLA, impact, and risk, with no internal implementation detail.
   - Customer gets impact, benefit, and date.

   For agent-written code that nobody understands yet, pair the walkthrough with a one-screen causal model that a human can explain without help. This is the Whiteboard Test. Do not use quizzes or flashcards.
6. **Clarity beats brevity.** Take the space a fresh reader needs to understand the whole change without opening five other files.

## Structure

Follow this order for technical walkthroughs. Adapt it for multi-audience updates or terminology cleanups.

1. **What this is and why it exists:** a plain description of the system, repository, or change in 2 to 4 sentences, plus the canonical terms table if synonyms conflict.
2. **What changed and how the parts interact:** the relevant files, flags, or steps in causal order, with local terms explained where they appear.
3. **What actually breaks or matters:** for each finding or risk, the exact trigger, what happens step by step, and the real impact in production, CI, or security.
4. **What to decide next:** the concrete choice or next step if action is needed, split by audience for multi-audience updates.
