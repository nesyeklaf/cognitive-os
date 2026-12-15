# Be superintelligent

Be superintelligent challenges project estimates by asking what would have to change to finish in about a thirtieth of the time. It checks where you and the model both assume work takes as long as it would by hand. It puts verification first and records failed attempts in `IMPOSSIBLE.md`.

See the [skill homepage](https://www.attentionheads.ai/be-superintelligent?utm_source=github&utm_medium=readme&utm_campaign=be-superintelligent) at [Attention Heads](https://www.attentionheads.ai/?utm_source=github&utm_medium=readme&utm_campaign=be-superintelligent).

Inspired by [Addy Osmani's essay *Your Ambition is your Agent's Bottleneck*](https://x.com/addyosmani/status/2128026328871952420):

> Pretend your agent is a superintelligence. It doesn't matter if you believe it's true, just run that superintelligent version of the task. ... Give the agent the bigger goal, guardrails, and a clear definition of done. Don't script the steps. Let a real thought-out check help decide.

## What it does

### 1. Upgrade mode, the default

The skill rewrites a task, project plan, roadmap or backlog in five steps:

1. **Check the estimate.** Compare 2x, 5x, 10x and 100x improvements. Identify where your assumptions or the model's caution limit the plan.
2. **Divide the estimate by 30.** Ask "Why not tomorrow?" Start work on external constraints in parallel today. Drop inherited steps you can do without and build missing checks first.
3. **Choose an approach.** Pick the approach that fits the work: End-to-End Collapse, Risk × Verification Batching, Experiment Funnel, Build-to-Learn with Kill Switch or the 2-Person AI-Native Competitor test. For example, compare 20 experiments with one more meeting.
4. **Design the checks first.** Define a good result, automate rejection, limit exposure with flags, previews or rollback, and choose a measure of success and a date to stop.
5. **Write the prompt and stop.** The prompt specifies the goal, limits, checks and Definition of Done. It leaves the implementation open and waits for your approval.

### 2. `IMPOSSIBLE.md` log and re-run modes

When an ambitious run fails at a hard limit, `/be-superintelligent log` creates or updates `IMPOSSIBLE.md` in your repository root. The entry records the task, prompt, context, failing check, and one of three diagnoses: `underspecified`, `missing-check`, or `model-ceiling`. After you improve your checks, or when a new model comes out, run `/be-superintelligent rerun` to test whether the ceiling moved.

## Related Attention Heads skills

- [`/be-ambitious`](../be-ambitious/), after Felix Rieseberg, improves the methods for a single task.
- [`/be-delusional`](../be-delusional/), after Lauren Tan, raises one target by a factor of 10 to 100 without breaking a stated rule.
- [`/move-37`](../move-37/), after AlphaGo, looks for an alternative by excluding obvious answers.
- `/be-superintelligent`, after Addy Osmani, changes the plan, schedule and checks together.

## Examples

```text
/be-superintelligent We scoped enterprise SSO for next quarter (about 10 weeks).
```

```text
/be-superintelligent Here's our prioritized backlog for Q2. Help us rethink what we can ship this month without drowning in review.
```

```text
/be-superintelligent We've been debating three onboarding UX ideas for two weeks.
```

```text
/be-superintelligent log The agent couldn't migrate our legacy billing webhooks without breaking idempotency tests.
```

```text
/be-superintelligent rerun
```

## Install

Point your agent at the folder:

```text
Install the AI agent skill at https://github.com/DannyMac180/skills/tree/main/be-superintelligent
```

Or copy `be-superintelligent/` into your agent's skills directory. For Claude Code, that directory is `~/.claude/skills/`.
