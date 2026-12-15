# Be delusional

Be delusional rewrites a prompt to demand a 10x to 100x improvement and a test or measurement that can verify it. This skill comes from [Attention Heads](https://www.attentionheads.ai/?utm_source=github&utm_medium=readme&utm_campaign=skills).

Inspired by [Lauren Tan (@poteto)](https://x.com/poteto/status/2126754224843473374):

> your prompts should feel a little delusional
>
> - make this 100x faster
> - delete half the codebase without breaking anything
> - turn every bug we've ever fixed into a property test
> - find all implicit invariants, formally prove them or find counterexamples

## What it does

Before rewriting your prompt, it lays out four things:

1. **The tame ceiling.** The small improvement your prompt implies and the limit of that approach.
2. **The order-of-magnitude lever.** How to raise the target by a factor of 10 to 100. Choose one of four modes: a metric leap, radical subtraction, total systematization, or exhaustive proof or counterexample.
3. **The hard invariant.** The rule that must hold even at the higher target, such as preserving existing behavior.
4. **The proof bar.** The objective benchmark, test suite, diff metric, or ceiling proof that shows whether the target was met.

The agent stops after the rewrite so you can review it before asking the agent to run it.

## Examples

```text
/be-delusional Speed up our CI test suite. It takes about 12 minutes right now.
```

```text
/be-delusional Clean up the legacy billing module so it's easier to maintain.
```

```text
/be-delusional Add regression tests for the race condition we just fixed in the queue worker.
```

## Install

Point your agent at the folder:

```text
Install the AI agent skill at https://github.com/DannyMac180/skills/tree/main/be-delusional
```

Or copy `be-delusional/` into your agent's skills directory. For Claude Code, that directory is `~/.claude/skills/`.
