# Move 37

Move 37 looks for an unconventional solution that beats the best standard approach before you write code. See the [skill homepage](https://www.attentionheads.ai/move-37?utm_source=github&utm_medium=readme&utm_campaign=move-37) at [Attention Heads](https://www.attentionheads.ai/?utm_source=github&utm_medium=readme&utm_campaign=move-37).

Inspired by AlphaGo's Move 37 and by Tobi Lütke's comparison of AI to a musical instrument. In that view you bring a real problem and stay open to unexpected solutions, instead of only speeding up a task you already planned.

## What it does

1. Check whether the conventional fix already solves the problem. For a small bug, a required security setting or a fixed protocol, the skill recommends the standard fix, names one preventive check and waits for confirmation.
2. Separate the problem from the implementation you proposed.
3. Identify hidden assumptions. Set aside the obvious answers an experienced engineer would suggest.
4. Try changing when work happens, how data is represented, who initiates an action or what the contract requires. Look for an equivalent problem in another field. Reject ideas with no clear advantage, including vague suggestions to add an AI agent.
5. Compare the Direct Move, the best conventional solution, with the Upstream / Elimination Move, which removes the cause, and Move 37, the strongest unconventional option.
6. For each option, identify its biggest risk and a test that takes at most one day. The agent recommends one option and waits for your choice before building.

## Examples

```text
/move-37 Add a caching layer in front of our reporting queries because dashboards are taking 8 seconds to load.
```

```text
/move-37 Build a permissions UI so team admins can configure 40 different feature flags per role.
```

## Install

Point your agent at the folder:

```text
Install the AI agent skill at https://github.com/DannyMac180/skills/tree/main/move-37
```

Or copy `move-37/` into your agent's skills directory. For Claude Code, that directory is `~/.claude/skills/`.
