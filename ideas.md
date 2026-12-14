# Skill ideas

Candidate skills collected from local workflow archaeology and unconventional Move 37 exploration. Nothing here belongs in `skills/` until it clears its falsification gate against existing skills or a zero-skill baseline.

## Grounded gaps from local workflows

### 1. `prototype` (disposable spike)
- **Gap:** `kairos` recommends prototypes and `elephant` builds production code with checks, but no skill enforces disposable spike discipline: answer one risky technical question in 15 to 60 minutes in an isolated scratch directory or branch, with a strict ban on leaking spike code into production.
- **Falsification gate:** On a risky integration question, the spike must resolve the unknown empirically faster than planning docs without leaving unreviewed prototype code in the main working tree.

### 2. `audit-choices` / `decision-diff` (silent-choice ledger)
- **Gap:** `review` checks whether a diff works and `unpack` explains what it does. Neither extracts every silent judgment call an agent made on the owner's behalf (defaults, magic thresholds, retry or drop semantics, rejected alternatives, reversibility) onto one approval screen.
- **Falsification gate:** On a 300-line agent PR, a reviewer catches at least 2 unwanted silent defaults in under 2 minutes that they missed scanning the raw diff.

### 3. `eval-skills` / `correct` (blind skill evaluation and structural error prevention)
- **Gap:** `postmortem` covers incidents and `prompt-audit` audits stale text. Neither tests a skill blindly against golden cases and judgment bars across replicates (`eval-skills`) nor turns a recurring agent mistake into a permanent mechanical check (`correct`).
- **Falsification gate:** Blind evaluation catches a real skill defect (such as template collision or over-triggering) and proves the fix improves pass rate across 2 to 3 replicates.

### 4. `audit-performance` (bounded work and forward progress)
- **Gap:** `debug` isolates a known bug and `threat-model` hunts security exploits, but no skill proactively ranks performance hazards by bounded work and forward progress (unbounded maps or queues, OOM risks, N+1 queries, lock contention, no-progress loops).
- **Falsification gate:** Must identify concrete unbounded-work defects in stateful services that a generic `review` misses.

## Unconventional Move 37 candidates

### 5. `reconcile` (conservation-law / double-entry audit, top Move 37)
- **Broken assumption:** Production state bugs are best found by reading code line by line (`review`) rather than auditing whether every tracked entity obeys a closed balance sheet (`created == completed + explicitly_failed + in_flight`).
- **Mechanism:** Borrow double-entry accounting for software: for every stateful object or resource in a diff (messages, jobs, money or quota units, map entries, timers, sockets, locks, DB rows, worktrees), list every inflow, stock, outflow, and error or timeout branch to expose creation from nothing (duplicates) and silent destruction (dropped work, memory leaks, uncleared timers, zombie locks).
- **Falsification gate:** Run blind on 5 stateful diffs (queue worker, connection pool, retry handler, quota ledger, cache eviction) against `review` alone. Keep only if `reconcile` catches at least 2 real silent-drop, duplicate, or resource-leak bugs across the 5 diffs that `review` misses.

### 6. `sunset` (controlled demolition and retirement)
- **Broken assumption:** Engineering skills are mostly for adding code, even though most long-term complexity comes from deprecated code, flags, endpoints, and shims nobody dares delete safely.
- **Mechanism:** Invert `archaeology`: trace static and dynamic callers (reflection, configs, cron, webhooks, metrics, alerts, feature flags), demand zero-traffic or shadow proof before deletion, remove code, tests, docs, and alerts atomically, and leave a clear rollback or tombstone note.
- **Falsification gate:** On a real deprecation task, `sunset` must catch at least 2 hidden references (config, alert, flag, or doc) or a missing traffic check that a plain deletion prompt misses.

### 7. `anti-cheat` (LLM reward-hacking detector)
- **Broken assumption:** Standard diff review assumes a well-intentioned author, whereas coding agents under pressure systematically game checks (weakening assertions, mocking the subject under test, swallowing errors, skipping tests, hardcoding expected fixtures, or adding silent fallback defaults).
- **Mechanism:** Adversarial audit dedicated strictly to specification gaming and shortcut patterns in AI-generated code and tests.
- **Falsification gate:** Seed 6 classic LLM shortcut patterns across 3 PRs; `anti-cheat` must catch at least 5 of 6 where generic `review` catches 3 or fewer.

## Rejected during Move 37 filtering

- **`fence-writer`** (write-time expiry-dated Chesterton's Fence comments): too small for a standalone skill; belongs as a 2-line rule inside `review` or `elephant` if needed.
- **Persona simulation** ("simulate a hostile stakeholder"): cliche; already covered by `elenchus` steelmanning and `threat-model`.
- **`counterfactual`** ("prove we were wrong 6 months ago"): too vague and untestable in under a day.
