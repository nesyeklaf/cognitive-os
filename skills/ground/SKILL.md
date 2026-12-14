---
name: ground
description: >-
  Verify technical claims against primary sources before answering, planning,
  or recommending tools, flags, APIs, or versions. Separate observed facts
  from inferences and unverified assumptions, and cite exact provenance. USE
  WHEN: checking CLI flags, library behavior, RFC or protocol rules, version
  compatibility, or any claim where guessing from memory could mislead. NOT
  FOR: designing automated test suites (prove), auditing logical fallacies
  (stress-test), or mapping a full repository (archaeology).
---

# Ground

Verify technical claims against primary sources instead of answering from stale memory or secondary summaries.

## Core rules

1. **Inspect the primary source first.** Check the installed binary (`--version`, `--help`), the actual source code or config file, the official specification/RFC, or a live minimal probe before stating how something behaves.
2. **Ban silent memory-fill.** If you cannot verify a flag, version, limit, default, or API behavior from a primary source right now, mark it explicitly as **unverified**. Never state an unchecked memory as fact.
3. **Separate observation from inference.** Keep what a file, spec, or command output literally says distinct from what you conclude from it.
4. **Cite exact provenance.** Attach the exact file path and line range, command plus version string, commit SHA, or official URL to every load-bearing claim.

## Output

Lead with the direct grounded answer, then classify every key claim into three short blocks (omit empty blocks):

- **Observed:** exact fact plus primary source (file and line, command and version, commit SHA, or official spec URL).
- **Inferred:** conclusion drawn from observed facts, stating the assumption linking them.
- **Unverified:** claims not checked against a primary source and the exact command or source that would settle each one.
