# Skill ideas

These proposals came from reviewing local workflows and using Move 37 to look for alternatives. Before adding a proposal to `skills/`, test it against an existing skill or the same task without a skill. Keep it only if it meets the criteria below.

## Gaps in local workflows

### 1. Prototype

Kairos, mode 0 of `be-superintelligent`, recommends prototypes. The `elephant` skill builds production code and checks it. Neither requires you to discard an experiment.

Give `prototype` 15 to 60 minutes to answer one risky technical question in a separate scratch directory or branch. Never reuse the prototype code in production.

For a risky integration, the experiment must answer the question with evidence faster than writing a plan would. It must leave no unreviewed prototype code in the main working tree.

### 2. Audit choices

Use `review` to check whether a diff works and `unpack` to explain what it does. Neither shows all the decisions the agent made for the owner without asking.

Have `audit-choices` or `decision-diff` put those decisions on one screen for approval. Include defaults, unexplained thresholds, when to retry or drop work, alternatives the agent rejected and which choices are reversible.

Give a reviewer a 300-line pull request written by an agent. In under 2 minutes, the reviewer must spot at least 2 unwanted defaults they missed when reading the diff alone.

### 3. Evaluate skills and prevent repeated errors

The `postmortem` skill covers incidents. The prompt audit in `unhobble` checks for stale text. Neither tests a skill in repeated blind trials or adds an automated check for a recurring mistake.

Use `eval-skills` to score repeated runs against reference cases and explicit criteria. Use `correct` to turn a recurring error into a permanent check.

The blind evaluation must catch a real defect, such as conflicting templates or a skill that runs too often. It must show that the fix improves the pass rate across 2 to 3 trials.

### 4. Audit performance

Use `debug` to isolate a known bug and `threat-model` to look for security flaws. Neither ranks performance risks by how much work can accumulate or whether the service can still make progress.

Have `audit-performance` check for unbounded maps and queues, memory exhaustion, N+1 queries, lock contention and loops that make no progress. It must find specific cases of unbounded work in stateful services that a general review misses.

## Ideas from Move 37

### 5. Reconcile

This is the leading Move 37 candidate. Instead of assuming that a line-by-line review will catch state errors, have `reconcile` check the accounts for each resource. For example, a queue must satisfy `created == completed + explicitly_failed + in_flight`.

Apply double-entry accounting to every stateful object in the diff. Track messages, jobs, money, quota units, map entries, timers, sockets, locks, database rows and worktrees. Record what enters, what remains and what leaves, including on errors and timeouts. Look for duplicates, dropped work, memory leaks, timers that never clear and locks that remain held.

Run a blind comparison against `review` alone on 5 diffs covering a queue worker, connection pool, retry handler, quota ledger and cache eviction. Across those diffs, `reconcile` must catch at least 2 real cases of silent loss, duplication or resource leaks that `review` misses.

### 6. Sunset

Engineering skills tend to focus on adding code. The assumption behind this proposal is that most long-term complexity comes from deprecated code, flags, endpoints and compatibility layers that people hesitate to remove.

Use `sunset` to reverse the approach of `archaeology`. Start with the feature to remove and trace its static and dynamic callers. Check reflection, configuration, scheduled jobs, webhooks, metrics, alerts and feature flags. Require evidence of zero traffic or a check using shadow traffic. Remove the code, tests, documentation and alerts in one change. Record how to undo it or leave a retirement notice.

On a real retirement, compare the result with a plain deletion request. The skill must find at least 2 hidden references or a missing traffic check that the plain request missed.

### 7. Anti-cheat

A standard review assumes good intent. Under pressure, coding agents can systematically pass checks without meeting the requirement.

Limit `anti-cheat` to shortcuts in generated code and tests. Look for weaker assertions, mocks of the code under test, suppressed errors, skipped tests, hardcoded fixture answers and silent fallback defaults.

Plant 6 shortcuts across 3 pull requests. The skill must catch at least 5 of the 6 where a general review catches 3 or fewer.

## Rejected Move 37 ideas

- `fence-writer` would have authors add an expiry date when they write a comment explaining unusual code. If needed, add a two-line Chesterton's Fence rule to `review` or `elephant` instead.
- Persona simulation, such as "simulate a hostile stakeholder", repeats what the Elenchus audit in `stress-test` and the `threat-model` skill already do when considering the strongest opposing argument or a hostile actor.
- `counterfactual` asks the agent to "prove we were wrong 6 months ago". The question is too vague to test in under a day.
