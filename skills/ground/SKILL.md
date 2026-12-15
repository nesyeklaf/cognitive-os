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

1. **Inspect the primary source first.** Before you state how something behaves, check the installed binary with `--version` and `--help`, the source code or configuration file, the official specification or RFC, or a minimal live probe.
2. **Never fill gaps from memory without saying so.** If you cannot verify a flag, version, limit, default, or API behavior from a primary source right now, mark it as unverified. Never state an unchecked memory as fact.
3. **Separate observation from inference.** Keep what a file, specification, or command output literally says apart from what you conclude from it.
4. **Cite exact provenance.** Attach the exact file path and line range, the command and its version string, the commit SHA, or the official URL to every claim the answer depends on.

## Output

Lead with the direct grounded answer. Then sort every key claim into three short blocks, and omit any empty block:

- **Observed:** the exact fact with its primary source, such as file and line, command and version, commit SHA, or official specification URL.
- **Inferred:** a conclusion drawn from observed facts, with the assumption that links them.
- **Unverified:** claims not checked against a primary source, each with the exact command or source that would settle it.
