---
name: be-delusional
description: >
  Rewrite a prompt to raise one target by a factor of 10 to 100, following
  @poteto's example. Identify the current limit. Choose a metric leap,
  radical subtraction, total systematization, or exhaustive proof. State what
  must stay true and how to verify the result. Stop after the rewrite.
  USE WHEN: /be-delusional,
  "be delusional", "10x/100x this", "push this harder". NOT FOR: routine edits,
  adding scope, or conservative patches.
---

# Be delusional

Inspired by [Lauren Tan (@poteto)](https://x.com/poteto/status/2126754224843473374):

> your prompts should feel a little delusional
>
> - make this 100x faster
> - delete half the codebase without breaking anything
> - turn every bug we've ever fixed into a property test
> - find all implicit invariants, formally prove them or find counterexamples

Ask to "make this a bit faster"
and you get a minor tweak. Ask to "make this 100x faster" and the target
requires profiling, a new algorithm, and deleting whole layers. Reaching a
third of the way to a 100x goal still beats a 20% goal by an order of
magnitude. This holds only when the aggressive target comes with an invariant
it may not break and a real verification bar.

## Input

The task is whatever follows `/be-delusional`. If nothing follows, use the
user's most recent request in this conversation. If there is none, ask for the
task in one line and stop.

In a codebase or project, first take a short look at the relevant files,
benchmarks, git history, or test suite. The new target should then rest on
real numbers and name real files and interfaces.

## Set a verifiable target

- **Push the same axis by an order of magnitude; don't add scope.** Improve
  speed, simplicity, coverage, reliability, cost, or rigor. Never add
  unrelated features or tasks.
- **Extreme target, fixed invariant.** Every delusional prompt pairs an
  unreasonable goal with a constraint that may not be broken, for example
  "without breaking any existing behavior", "zero regressions on the test
  suite", or "prove it or produce a concrete counterexample". Without that
  constraint the extreme target only damages the code. With it, the target
  forces the deeper redesign.
- **Concrete and falsifiable.** Do not write vague goals such as "make it
  world-class" or "dramatically improve." Use numbers such as "10x", "100x",
  "50% deleted", or "0 remaining", universal quantifiers such as "every" and
  "all", or formal criteria.

## Steps

Before rewriting the prompt, answer four questions briefly and concretely:

1. **The tame ceiling.** What modest improvement does the current request
   settle for without saying so? Which small tweak would it produce that
   helps a little and then stops?
2. **The order-of-magnitude lever.** Choose the escalation mode that fits
   this task best, or combine two when each makes the other stronger. State
   the specific new target:
   - **Metric leap.** Improve one metric 10x to 100x past what tuning
     can reach: latency, throughput, memory, cost, build time, bundle size,
     or token usage.
   - **Radical subtraction.** Delete at least 50% of the code, config,
     dependencies, or workflow steps and keep every required behavior.
   - **Total systematization.** Instead of fixing or testing one case, turn
     the whole history or interface into permanent automated checks or
     property tests, for example every past bug in the git log, every
     endpoint, and every config flag.
   - **Exhaustive proof or counterexample.** Instead of spot-checking edge
     cases, write down the unstated invariants, then formally verify them,
     fuzz them, or find concrete counterexamples.
3. **The hard invariant.** What must stay true so the aggressive push cannot
   cheat by skipping work, dropping edge cases without notice, or breaking
   callers?
4. **The proof bar.** Which objective measurement, test suite, diff stat, or
   counterexample search proves success? Also name the **honest floor**. If
   the full 10x to 100x target hits a real physical, algorithmic, or
   architectural limit, what evidence proves the true ceiling? With that
   evidence the agent stops with a verified gain instead of faking one.

## Rewrite

Write the upgraded prompt in a single fenced block the user can copy or run
directly. Keep it short, direct, and in the user's voice. It must include:

- The order-of-magnitude target, as a concrete number or a universal scope
- The starting baseline or source of truth to measure from
- The hard invariant that cannot be violated
- The verification bar, plus the requirement to prove the true ceiling if the
  full target is impossible

Stop after the rewrite. Offer in one line to run it now; don't start executing
unless the user says so.
