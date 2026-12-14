---
name: unpack
description: >-
  Explain a technical review, diff, architecture, error, or dense message to a
  capable engineer who has zero prior context on that repo or topic. USE WHEN:
  an answer is too terse or cryptic, you jump into an unfamiliar MR or error,
  or you want a clear technical walkthrough without baby talk or quizzes.
  NOT FOR: mapping an unfamiliar repository before editing (archaeology),
  transferring unfinished work (handoff), spaced-repetition study
  (explain-this), or prose cleanup (unslop).
---

# Unpack

Explain technical work clearly to an engineer who knows software and operations well, yet has zero prior context on this specific repository, service, or merge request.

## Core rules

1. Assume technical competence and zero local context. Keep technical precision; never use baby talk or patronizing analogies, and never assume the reader knows what a local file, flag, pipeline job, or internal component does.
2. Context before verdict. Before naming a bug, severity, or recommendation, explain what the component currently does and why this change exists.
3. Unpack every local term, flag, config key, or acronym on first mention: state what it controls and what changes when you flip it.
4. Show the real mechanism. Walk through one concrete trace, input, or snippet from the actual artifact instead of dropping abstract labels.
5. Clarity beats brevity. Take the space needed so a fresh engineer understands the full picture without opening five other files. No quizzes, flashcards, or learner interviews.

## Structure

Follow this order (adapt headings to the topic):

1. **What this is and why it exists:** Plain baseline of the system, repo, or change in 2 to 4 sentences.
2. **What changed and how the parts interact:** Walk through the relevant files, flags, or steps in causal order, unpacking local terms inline.
3. **What actually breaks or matters:** For each finding or risk, show the exact trigger, what happens step by step, and the real impact in production, CI, or security.
4. **What to decide next:** State the concrete choice or next step if action is needed.
