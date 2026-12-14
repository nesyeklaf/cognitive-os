---
name: work-item
description: >-
  USE WHEN: classifying, splitting, drafting or assessing the readiness of
  initiatives, epics, stories, bugs or tasks using behaviour examples.
  NOT FOR: prioritising outcomes, dispatching agents or reviewing code.
---

# Prepare one issue

Read [principles](references/principles.md), then just the applicable reference.
Choose by what the reader will need to prove, not the size of the diff.

| Question | Reference |
| --- | --- |
| Did the measurable outcome change? | [Initiative](references/initiative.md) |
| Do several behaviours now form a usable journey? | [Epic](references/epic.md) |
| Can a user achieve a specific result? | [Story](references/story.md) |
| Can we demonstrate a mismatch with expected behaviour? | [Bug](references/bug.md) |
| Does a bounded contribution pass a specific check? | [Task](references/task.md) |

1. Read the original, its links and the target repository. Check for an
   existing owner before creating or moving anything. Distinguish missing
   facts from decisions. Ask for the latter; investigate the former.
2. Use the heading list in the reference. Its example illustrates a fictional
   product, not a second template. State what must stay true and which
   outcome wins when goals compete. Try a nearby case not in the examples:
   can a stranger derive the result without asking the author?
3. For executable work, start from a clean checkout and the linked sources
   alone. Locate setup, constraints, known failure reproduction and regression
   checks in the target repo. Verify access to any private prerequisites.
   Name a plausible wrong result the evidence detects. Block on a missing
   decision or dependency; link the fix at its source, not a chat workaround.

Return the issue or proposed edit, its type and relationships, and **ready**
or **blocked** with the specific reason, owner and next check. Read back an
authorised edit; drafting grants no tracker permissions. Readiness is not
plan approval.
