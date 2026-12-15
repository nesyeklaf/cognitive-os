# Earn your tokens

Earn your tokens tests whether instructions help an agent complete a task. It replaces rules a machine can enforce with code, types, lint checks or tests. It then compares results with and without the remaining text.

This adaptation of the [Attention Heads](https://www.attentionheads.ai/?utm_source=github&utm_medium=readme&utm_campaign=skills) skill does not set `disable-model-invocation: true` in [its metadata](SKILL.md).

Inspired by [Lauren Tan (@poteto)](https://x.com/poteto/status/2128595523787431957).

## What it does

1. **Inventory.** Record the byte size of each instruction file, rule set and skill. Classify each claim. Remove what the code already says, automate enforceable rules and test whether the rest helps.
2. **Enforce and prune.** Check that each new test or rule passes on the clean repository and detects a violation before deleting the corresponding prose. Shorten the root instructions.
3. **Run a blinded comparison.** Follow the [ablation protocol](./references/ablation-protocol.md). Set the deletion rule in advance. Run three isolated trials for each of three commits with different instructions: full, domain-only and minimal. Check transcripts for leaks and unopened files. A separate model grades anonymized changes alongside automated tests of the results.
4. **Report and apply the rule.** Compare median scores, list which files the agents opened and show where more text helped or hurt. Delete instructions that fail the rule. Turn repeated failure cases into tests, types or lint checks.

## Example

```text
/earn-your-tokens
```

## Install

Point your agent at the folder:

```text
Install the AI agent skill at https://github.com/DannyMac180/skills/tree/main/earn-your-tokens
```

Or copy `earn-your-tokens/` into your agent's skills directory. For Claude Code, that is `~/.claude/skills/`; for Codex, `~/.agents/skills/`.
