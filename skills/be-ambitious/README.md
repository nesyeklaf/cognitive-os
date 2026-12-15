# Be ambitious

Be ambitious rewrites a prompt to ask for better sources, methods and verification without adding to the task. This skill comes from [Attention Heads](https://www.attentionheads.ai/?utm_source=github&utm_medium=readme&utm_campaign=skills).

Adapted from a prompt that Felix Rieseberg of Anthropic shared.

## What it does

Before rewriting your prompt, it answers four questions for the task's field:

1. What would a top professional do here that you aren't asking for?
2. Which primary sources would they use instead of summaries?
3. Which specific methods and tools would they use?
4. What, other than you or the model, would show the result is right?

Review the rewritten prompt before you ask the agent to run it.

## Examples

```text
/be-ambitious Summarize the latest research on intermittent fasting.
```

```text
/be-ambitious Find out why our checkout page got slower last week.
```

## Install

Point your agent at the folder:

```text
Install the AI agent skill at https://github.com/DannyMac180/skills/tree/main/be-ambitious
```

Or copy `be-ambitious/` into your agent's skills directory. For Claude Code, that directory is `~/.claude/skills/`.
