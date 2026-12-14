---
name: unpack
description: >-
  Explain a technical review, diff, architecture, error, or dense message to a
  capable engineer with zero prior context, rectify conflicting terminology
  (Zhengming), calibrate multi-audience updates (Eng, Exec, Customer), and
  clear cognitive debt with human-owned causal models. USE WHEN: an answer is
  too terse or cryptic, terms conflict across docs/code, writing multi-audience
  updates, or onboarding humans onto uncomprehended agent-written code. NOT
  FOR: numbered RFD files and validation (rfd), mapping an unfamiliar repo
  before editing (archaeology), transferring unfinished work (handoff), logic
  audits (stress-test), or AI-slop prose cleanup (unslop).
---

# Unpack

Explain technical work clearly to an engineer who knows software and operations well, yet has zero prior context on this specific repository, service, or merge request. Also rectify overloaded terms and calibrate technical updates to the right audience altitude (see [Phronesis heuristics](references/phronesis-heuristics.md)).

## Core rules

1. **Assume technical competence and zero local context.** Keep technical precision; never use baby talk or patronizing analogies, and never assume the reader knows what a local file, flag, pipeline job, or internal component does.
2. **Context before verdict.** Before naming a bug, severity, or recommendation, explain what the component currently does and why this change exists.
3. **Unpack and rectify terminology (*Zhèngmíng*).** Unpack every local term, flag, config key, or acronym on first mention. When a doc or codebase uses conflicting aliases for the same concept, include a compact `Old / Ambiguous | Canonical | Cut or Relocate` table where every row makes one unambiguous decision (keep, verb-only, relocate, or cut) and use the canonical term consistently.
4. **Show the real mechanism.** For technical walkthroughs, walk through one concrete trace, input, or snippet from the actual artifact instead of dropping abstract labels. Never invent hypothetical numbers, timings, or unapproved commitments when drafting incident or executive updates; use `[brackets]` for missing facts.
5. **Calibrate altitude and human ownership (Decision First / BLUF).** When drafting multi-audience updates, split cleanly by what each audience decides and open each update on line 1 with the decision or action needed: Eng (seam/mechanism, contract, explicit `Owner: [name]`), Exec (decision ask first, SLA/impact/risk, zero internal implementation noise), Customer (impact, benefit, date). For uncomprehended agent-written code, pair the walkthrough with a 1-screen causal model a human can explain unaided (Whiteboard Test). No quizzes or flashcards.
6. **Clarity beats brevity.** Take the space needed so a fresh reader understands the full picture without opening five other files.

## Structure

Follow this order for technical walkthroughs (adapt for multi-audience updates or terminology cleanups):

1. **What this is and why it exists:** Plain baseline of the system, repo, or change in 2 to 4 sentences (plus canonical terms table if synonyms conflict).
2. **What changed and how the parts interact:** Walk through the relevant files, flags, or steps in causal order, unpacking local terms inline.
3. **What actually breaks or matters:** For each finding or risk, show the exact trigger, what happens step by step, and the real impact in production, CI, or security.
4. **What to decide next:** State the concrete choice or next step if action is needed (split by audience when preparing multi-audience updates).
